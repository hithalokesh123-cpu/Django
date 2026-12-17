from django.shortcuts import render

def home(req):
    return render(req,'home.html')

def login(req):
    return render(req,'login.html')

def contact(req):
    return render(req,'contact.html')

def dashboard(req):
    return render(req,'dashboard.html')


# ^ css
def main(request):
    return render(request,'main.html')