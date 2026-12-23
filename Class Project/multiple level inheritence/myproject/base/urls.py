from django.urls import path
from .views import *

urlpatterns = [
   path('',home,name='home'),
   path('t1/',t1,name='t1')
]