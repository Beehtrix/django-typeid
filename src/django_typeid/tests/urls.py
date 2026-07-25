from django.urls import path, register_converter

from django_typeid import get_url_converter

from . import models, views

register_converter(get_url_converter(models.TypeIDModel, "id"), "typeid")
register_converter(get_url_converter(models.TypeIDModel_NoPrefix, "id"), "bare_typeid")

urlpatterns = [
    path("example/prefixed/<typeid:id>", views.receive_id_and_serve_200),
    path("example/bare/<bare_typeid:id>", views.receive_id_and_serve_200),
]
