# events/forms.py
from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from .models import Booking


# ---------------- Booking Form ----------------
class BookingForm(forms.ModelForm):
    ADVANCE_CHOICES = (
        (True, 'Yes, I will pay 50% advance now (Cash to Admin)'),
        (False, 'No, I will pay later'),
    )
    advance_paid = forms.TypedChoiceField(
        choices=ADVANCE_CHOICES,
        widget=forms.RadioSelect,
        coerce=lambda x: x == 'True',   # ✅ string → bool
        label="Advance Payment"
    )

    class Meta:
        model = Booking
        fields = ['event_date', 'location', 'guests', 'advance_paid', 'special_requests']
        widgets = {
            'event_date': forms.DateInput(attrs={'type': 'date'}),
            'special_requests': forms.Textarea(attrs={'rows': 4}),
        }


# ---------------- Signup Form ----------------
class SignUpForm(UserCreationForm):
    email = forms.EmailField(required=True, widget=forms.EmailInput(attrs={'placeholder': 'Email'}))
    username = forms.CharField(max_length=100, widget=forms.TextInput(attrs={'placeholder': 'Username'}))
    password1 = forms.CharField(widget=forms.PasswordInput(attrs={'placeholder': 'Password'}))
    password2 = forms.CharField(widget=forms.PasswordInput(attrs={'placeholder': 'Confirm Password'}))

    class Meta:
        model = User
        fields = ['username', 'email', 'password1', 'password2']


# ---------------- Login Form ----------------
class LoginForm(AuthenticationForm):
    username = forms.CharField(
        max_length=100,
        required=True,
        widget=forms.TextInput(attrs={'placeholder': 'Username'})
    )
    password = forms.CharField(
        required=True,
        widget=forms.PasswordInput(attrs={'placeholder': 'Password'})
    )
