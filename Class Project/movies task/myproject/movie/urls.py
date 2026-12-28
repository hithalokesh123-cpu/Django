from django.urls import path
from.views import *

urlpatterns = [
    path("",home,name='home'),
    path('movie/',movie,name='movie'),
    path('genre/<str:g>',genre,name='genre'),
    path('view_details/<int:id>',view_details,name='view_details')
]
