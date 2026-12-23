from django.shortcuts import render

# Create your views here.
def home(req):
    return render(req,'home.html')

def t1(req):
    return render(req,'t1.html')
