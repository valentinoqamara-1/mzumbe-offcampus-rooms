from django.db import models
from django.contrib.auth.models import User


class LandlordProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='landlord_profile')
    full_name = models.CharField('Jina kamili', max_length=120)
    phone = models.CharField('Namba ya simu', max_length=30)
    whatsapp = models.CharField('WhatsApp', max_length=30, blank=True)
    email = models.EmailField('Email', blank=True)
    id_number = models.CharField('Namba ya kitambulisho (hiari)', max_length=60, blank=True)
    area = models.CharField('Eneo analoishi/anuwani', max_length=120, blank=True)
    notes = models.TextField('Maelezo ya ziada', blank=True)
    is_verified = models.BooleanField('Amethibitishwa', default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = 'Mwenye nyumba'
        verbose_name_plural = 'Wenye nyumba'
        ordering = ['-created_at']

    def __str__(self):
        return self.full_name or self.user.username


class Room(models.Model):
    ROOM_TYPE_CHOICES = [
        ('single', 'Single'),
        ('double', 'Double'),
        ('self', 'Self-contained'),
        ('studio', 'Studio/Room'),
        ('other', 'Nyingine'),
    ]
    STATUS_CHOICES = [
        ('available', 'Inapatikana'),
        ('reserved', 'Imehifadhiwa'),
        ('taken', 'Imepangishwa'),
    ]

    owner = models.ForeignKey(LandlordProfile, on_delete=models.CASCADE, related_name='rooms', verbose_name='Mwenye nyumba')
    title = models.CharField('Kichwa cha tangazo', max_length=150)
    location = models.CharField('Eneo (mf. Mzumbe, Changarawe)', max_length=120)
    address = models.CharField('Anuani/maelekezo', max_length=200, blank=True)
    distance_from_campus = models.CharField('Umbali kutoka Mzumbe (mf. 500m)', max_length=60, blank=True)
    room_type = models.CharField('Aina ya chumba', max_length=20, choices=ROOM_TYPE_CHOICES, default='single')
    price_per_month = models.PositiveIntegerField('Bei kwa mwezi (TZS)')
    deposit = models.PositiveIntegerField('Dhamana (TZS)', blank=True, null=True)
    total_rooms = models.PositiveIntegerField('Idadi ya vyumba vilivyopo', default=1)
    available_rooms = models.PositiveIntegerField('Vyumba vinavyopatikana', default=1)
    status = models.CharField('Hali', max_length=20, choices=STATUS_CHOICES, default='available')
    has_electricity = models.BooleanField('Umeme', default=True)
    has_water = models.BooleanField('Maji', default=True)
    has_fan = models.BooleanField('Feni', default=False)
    has_wifi = models.BooleanField('WiFi', default=False)
    has_security = models.BooleanField('Ulinzi', default=False)
    has_private_bathroom = models.BooleanField('Bafu/WC binafsi', default=False)
    furnished = models.BooleanField('Ina vifaa (furnished)', default=False)
    description = models.TextField('Maelezo zaidi', blank=True)
    rules = models.TextField('Masharti (mf. hakuna kelele)', blank=True)
    contact_phone = models.CharField('Simu ya mawasiliano', max_length=30, blank=True)
    contact_whatsapp = models.CharField('WhatsApp ya mawasiliano', max_length=30, blank=True)
    is_approved = models.BooleanField('Imeidhinishwa kuonekana', default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = 'Chumba'
        verbose_name_plural = 'Vyumba'
        ordering = ['-created_at']
        indexes = [
            models.Index(fields=['is_approved', 'status', '-created_at'], name='room_public_list_idx'),
            models.Index(fields=['location'], name='room_location_idx'),
            models.Index(fields=['price_per_month'], name='room_price_idx'),
            models.Index(fields=['room_type'], name='room_type_idx'),
        ]

    def __str__(self):
        return f"{self.title} - {self.location}"

    def amenities(self):
        items = []
        if self.has_electricity: items.append('Umeme')
        if self.has_water: items.append('Maji')
        if self.has_wifi: items.append('WiFi')
        if self.has_fan: items.append('Feni')
        if self.has_security: items.append('Ulinzi')
        if self.has_private_bathroom: items.append('Bafu binafsi')
        if self.furnished: items.append('Furnished')
        return items


class RoomImage(models.Model):
    room = models.ForeignKey(Room, on_delete=models.CASCADE, related_name='images')
    image = models.ImageField('Picha', upload_to='rooms/')
    caption = models.CharField('Maelezo ya picha', max_length=120, blank=True)
    uploaded_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = 'Picha ya chumba'
        verbose_name_plural = 'Picha za vyumba'

    def __str__(self):
        return f"Picha - {self.room.title}"


class BookingInquiry(models.Model):
    room = models.ForeignKey(Room, on_delete=models.CASCADE, related_name='inquiries')
    student_name = models.CharField('Jina la mwanafunzi', max_length=120)
    phone = models.CharField('Namba ya simu', max_length=30)
    message = models.TextField('Ujumbe', blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    handled = models.BooleanField('Imeshughulikiwa', default=False)

    class Meta:
        verbose_name = 'Ombi la chumba'
        verbose_name_plural = 'Maombi ya vyumba'
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.student_name} -> {self.room.title}"
