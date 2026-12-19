from django.shortcuts import render

# Create your views here.
def app2(request):
    return render(request,'app2.html')

def app2_view(req):
    return render(req,'app2_view.html')