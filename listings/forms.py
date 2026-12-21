from django import forms
from django.contrib.auth.models import User
from .models import Room, LandlordProfile, BookingInquiry


class LandlordRegistrationForm(forms.ModelForm):
    username = forms.CharField(label='Jina la mtumiaji', max_length=150, help_text='Tumia jina rahisi utakumbuka (mf. baba_anna).')
    password1 = forms.CharField(label='Nenosiri', widget=forms.PasswordInput)
    password2 = forms.CharField(label='Rudia nenosiri', widget=forms.PasswordInput)

    class Meta:
        model = LandlordProfile
        fields = ['full_name', 'phone', 'whatsapp', 'email', 'id_number', 'area', 'notes']
        widgets = {
            'full_name': forms.TextInput(attrs={'placeholder': 'Mf. Juma Hassan'}),
            'phone': forms.TextInput(attrs={'placeholder': 'Mf. 07XXXXXXXX'}),
            'whatsapp': forms.TextInput(attrs={'placeholder': 'Mf. 07XXXXXXXX (ikiwa tofauti)'}),
            'email': forms.EmailInput(attrs={'placeholder': 'Mf. jina@email.com'}),
            'id_number': forms.TextInput(attrs={'placeholder': 'NIDA / kitambulisho kingine'}),
            'area': forms.TextInput(attrs={'placeholder': 'Mf. Mzumbe / Changarawe'}),
            'notes': forms.Textarea(attrs={'rows': 3, 'placeholder': 'Maelezo mafupi (si lazima)'}),
            'username': forms.TextInput(attrs={'placeholder': 'Mf. juma_mzumbe'}),
        }

    def clean_username(self):
        username = self.cleaned_data['username'].strip()
        if User.objects.filter(username=username).exists():
            raise forms.ValidationError('Jina la mtumiaji tayari limetumika.')
        return username

    def clean(self):
        cleaned = super().clean()
        if cleaned.get('password1') != cleaned.get('password2'):
            self.add_error('password2', 'Nenosiri halifanani.')
        return cleaned

    def save(self, commit=True):
        user = User.objects.create_user(
            username=self.cleaned_data['username'],
            password=self.cleaned_data['password1'],
            email=self.cleaned_data.get('email', ''),
            first_name=self.cleaned_data.get('full_name', '')[:30],
        )
        profile = super().save(commit=False)
        profile.user = user
        if commit:
            profile.save()
        return profile


class RoomForm(forms.ModelForm):
    class Meta:
        model = Room
        fields = [
            'title', 'location', 'address', 'distance_from_campus', 'room_type',
            'price_per_month', 'deposit', 'total_rooms', 'available_rooms', 'status',
            'has_electricity', 'has_water', 'has_fan', 'has_wifi', 'has_security',
            'has_private_bathroom', 'furnished',
            'description', 'rules', 'contact_phone', 'contact_whatsapp',
        ]
        widgets = {
            'description': forms.Textarea(attrs={'rows': 4}),
            'rules': forms.Textarea(attrs={'rows': 3}),
            'address': forms.TextInput(attrs={'placeholder': 'Mf. Karibu na soko la Mzumbe'}),
            'location': forms.TextInput(attrs={
                'list': 'location-list',
                'placeholder': 'Chagua au andika eneo (mf. Changarawe)',
            }),
        }

    def clean(self):
        cleaned = super().clean()
        total = cleaned.get('total_rooms') or 0
        available = cleaned.get('available_rooms') or 0
        if available > total:
            self.add_error('available_rooms', 'Vyumba vinavyopatikana haviwezi kuzidi jumla.')
        return cleaned


class BookingInquiryForm(forms.ModelForm):
    class Meta:
        model = BookingInquiry
        fields = ['student_name', 'phone', 'message']
        widgets = {
            'message': forms.Textarea(attrs={'rows': 3, 'placeholder': 'Mf. Nataka kuona chumba kesho asubuhi...'}),
        }
