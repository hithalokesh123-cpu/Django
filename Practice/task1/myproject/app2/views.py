from django.shortcuts import render

# Create your views here.
def app2(req,a2='none'):
    if a2.lower() == 't3':
        return render(req,'t3.html')
    elif a2.lower() == 't4':
            return render(req,'t4.html')