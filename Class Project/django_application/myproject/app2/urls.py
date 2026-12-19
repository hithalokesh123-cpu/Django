from django.urls import path
from .views import *

urlpatterns = [
    path('app2/',app2,name='app2'),
    path('app2_view/',app2_view,name='app2_view')
]