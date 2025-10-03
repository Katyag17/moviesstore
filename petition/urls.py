from django.urls import path
from . import views

app_name = "petition"

urlpatterns = [
    path("", views.petitions_list, name="petitions_list"),
    path("new", views.create_petition, name="create_petition"),
    path("<int:petition_id>/vote", views.vote_petition, name="vote_petition")
]