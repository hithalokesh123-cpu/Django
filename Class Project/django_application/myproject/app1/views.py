from django.shortcuts import render

# Create your views here.

def app1(request):
    return render(request,'app1.html')

def app_view(req):
    return render(req,'app1_views.html')