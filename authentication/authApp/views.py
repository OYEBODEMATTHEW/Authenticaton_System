from pyexpat.errors import messages
from urllib import request
from django.shortcuts import redirect, render
from django.contrib.auth.models import User
# Create your views here.
def index(request):
    return render(request, "index.html")

def signup(request):
    if request.method == "post":
     username = request.post["username"]
     fname = request.post["fname"]
     lname = request.post["lname"]
     email = request.post["email"]
     pn = request.post["pn"]
     pass1= request.post["pass1"]
     pass2 = request.post["pass2"]

     if pass1 == pass2:
            
                     myuser = User.objects.create_user(username = username, email = email, password=pass1)
                     myuser.first_name=fname
                     myuser.last_name=lname
                     myuser.phone_number=pn

                     myuser.save()

                     messages.success(request, "Your account has been successfully created.")
                     return redirect('signin')
     else:
         messages.error(request, "Incorrect password")
         return redirect('signup')
       
      
    return render(request, 'signup.html')
    
   






def signin(request):
    return render(request, "signin.html")

def signout(request):
   return redirect("signin")