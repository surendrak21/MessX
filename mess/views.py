from django.shortcuts import render, redirect
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required
from django.utils import timezone
from datetime import date
from .models import ExtraItem, Booking


def home(request):
    return render(request, "mess/home.html")


@login_required
def booking_redirect(request):
    # Booking tab par click karte hi lunch par bhej do
    return redirect('booking_lunch')


@login_required
def lunch_booking_view(request):
    return _handle_booking(request, meal_type='lunch')


@login_required
def dinner_booking_view(request):
    return _handle_booking(request, meal_type='dinner')


def _handle_booking(request, meal_type):
    today = timezone.localdate()

    items = ExtraItem.objects.filter(meal_type=meal_type, is_active=True)

    message = None
    if request.method == "POST":
        item_id = request.POST.get("item")
        quantity = request.POST.get("quantity") or "1"
        date_str = request.POST.get("date") or str(today)

        try:
            qty = int(quantity)
            if qty <= 0:
                qty = 1
        except ValueError:
            qty = 1

        try:
            meal_date = date.fromisoformat(date_str)
        except ValueError:
            meal_date = today

        if item_id:
            try:
                item = ExtraItem.objects.get(id=item_id, meal_type=meal_type)
                Booking.objects.create(
                    user=request.user,
                    item=item,
                    quantity=qty,
                    date=meal_date,
                )
                message = "Booking successful!"
            except ExtraItem.DoesNotExist:
                message = "Selected item not available."

    todays_bookings = Booking.objects.filter(
        user=request.user,
        date=today,
        item__meal_type=meal_type,
    ).select_related('item')

    template_name = "mess/lunch_booking.html" if meal_type == 'lunch' else "mess/dinner_booking.html"

    context = {
        "meal_type": meal_type,
        "items": items,
        "todays_bookings": todays_bookings,
        "today": today,
        "message": message,
    }
    return render(request, template_name, context)


def register_view(request):
    if request.method == "POST":
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)   # register ke baad auto login
            return redirect("home")
    else:
        form = UserCreationForm()

    return render(request, "mess/register.html", {"form": form})


def login_view(request):
    if request.method == "POST":
        form = AuthenticationForm(data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect("home")
    else:
        form = AuthenticationForm()

    return render(request, "mess/login.html", {"form": form})


def logout_view(request):
    logout(request)
    return redirect("home")
