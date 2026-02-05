from django import forms

class SignupForm(forms.Form):
    nombre = forms.CharField(
        label="Nombre",
        widget=forms.TextInput(attrs={
            "class": "form-control form-control-lg",
            "placeholder": "Tu nombre"
        })
    )

    email = forms.EmailField(
        label="Correo electrónico",
        widget=forms.EmailInput(attrs={
            "class": "form-control form-control-lg",
            "placeholder": "you@email.com"
        })
    )

    password1 = forms.CharField(
        label="Contraseña",
        widget=forms.PasswordInput(attrs={
            "class": "form-control form-control-lg",
            "placeholder": "••••••••"
        })
    )

    password2 = forms.CharField(
        label="Confirmar contraseña",
        widget=forms.PasswordInput(attrs={
            "class": "form-control form-control-lg",
            "placeholder": "••••••••"
        })
    )

    accept_terms = forms.BooleanField(
        label="Acepto términos y condiciones",
        required=True,
        widget=forms.CheckboxInput(attrs={
            "class": "form-check-input"
        })
    )
    
class LoginForm(forms.Form):
    email = forms.EmailField(
        label="Correo electrónico",
        widget=forms.EmailInput(attrs={
            "class": "form-control form-control-lg",
            "placeholder": "you@email.com"
        })
    )

    password = forms.CharField(
        label="Contraseña",
        widget=forms.PasswordInput(attrs={
            "class": "form-control form-control-lg",
            "placeholder": "••••••••"
        })
    )

    accept_terms = forms.BooleanField(
        label="Acepto términos y condiciones",
        required=True,
        widget=forms.CheckboxInput(attrs={
            "class": "form-check-input"
        })
    )