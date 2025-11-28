from django.urls import path
from .views import pharmacist1,pharmacist2

urlpatterns=[
    path('pharmacist1/',pharmacist1),
    path('pharmacist2/', pharmacist2)
]