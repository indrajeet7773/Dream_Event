from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth import login as auth_login, logout as auth_logout
from django.contrib import messages
from django.contrib.auth.forms import UserCreationForm
from django.http import JsonResponse
from django.views.decorators.http import require_POST
from django.views.decorators.csrf import csrf_exempt
from .models import Event, PastEvent, Booking
from .forms import BookingForm, SignUpForm, LoginForm

# Home Page 
def home(request):
    events = Event.objects.filter(is_past_event=False)
    return render(request, 'events/home.html', {'events': events})

# Past Events 
def past_events(request):
    past_events = PastEvent.objects.all()
    return render(request, 'events/past_events.html', {'past_events': past_events})

# Signup 
def signup_view(request):
    if request.method == "POST":
        form = SignUpForm(request.POST)
        if form.is_valid():
            user = form.save()
            messages.success(request, "🎉 Account created successfully! Please login.")
            return redirect("login")
        else:
            messages.error(request, "⚠️ Signup failed, please try again.")
    else:
        form = SignUpForm()
    return render(request, "events/signup.html", {"form": form})

# Login 
def login_view(request):
    if request.method == 'POST':
        form = LoginForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            auth_login(request, user)
            messages.success(request, f"👋 Welcome back {user.username}!")
            next_url = request.GET.get('next')
            return redirect(next_url or 'home')
        else:
            messages.error(request, "❌ Invalid username or password")
    else:
        form = LoginForm()
    return render(request, 'events/login.html', {'form': form})

# Logout
def logout_view(request):
    auth_logout(request)
    messages.info(request, "👋 You have been logged out.")
    return redirect('login')

# Book Event
@login_required(login_url='/login/')
def book_event(request, event_id):
    event = get_object_or_404(Event, id=event_id)
    
    existing_booking = Booking.objects.filter(event=event, user=request.user).first()

    if existing_booking:
        messages.info(request, "ℹ️ You already have a booking for this event, but you can create another one if you want.")

    if request.method == 'POST':
        form = BookingForm(request.POST)
        if form.is_valid():
            booking = form.save(commit=False)
            booking.event = event
            booking.user = request.user
            booking.save()
            messages.success(request, "✅ Event booked successfully!")
            return redirect('booking_success', booking_id=booking.id)
    else:
        form = BookingForm()

    return render(request, 'events/book_event.html', {
        'form': form,
        'event': event
    })

# Booking Success 
@login_required(login_url='/login/')
def booking_success(request, booking_id):
    booking = get_object_or_404(Booking, id=booking_id, user=request.user)
    return render(request, 'events/booking_success.html', {'booking': booking})

# My Bookings 
@login_required
def my_bookings(request):
    user_bookings = Booking.objects.filter(user=request.user).select_related('event')
    return render(request, 'events/my_bookings.html', {'bookings': user_bookings})

# Cancel Booking
@csrf_exempt
@require_POST
@login_required
def cancel_booking(request, booking_id):
    try:
        booking = Booking.objects.get(id=booking_id, user=request.user)
        
        # Check if advance payment was made
        if booking.advance_paid:
            return JsonResponse({
                'success': False, 
                'message': 'Cannot cancel booking with advance payment'
            })
            
        # Delete the booking
        booking.delete()
        
        return JsonResponse({'success': True})
        
    except Booking.DoesNotExist:
        return JsonResponse({
            'success': False, 
            'message': 'Booking not found'
        })