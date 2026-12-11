from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.core.validators import RegexValidator
from .models import User, Booking


class RegisterForm(UserCreationForm):
    email = forms.EmailField(required=True)
    username = forms.CharField(
        label="Логин",
        min_length=6,
        max_length=20,
        validators=[
            RegexValidator(
                regex=r"\A[a-zA-Z0-9]+\Z",
                message="Допускаются только латинские буквы и цифры",
            )
        ],
    )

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
    review = forms.CharField(label="Отзыв", widget=forms.Textarea(attrs={"rows": 4}))

    class Meta:
        model = Booking
        fields = ("review",)
        labels = {"review": "Ваш отзыв"}
