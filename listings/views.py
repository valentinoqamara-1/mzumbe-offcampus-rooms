from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Q, Min, Max
from django.core.paginator import Paginator
from .models import Room, LandlordProfile, BookingInquiry
from .forms import LandlordRegistrationForm, RoomForm, BookingInquiryForm


def _get_landlord(user):
    if not user.is_authenticated:
        return None
    try:
        return user.landlord_profile
    except LandlordProfile.DoesNotExist:
        return None


def home(request):
    featured = Room.objects.filter(is_approved=True, status='available').order_by('-created_at')[:6]
    stats = {
        'total_rooms': Room.objects.filter(is_approved=True).count(),
        'available_rooms': Room.objects.filter(is_approved=True, status='available').count(),
        'locations': Room.objects.filter(is_approved=True).values('location').distinct().count(),
    }
    return render(request, 'listings/home.html', {'featured': featured, 'stats': stats})


def room_list(request):
    qs = Room.objects.filter(is_approved=True)
    q = request.GET.get('q', '').strip()
    location = request.GET.get('location', '').strip()
    room_type = request.GET.get('room_type', '').strip()
    max_price = request.GET.get('max_price', '').strip()
    status = request.GET.get('status', '').strip()
    amenities = request.GET.getlist('amenities')

    if q:
        qs = qs.filter(
            Q(title__icontains=q) | Q(location__icontains=q) | Q(address__icontains=q) | Q(description__icontains=q)
        )
    if location:
        qs = qs.filter(location__icontains=location)
    if room_type:
        qs = qs.filter(room_type=room_type)
    if max_price.isdigit():
        qs = qs.filter(price_per_month__lte=int(max_price))
    if status:
        qs = qs.filter(status=status)
    else:
        qs = qs.filter(status__in=['available', 'reserved'])

    amenity_map = {
        'water': 'has_water',
        'electricity': 'has_electricity',
        'wifi': 'has_wifi',
        'security': 'has_security',
        'bathroom': 'has_private_bathroom',
        'furnished': 'furnished',
    }
    for a in amenities:
        field = amenity_map.get(a)
        if field:
            qs = qs.filter(**{field: True})

    qs = qs.order_by('-status', 'price_per_month', '-created_at')
    paginator = Paginator(qs, 9)
    page_obj = paginator.get_page(request.GET.get('page'))

    locations = Room.objects.filter(is_approved=True).values_list('location', flat=True).distinct().order_by('location')
    price_range = Room.objects.filter(is_approved=True).aggregate(min=Min('price_per_month'), max=Max('price_per_month'))

    context = {
        'page_obj': page_obj,
        'rooms': page_obj.object_list,
        'locations': locations,
        'price_range': price_range,
        'filters': {
            'q': q, 'location': location, 'room_type': room_type,
            'max_price': max_price, 'status': status, 'amenities': amenities,
        },
        'room_types': Room.ROOM_TYPE_CHOICES,
    }
    return render(request, 'listings/room_list.html', context)


def room_detail(request, pk):
    room = get_object_or_404(Room.objects.select_related('owner'), pk=pk, is_approved=True)
    if request.method == 'POST':
        form = BookingInquiryForm(request.POST)
        if form.is_valid():
            inquiry = form.save(commit=False)
            inquiry.room = room
            inquiry.save()
            messages.success(request, 'Ombi lako limetumwa. Mwenye nyumba atawasiliana nawe.')
            return redirect('room_detail', pk=room.pk)
    else:
        form = BookingInquiryForm()
    related = Room.objects.filter(is_approved=True, location__icontains=room.location).exclude(pk=room.pk)[:3]
    contact_phone = room.contact_phone or room.owner.phone
    contact_whatsapp = room.contact_whatsapp or room.owner.whatsapp or contact_phone
    return render(request, 'listings/room_detail.html', {
        'room': room,
        'form': form,
        'related': related,
        'contact_phone': contact_phone,
        'contact_whatsapp': contact_whatsapp,
    })


def landlord_register(request):
    if request.user.is_authenticated:
        return redirect('dashboard')
    if request.method == 'POST':
        form = LandlordRegistrationForm(request.POST)
        if form.is_valid():
            profile = form.save()
            login(request, profile.user)
            messages.success(request, 'Usajili umekamilika. Karibu uweke taarifa za vyumba vyako.')
            return redirect('dashboard')
    else:
        form = LandlordRegistrationForm()
    return render(request, 'listings/register.html', {'form': form})


