from django.shortcuts import render

def home(request):
    return render(request,'home.html')

def Fashion(request,c):
        if c.lower() == 'mens':
            return render(request,'mens.html')
        elif c.lower() == 'womens':
            return render(request,'womens.html') 
        elif c.lower() == 'kids':
            return render(request,'kids.html') 
        else:
           return render(request,'Fashion.html')

def healthcare(request,h):
        if h.lower() == 'skin-care': 
            return render(request,'skin-care.html')
        elif h.lower() == 'medicine': 
            return render(request,'medicine.html')
        elif h.lower() == 'tablets': 
            return render(request,'tablets.html')
        else:
            return render(request,'healthcare.html')


def Accessories(request,a):
     if a.lower() == 'key_chain':
         return render(request,'key_chain.html')
     elif a.lower() == 'watch':
        return render(request,'watch.html')
     elif a.lower() == 'wallet':
        return render(request,'wallet.html')
     elif a.lower() == 'none':
        return render(request,'Accessories.html')


def footwear(request,f):
    if f.lower() == 'shoes':
        return render(request,'shoes.html')
    elif f.lower() == 'sandel':
        return render(request,'sandel.html')
    if f.lower() == 'sports_shoes':
        return render(request,'sports_shoes.html')
    elif f.lower() == 'none':
        return render(request,'footwear.html')

def electronics(request,e):
    if e.lower() == 'none':
        return render(request,'electronics.html')
    elif e.lower() == 'mobile':
        return render(request,'mobile.html')
    elif e.lower() == 'laptop':
        return render(request,'laptop.html')
    elif e.lower() == 'home_appliances':
        return render(request,'home_appliances.html')