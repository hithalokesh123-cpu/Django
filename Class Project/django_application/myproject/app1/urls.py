from django.urls import path
from .views import *

urlpatterns = [
   path('app1/',app1,name='app1'),
   path('app_view/',app_view,name='app_view') 
]