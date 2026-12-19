from django.urls import path
from .views import *

urlpatterns = [
    path('app3/',app3,name='app3'),
    path('app3_view/',app3_view,name="app3_view")
]