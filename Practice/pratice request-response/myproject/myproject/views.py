from django.http import HttpResponse
from django.shortcuts import render

def call(request):
    return HttpResponse('THis the response from the server')

def fun1(req):
    return render(req,'home.html')

def func2(request,val):
    return render(request,'about.html')
