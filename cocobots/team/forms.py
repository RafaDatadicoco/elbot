from django import forms
from django.contrib.auth import get_user_model
from django.contrib.auth.password_validation import validate_password
from django.core.exceptions import ValidationError

User = get_user_model()


class UserManagementForm(forms.Form):
    nombre = forms.CharField(
        label="Nombre",
        widget=forms.TextInput(
            attrs={
                "class": "form-control",
                "placeholder": "Nombre del usuario",
            }
        ),
    )
    email = forms.EmailField(
        label="Correo electronico",
        widget=forms.EmailInput(
            attrs={
                "class": "form-control",
                "placeholder": "usuario@empresa.com",
            }
        ),
    )
    password = forms.CharField(
        label="Contrasena temporal",
        widget=forms.PasswordInput(
            attrs={
                "class": "form-control",
                "placeholder": "********",
            }
        ),
    )
    role = forms.ChoiceField(
        label="Rol",
        choices=User.ROLE_CHOICES,
        widget=forms.Select(attrs={"class": "form-select"}),
    )
    is_active = forms.BooleanField(
        label="Usuario activo",
        required=False,
        initial=True,
        widget=forms.CheckboxInput(attrs={"class": "form-check-input"}),
    )

    def clean_nombre(self):
        nombre = self.cleaned_data["nombre"].strip()
        if len(nombre) < 2:
            raise ValidationError("El nombre debe tener al menos 2 caracteres.")
        return nombre

    def clean_email(self):
        email = self.cleaned_data["email"].strip().lower()
        if User.objects.filter(email=email).exists():
            raise ValidationError("Ya existe una cuenta con este correo.")
        return email

    def clean_password(self):
        password = self.cleaned_data["password"]
        validate_password(password)
        return password
