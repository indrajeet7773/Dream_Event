# events/urls.py
from django.urls import path
from . import views

urlpatterns = [
    # Home and past events
    path('', views.home, name='home'),
    path('past-events/', views.past_events, name='past_events'),

    # Booking related
    path('book-event/<int:event_id>/', views.book_event, name='book_event'),
    path('booking-success/<int:booking_id>/', views.booking_success, name='booking_success'),
    path('my-bookings/', views.my_bookings, name='my_bookings'),
    path('cancel-booking/<int:booking_id>/', views.cancel_booking, name='cancel_booking'),

    # Authentication
    path('signup/', views.signup_view, name='signup'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
]