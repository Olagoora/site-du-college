from django.urls import path
from . import views

# Create your urls here
urlpatterns = [
    # path(
    #     "",
    #     views.home,
    #     name="home",
    # ),
    path(
        # "<slug:token>/ajouter/content/rubrique/",
        "/?/ajouter/content/rubrique/",
        views.content_create,
        name="content_create",
    ),
    path(
        # "<slug:token>/supprimer/content/rubrique/<int:id>/",
        "/?/supprimer/content/rubrique/<int:id>/",
        views.content_delete,
        name="content_delete",
    ),
    path(
        # "<slug:token>/supprimer/content/rubrique/<int:id>/",
        "/?/update/content/rubrique/<int:id>/",
        views.content_update,
        name="content_update",
    ),
]