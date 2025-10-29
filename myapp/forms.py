from django import forms
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth.models import User

class RegisterForm(UserCreationForm):
    name = forms.CharField(max_length=100, required=True)
    email = forms.EmailField(required=True)
    role = forms.ChoiceField(choices=[
        ('user', 'User'),
        ('municipal', 'Municipal'),
    ], required=True)
    password2 = forms.CharField(
        label="Confirm Password",
        widget=forms.PasswordInput,
        help_text=None
    )

    class Meta:
        model = User
        fields = ("name", "email", "role", "password1", "password2")

class LoginForm(AuthenticationForm):
    username = forms.EmailField(label="Email")
    role = forms.ChoiceField(choices=[
        ('user', 'User'),
        ('municipal', 'Municipal'),
    ], required=True)

    # -----------------------------
# AI Waste Detection Upload Form
# -----------------------------
class WasteUploadForm(forms.Form):
    image = forms.ImageField(label='Upload Waste Image')
