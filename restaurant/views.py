from django.shortcuts import render
from .forms import BookingForm
from .models import Menu, Booking
from django.core import serializers
from datetime import datetime
import json
from django.views.decorators.csrf import csrf_exempt
from django.http import HttpResponse

# NOWE IMPORTY DLA REST API
from rest_framework import generics
from .serializers import MenuSerializer, BookingSerializer
from rest_framework.permissions import IsAuthenticated

# --- WIDOKI HTML (Dla przeglądarki) ---

def home(request):
    return render(request, "index.html")

def about(request):
    return render(request, "about.html")

def menu(request):
    menu_data = Menu.objects.all()
    return render(request, "menu.html", {"menu": menu_data})

def display_menu_item(request, pk=None): 
    if pk: 
        menu_item = Menu.objects.get(pk=pk) 
    else: 
        menu_item = "" 
    return render(request, "menu_item.html", {"menu_item": menu_item}) 

def book(request):
    form = BookingForm()
    if request.method == "POST":
        form = BookingForm(request.POST)
        if form.is_valid():
            form.save()
    context = {"form": form}
    return render(request, "book.html", context)

def reservations(request):
    bookings_data = Booking.objects.all()
    booking_json = serializers.serialize('json', bookings_data)
    return render(request, "reservations.html", {"bookings": booking_json})

@csrf_exempt
def bookings(request):
    if request.method == "POST":
        data = json.loads(request.body)
        exist = Booking.objects.filter(
            reservation_date=data["reservation_date"],
            reservation_slot=data["reservation_slot"]
        ).exists()
        
        if not exist:
            booking = Booking(
                first_name=data["first_name"],
                reservation_date=data["reservation_date"],
                reservation_slot=data["reservation_slot"],
            )
            booking.save()
            return HttpResponse(json.dumps({'status': 'success'}), content_type="application/json")
        else:
            return HttpResponse(json.dumps({'error': 1}), content_type="application/json")

    date = request.GET.get("date", datetime.today().strftime('%Y-%m-%d'))
    bookings_data = Booking.objects.filter(reservation_date=date)
    booking_json = serializers.serialize("json", bookings_data)
    
    return HttpResponse(booking_json, content_type="application/json")

# --- NOWE WIDOKI API (Dla Insomnii i zaliczenia kursu) ---

class MenuItemsView(generics.ListCreateAPIView):
    queryset = Menu.objects.all()
    serializer_class = MenuSerializer

class SingleMenuItemView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Menu.objects.all()
    serializer_class = MenuSerializer

class BookingViewSet(generics.ListCreateAPIView):
    # Dodałem wymóg zalogowania, żeby odhaczyć punkt o "Authentication"
    permission_classes = [IsAuthenticated] 
    queryset = Booking.objects.all()
    serializer_class = BookingSerializer