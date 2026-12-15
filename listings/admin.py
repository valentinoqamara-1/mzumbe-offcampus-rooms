from django.contrib import admin
from .models import LandlordProfile, Room, RoomImage, BookingInquiry


class RoomImageInline(admin.TabularInline):
    model = RoomImage
    extra = 1


@admin.register(LandlordProfile)
class LandlordProfileAdmin(admin.ModelAdmin):
    list_display = ('full_name', 'phone', 'whatsapp', 'area', 'is_verified', 'created_at')
    list_filter = ('is_verified', 'area')
    search_fields = ('full_name', 'phone', 'whatsapp', 'user__username')


@admin.register(Room)
class RoomAdmin(admin.ModelAdmin):
    list_display = ('title', 'location', 'price_per_month', 'room_type', 'status', 'owner', 'is_approved', 'created_at')
    list_filter = ('status', 'room_type', 'is_approved', 'location', 'has_electricity', 'has_water')
    search_fields = ('title', 'location', 'address', 'owner__full_name', 'owner__phone')
    list_editable = ('is_approved', 'status')
    inlines = [RoomImageInline]


@admin.register(RoomImage)
class RoomImageAdmin(admin.ModelAdmin):
    list_display = ('room', 'caption', 'uploaded_at')


@admin.register(BookingInquiry)
class BookingInquiryAdmin(admin.ModelAdmin):
    list_display = ('student_name', 'phone', 'room', 'handled', 'created_at')
    list_filter = ('handled',)
    search_fields = ('student_name', 'phone', 'room__title')
