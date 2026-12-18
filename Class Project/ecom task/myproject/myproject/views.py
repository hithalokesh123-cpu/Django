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
        elif h.lower() == 'none':
            return render(request,'healthcare.html')