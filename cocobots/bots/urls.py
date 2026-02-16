from django.urls import path
from . import views

app_name = "bots"

urlpatterns = [
    path("dashboard/", views.client_dashboard, name="dashboard"),
    path("<int:bot_id>/", views.bot_detail, name="detail"),
]