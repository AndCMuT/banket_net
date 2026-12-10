from django import forms
from django.contrib.auth.forms import UserCreationForm
from .models import User, Booking


class RegisterForm(UserCreationForm):
    email = forms.EmailField(required=True)

    class Meta(UserCreationForm.Meta):
        model = User
        fields = (
            "username",
            "full_name",
            "phone",
            "email",
            "password1",
            "password2",
        )
        labels = {"phone": "Телефон"}


class BookingForm(forms.ModelForm):

    class Meta:
        model = Booking
        fields = ("hall", "date", "payment_method")

        widgets = {
            "date": forms.DateInput(attrs={"type": "date"}),
        }


class ReviewForm(forms.ModelForm):
    review = forms.CharField(widget=forms.Textarea(attrs={'rows': 4}))

    class Meta:
        model = Booking
        fields = ("review",)
