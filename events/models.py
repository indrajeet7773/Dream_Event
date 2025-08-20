# events/models.py
from django.db import models
from django.contrib.auth.models import User
from decimal import Decimal


# Event 
class Event(models.Model):
    name = models.CharField(max_length=100)
    image = models.ImageField(upload_to='events/')
    price = models.FloatField()
    description = models.TextField(blank=True, null=True)
    is_past_event = models.BooleanField(default=False)  # False = upcoming, True = past

    def __str__(self):
        return self.name
    
    @property
    def advance_price(self):
        """Calculate 50% advance amount"""
        return float(self.price) * 0.5


# Booking 
class Booking(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="bookings")
    event = models.ForeignKey(Event, on_delete=models.CASCADE, related_name="bookings")
    event_date = models.DateField()
    location = models.CharField(max_length=200)
    guests = models.PositiveIntegerField(default=1)  # Number of guests
    special_requests = models.TextField(blank=True, null=True)  # Special requirements

    # Payment status
    advance_paid = models.BooleanField(default=False)     # User paid 50%?
    advance_approved = models.BooleanField(default=False) # Admin approved advance?
    full_paid = models.BooleanField(default=False)        # Full payment done?
    completed = models.BooleanField(default=False)        # Event completed?

    created_at = models.DateTimeField(auto_now_add=True)  # Booking created time
    updated_at = models.DateTimeField(auto_now=True)      # Last updated

    def __str__(self):
        return f"{self.user.username} - {self.event.name}"
    
    @property
    def total_amount(self):
        """Total amount for this booking"""
        return float(self.event.price)
    
    @property
    def advance_amount(self):
        """Advance amount (50% of total)"""
        return float(self.event.price) * 0.5
    
    @property
    def remaining_amount(self):
        """Remaining amount to be paid"""
        if self.advance_paid:
            return float(self.event.price) * 0.5
        return float(self.event.price)


# Past Event
class PastEvent(models.Model):
    event = models.ForeignKey(Event, on_delete=models.CASCADE, related_name="past_events")
    image1 = models.ImageField(upload_to='past_events/')
    image2 = models.ImageField(upload_to='past_events/')
    description = models.TextField()
    review = models.TextField(blank=True, null=True)

    def __str__(self):
        return f"Past: {self.event.name}"