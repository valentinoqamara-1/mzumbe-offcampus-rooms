from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('vyumba/', views.room_list, name='room_list'),
    path('vyumba/<int:pk>/', views.room_detail, name='room_detail'),
    path('jisajili-mwenye-nyumba/', views.landlord_register, name='landlord_register'),
    path('ingia/', views.SecureLoginView.as_view(), name='login'),
    path('toka/', views.SecureLogoutView.as_view(), name='logout'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('dashboard/vyumba/vipya/', views.room_create, name='room_create'),
    path('dashboard/vyumba/<int:pk>/hariri/', views.room_edit, name='room_edit'),
    path('dashboard/vyumba/<int:pk>/futa/', views.room_delete, name='room_delete'),
    path('dashboard/maombi/', views.inquiries_list, name='inquiries_list'),
]
