from django.contrib import admin
from .models import Event, Booking, PastEvent

@admin.register(Event)
class EventAdmin(admin.ModelAdmin):
    list_display = ('name', 'price', 'is_past_event')
    list_filter = ('is_past_event',)
    search_fields = ('name',)

@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):
    list_display = (
        'get_user',  # user_name ki jagah
        'event',
        'advance_paid',
        'advance_approved',
        'full_paid',
        'completed'
    )
    list_filter = ('advance_paid', 'advance_approved', 'full_paid', 'completed')
    search_fields = ('user__username', 'email', 'phone', 'event__name')
    actions = ['approve_advance', 'mark_full_paid', 'mark_completed']

    # Display username instead of user object
    def get_user(self, obj):
        return obj.user.username
    get_user.short_description = 'User'

    # Admin actions
    def approve_advance(self, request, queryset):
        updated = queryset.update(advance_approved=True)
        self.message_user(request, f"{updated} booking(s) advance approved.")
    approve_advance.short_description = "Approve 50% advance payment"

    def mark_full_paid(self, request, queryset):
        updated = queryset.update(full_paid=True)
        self.message_user(request, f"{updated} booking(s) marked full paid.")
    mark_full_paid.short_description = "Mark full payment done"

    def mark_completed(self, request, queryset):
        updated = queryset.update(completed=True)
        self.message_user(request, f"{updated} booking(s) marked completed.")
    mark_completed.short_description = "Mark event completed"

@admin.register(PastEvent)
class PastEventAdmin(admin.ModelAdmin):
    list_display = ('event',)
    search_fields = ('event__name',)
