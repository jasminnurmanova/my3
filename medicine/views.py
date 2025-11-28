from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.
def medicine1(request):
    return HttpResponse('fanigan')

def medicine2(request):
    return HttpResponse('Kyupen')
