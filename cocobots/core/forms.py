from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.core.exceptions import ValidationError
from .models import CustomUser, Profile


class SignupForm(UserCreationForm):
    nombre = forms.CharField(
        widget=forms.TextInput(attrs={
            'placeholder': 'Nombre',
            'class': 'w-full py-2 px-3 rounded-xl'
        })
    )

    email = forms.EmailField(
        widget=forms.EmailInput(attrs={
            'placeholder': 'Correo electrónico',
            'class': 'w-full py-2 px-3 rounded-xl'
        })
    )

    password1 = forms.CharField(
        widget=forms.PasswordInput(attrs={
            'placeholder': 'Contraseña',
            'class': 'w-full py-2 px-3 rounded-xl'
        })
    )

    password2 = forms.CharField(
        widget=forms.PasswordInput(attrs={
            'placeholder': 'Confirmar contraseña',
            'class': 'w-full py-2 px-3 rounded-xl'
        })
    )

    accept_terms = forms.BooleanField(
        required=True,
        label="Acepto Términos y Condiciones",
        error_messages={'required': 'Debes aceptar los Términos y Condiciones.'}
    )

    class Meta:
        model = CustomUser
        fields = ('nombre', 'email', 'password1', 'password2', 'accept_terms')

    def clean_email(self):
        email = self.cleaned_data.get('email', '').strip().lower()
        if CustomUser.objects.filter(email__iexact=email).exists():
            # CA3
            raise ValidationError("El correo ya existe.")
        return email

    def save(self, commit=True):
        user = super().save(commit=False)

        # CA2: rol Cliente / usuario cliente
        user.is_client = True

        # Activa inmediatamente (sin verificación)
        user.is_active = True

        # Asegura que guardamos email normalizado
        user.email = self.cleaned_data['email'].strip().lower()

        if commit:
            user.save()
            Profile.objects.create(
                user=user,
                user_type='client',
            )
        return user