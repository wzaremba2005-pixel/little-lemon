from django.urls import path
from . import views

urlpatterns = [
    # --- ŚCIEŻKI DLA STRONY WWW (Frontend) ---
    path('', views.home, name="home"),
    path('about/', views.about, name="about"),
    path('book/', views.book, name="book"),
    path('reservations/', views.reservations, name="reservations"),
    path('menu/', views.menu, name="menu"),
    path('menu_item/<int:pk>/', views.display_menu_item, name="menu_item"),  
    path('bookings', views.bookings, name='bookings'), 

    # --- ŚCIEŻKI DLA API (Wymagane do zaliczenia / Insomnia) ---
    path('api/menu-items/', views.MenuItemsView.as_view()),
    path('api/menu-items/<int:pk>', views.SingleMenuItemView.as_view()),
    path('api/booking/', views.BookingViewSet.as_view()),
]