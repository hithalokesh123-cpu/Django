from django.shortcuts import render

#^ using anchar tag navihate from homepage to main page using url dtl==> it is static url
def home(request):
    return render(request,'home.html')

def main(request):
    return render(request,'main.html')

#^ user input taken from the browser using path converter ==> it is dynamic url
def response(request,num):
    print('the value is:',num)
    if(num==1):
        return render(request,'response1.html')
    elif(num==2):
        return render(request,'response2.html')
    elif(num==3):
        return render(request,'response3.html')

def any(request,value):
    print(' The browser given value are:',value)
    return render(request,'response1.html')