@login_required
def dashboard(request):
    landlord = _get_landlord(request.user)
    if not landlord and not request.user.is_staff:
        messages.info(request, 'Tafadhali jisajili kama mwenye nyumba kwanza.')
        return redirect('landlord_register')
    rooms = Room.objects.filter(owner=landlord) if landlord else Room.objects.all()
    inquiries = BookingInquiry.objects.filter(room__owner=landlord) if landlord else BookingInquiry.objects.all()
    context = {
        'landlord': landlord,
        'rooms': rooms.order_by('-created_at')[:10],
        'room_count': rooms.count(),
        'available_count': rooms.filter(status='available').count(),
        'inquiry_count': inquiries.count(),
        'new_inquiry_count': inquiries.filter(handled=False).count(),
    }
    return render(request, 'listings/dashboard.html', context)


@login_required
def room_create(request):
    landlord = _get_landlord(request.user)
    if not landlord and not request.user.is_staff:
        return redirect('landlord_register')
    if request.method == 'POST':
        form = RoomForm(request.POST, request.FILES)
        if form.is_valid():
            room = form.save(commit=False)
            if landlord:
                room.owner = landlord
            else:
                # staff without landlord profile: attach to first or block
                messages.error(request, 'Akaunti hii haina profile ya mwenye nyumba.')
                return redirect('dashboard')
            # default contacts from profile
            if not room.contact_phone:
                room.contact_phone = landlord.phone
            if not room.contact_whatsapp:
                room.contact_whatsapp = landlord.whatsapp or landlord.phone
            room.save()
            # handle multiple images
            for f in request.FILES.getlist('images'):
                room.images.create(image=f)
            messages.success(request, 'Chumba kimehifadhiwa kikafanikiwa.')
            return redirect('dashboard')
    else:
        initial = {}
        if landlord:
            initial = {'contact_phone': landlord.phone, 'contact_whatsapp': landlord.whatsapp or landlord.phone}
        form = RoomForm(initial=initial)
    return render(request, 'listings/room_form.html', {'form': form, 'title': 'Ongeza chumba', 'is_edit': False})


@login_required
def room_edit(request, pk):
    landlord = _get_landlord(request.user)
    qs = Room.objects.all() if request.user.is_staff else Room.objects.filter(owner=landlord)
    room = get_object_or_404(qs, pk=pk)
    if request.method == 'POST':
        form = RoomForm(request.POST, request.FILES, instance=room)
        if form.is_valid():
            room = form.save()
            for f in request.FILES.getlist('images'):
                room.images.create(image=f)
            messages.success(request, 'Taarifa za chumba zimesasishwa.')
            return redirect('dashboard')
    else:
        form = RoomForm(instance=room)
    return render(request, 'listings/room_form.html', {'form': form, 'title': 'Hariri chumba', 'room': room, 'is_edit': True})


@login_required
def room_delete(request, pk):
    landlord = _get_landlord(request.user)
    qs = Room.objects.all() if request.user.is_staff else Room.objects.filter(owner=landlord)
    room = get_object_or_404(qs, pk=pk)
    if request.method == 'POST':
        room.delete()
        messages.success(request, 'Chumba kimefutwa.')
        return redirect('dashboard')
    return render(request, 'listings/room_confirm_delete.html', {'room': room})


@login_required
def inquiries_list(request):
    landlord = _get_landlord(request.user)
    inquiries = BookingInquiry.objects.filter(room__owner=landlord) if landlord else BookingInquiry.objects.all()
    if request.method == 'POST':
        inquiry_id = request.POST.get('inquiry_id')
        action = request.POST.get('action')
        obj = get_object_or_404(inquiries, pk=inquiry_id)
        if action == 'handled':
            obj.handled = True
            obj.save(update_fields=['handled'])
        elif action == 'unhandled':
            obj.handled = False
            obj.save(update_fields=['handled'])
        return redirect('inquiries_list')
    return render(request, 'listings/inquiries.html', {'inquiries': inquiries[:100]})
