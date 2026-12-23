from django.urls import path
from .views import *

urlpatterns = [
    path('app2/<str:a2>',app2,name='app2')
  
]