"""from django.shortcuts import render

# Create your views here.

def index(request):
    return render(request, 'core/index.html')

def login_view(request):
    return render(request, 'core/login.html')
    
def login_view(request):
    return render(request, 'core/login.html')

def signup(request):
    return render(request, 'core/signup.html')"""

# views.py
from django.shortcuts import render, redirect
from django.contrib.auth import get_user_model
from django.contrib.auth import login, authenticate, logout
from django.contrib.auth.decorators import login_required
from django.db import IntegrityError

from .forms import SignupForm, LoginForm

#------------------------------------
# IMPORT TU MODELO DE USUARIO PERSONALIZADO
from .models import CustomUser
#------------------------------------

User = get_user_model()



def index(request):
    return render(request, 'core/index.html')
"""
def login_view(request):
    message = ""

    if request.method == "POST":
        form = LoginForm(request.POST)

        if form.is_valid():
            email = form.cleaned_data["email"].strip().lower()
            password = form.cleaned_data["password"]

        else:
            # Como username = email
            user = authenticate(
                request,
                username=email,
                password=password
            )

            if user is not None:
                login(request, user)
                return redirect("core:index")
            else:
                form.add_error(
                    None,
                    "Correo o contraseña incorrectos."
                )
    else:
        form = LoginForm()

    return render(
        request,
        "core/login.html",
        {
            "form": form,
            "message": message
        }
    )"""


def login_view(request):
    message = ""

    if request.method == "POST":
        form = LoginForm(request.POST)

        if form.is_valid():
            email = form.cleaned_data["email"].strip().lower()
            password = form.cleaned_data["password"]

            # ✅ authenticate debe ir AQUÍ (cuando el form es válido)
            user = authenticate(request, username=email, password=password)

            if user is not None:
                login(request, user)
                # ✅ redirect al dashboard
                return redirect("bots:dashboard")
            else:
                form.add_error(None, "Correo o contraseña incorrectos.")
        # si NO es válido, cae al render y muestra errores
    else:
        form = LoginForm()

    return render(request, "core/login.html", {"form": form, "message": message})


def signup(request):
    message = ""

    if request.method == "POST":
        form = SignupForm(request.POST)

        if form.is_valid():
            nombre = form.cleaned_data["nombre"].strip()
            email = form.cleaned_data["email"].strip().lower()
            password1 = form.cleaned_data["password1"]
            password2 = form.cleaned_data["password2"]
            accept_terms = form.cleaned_data["accept_terms"]

            # Validación extra de contraseñas (además del form.is_valid)
            if password1 != password2:
                form.add_error("password2", "Las contraseñas no coinciden.")
            elif not accept_terms:
                form.add_error("accept_terms", "Debes aceptar los términos y condiciones.")
            else:
                # Username: usa email (común) o crea uno a partir del email
                username = email

                try:
                    user = User.objects.create_user(
                        username=username,
                        email=email,
                        password=password1
                    )

                    # Guarda el nombre en first_name (o ajusta a tu necesidad)
                    user.first_name = nombre
                    user.save()

                    # Opcional: iniciar sesión automáticamente
                    login(request, user)

                    message = "¡Cuenta creada con éxito!"
                    # Redirige a donde quieras (home, dashboard, etc.)
                    return redirect("core:index")

                except IntegrityError:
                    # Username/email repetidos (depende tu configuración)
                    form.add_error("email", "Ya existe una cuenta con este correo.")
        # si no es válido, el template ya muestra errors
    else:
        form = SignupForm()

    return render(request, "core/signup.html", {"form": form, "message": message})


@login_required
def logout_view(request):
    if request.method == "POST":
        logout(request)
    return redirect("core:index")
