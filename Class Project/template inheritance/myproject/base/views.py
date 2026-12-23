from django.shortcuts import render

# Create your views here.
def home(req):
    return render(req,'home.html')

def t1(req):
    return render(req,'t1.html')

def t2(req):
    return render(req,'t2.html')

def t3(req):
    return render(req,'t3.html')