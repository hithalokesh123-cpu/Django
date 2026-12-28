from django.shortcuts import render

# Create your views here.
movie_data=[
    {'id':1,
     'name':'Jailor-2',
     'image':'images/j1.jpeg',
     'genre':'Action',
     'language':'Tamil',
     'rating':8.8,
     'release':2026,
     'top':True
     },

    {'id':2,
         'name':'Saalar',
         'image':'images/s1.jpeg',
         'genre':'Action',
         'language':'Telugu',
         'rating':9.5,
         'release':2024,
         'top':True
         },
    {'id':3,
         'name':'KGF-3',
         'image':'images/k.jpeg',
         'genre':'Action',
         'language':'kannada',
         'rating':'yet to shoot',
         'release':'yet to shoot',
         'top':False
         },

    {'id':4,
         'name':'Kantara',
         'image':'images/Kantara.jpeg',
         'genre':'Comedy',
         'language':'kannada',
         'rating':8,
         'release':2022,
         'top':False
         },

    {'id':5,
         'name':'Premada orrahali',
         'image':'images/Prem.jpeg',
         'genre':'Comedy',
         'language':'Kannada',
         'rating':8.5,
         'release':2026,
         'top':True
         },

    {'id':6,
         'name':'Vishvanath & son',
         'image':'images/Vishvanath and sons.jpeg',
         'genre':'Horror',
         'language':'Tamil',
         'rating':8.9,
         'release':2026,
         'top':True
         }   
]
def home(request):
    m=[i for i in movie_data if i['top']==True]
    #print(m)
    return render(request,'home.html',{'movies':m})

def movie(request):
    return render(request,'movie.html',{'mov':movie_data})

def genre(req,g):
    m=[i for i in movie_data if i['genre'].lower()==g.lower()]
    return render(req,'genre.html',{'movie':m,'c':g})

def view_details(req,id):
     m=[i for i in movie_data if i['id']==id]
     #for i in movie_data :
       #if i['id']==id:
        #  m = {'movie':i}
     #return render(req,'view_details.html',m)
     return render(req,'view_details.html',{'movie':m})
    
    