from django.contrib import admin
from django.urls import path
from django.shortcuts import render


def menu_test(request):
    return render(request, 'menu/menu.html')


urlpatterns = [
    path('admin/', admin.site.urls),
    path('', menu_test, name='menu_test'),
]