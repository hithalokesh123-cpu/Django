from django.shortcuts import render

# Create your views here.
def app1(req,a1='none'):
    if a1.lower() == 't1':
        return render(req,'t1.html')
    elif a1.lower() == 't2':
        return render(req,'t2.html')
    else:
        return render(req,'t1.html')