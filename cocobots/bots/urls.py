from django.urls import path
from . import views

app_name = "bots"

urlpatterns = [
    path("dashboard/", views.dashboard, name="dashboard"),
    path("<int:bot_id>/", views.bot_detail, name="detail"),
    path("conversations/<int:conversation_id>/", views.conversation_detail, name="conversation_detail"),
]
