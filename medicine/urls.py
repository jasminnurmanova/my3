from django.urls import path
from .views import medicine1,medicine2

urlpatterns=[
    path('medicine1/',medicine1),
    path('medicine2/', medicine2)
]