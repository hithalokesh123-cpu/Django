from django.shortcuts import render

# Create your views here.
place_data=[ 
    {
    'id':1,
    'name':'Mysore Palace',
    'image':'images/mysuru.webp',
    'state':'Karnataka',
    'category':'Historical',
    'location':'Mysuru',
    'description':'A famous royal palace in karanataka',
    'entry_fee':100
    },

    {
        'id':2,
        'name':'Goa Beach',
        'image':'images/goa.jpeg',
        'state':'Goa',
        'category':'Beach',
        'location':'Goa',
        'description':'A beautiful beach destination',
        'entry_fee':50
    },

    {
        'id':3,
        'name':'Ooty',
        'image':'images/Ooty.webp',
        'state':'Tamil Nadu',
        'category':'Hill Station',
        'location':'Niligiris',
        'description':'A beautiful hill station',
        'entry_fee':50
    },
    {
        'id':4,
        'name':'Hampi',
        'image':'images/hampi.webp',
        'state':'Karnataka',
        'category':'Historical',
        'location':'Vijaynagara',
        'description':'Famous for ancient temples and stone monuments',
        'entry_fee':40
    },

    {
        'id':5,
        'name':'Manali',
        'image':'images/manali.webp',
        'state':'Himachal Pradesh',
        'category':'Hill Station',
        'location':'Kullu Valley',
        'description':'A beautiful mountain desitination',
        'entry_fee':40
    },

    {
        'id':6,
        'name':'Jaipur',
        'image':'images/jaipur.jpeg',
        'state':'Rajasthan',
        'category':'Historical',
        'location':'Jaipur',
        'description':'Known for royal palaces and colourful culture',
        'entry_fee':50
    }
]
def home(request):
    n=[i for i in place_data if i['entry_fee']==50]
    return render(request,'home.html',{'place':n})

def explore(req):
    return render(req,'explore.html',{'place':place_data})

def category(req,c):
    m=[i for i in place_data if i['category'].lower()==c.lower()]
    return render(req,'category.html',{'place':m,'p':c})

def state(req,s):
    n=[i for i in place_data if i['state'].lower()==s.lower()]
    return render(req,'state.html',{'place':n,'d':s})

def About(request):
    return render(request,'About.html')

def view_details(req,v):
    m=[i for i in place_data if i['id']==v]
    return render(req,'view_details.html',{'place':m})
