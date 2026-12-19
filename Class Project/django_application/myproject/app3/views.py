from django.shortcuts import render

# Create your views here.
def app3(req):
    return render(req,'app3.html')

def app3_view(req):
    return render(req,'app3_view.html')