from django.urls import path
from . import views




urlpatterns=[ path("",views.generator, name="generetor"),
             path("generated/",views.generated, name="generated"),
             path("validated/", views.validated_numbers_view, name="validated")

             ]