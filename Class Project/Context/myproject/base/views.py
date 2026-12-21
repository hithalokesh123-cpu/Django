from django.shortcuts import render

# Create your views here.
def home(req):
    d1='this is one data'
    d2='this is second data'
    l=[10,20,30,40,50]
    #d={  'd1':{'k1':'v1','k2':'v2','k3':'v3'},
      #   'd2':{'k1':'v1','k2':'v2','k3':'v3'},
      #  'd3':{'k1':'v1','k2':'v2','k3':'v3'}
      #}
    
    l1=[
       {'k1':'1','k2':'2','k3':'v3'},
       {'k1':'1','k2':'2','k3':'v3'},
       {'k1':'1','k2':'2','k3':'v3'}
      ]
    #return render(req,'home.html',{'data1':d1,'data2':d2,'data3':l})
    return render(req,'home.html',{'dict':l1})