from django.urls import path
from userdata import views
urlpatterns = [
    path('', views.index),
    path('about', views.about),
    path('contact', views.contact),
    path('form', views.form),
    path('logout', views.logout)
]
