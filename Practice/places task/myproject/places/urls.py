from django.urls import path
from .views import *

urlpatterns = [
    path('',home,name='home'),
    path('explore/',explore,name='explore'),
    path('category/<str:c>',category,name='category'),
    path('state/<str:s>',state,name='state'),
    path('About/',About,name='About'),
    path('view_details/<int:v>',view_details,name='view_details')
]