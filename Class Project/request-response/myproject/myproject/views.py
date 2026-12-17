
#^ here we are going to write our business logic
from django.http import HttpResponse


def r1(request):
    return HttpResponse("this your first response to the browser")

def r2(request):
    print("this the request",request)                         #this the request <WSGIRequest: GET '/'>
    d='this is you second response'
    return HttpResponse(d)

def a1(reqest):
     return HttpResponse('THis your a1 view function')

def s2(request):
    return HttpResponse('this from s2 view function')

def d3(request):
    return HttpResponse('this is the last view function')



