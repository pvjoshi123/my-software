from urllib import request
from django.forms import PasswordInput
from django.contrib.auth import authenticate, login
from django.shortcuts import redirect, render
from django.contrib import messages 
from .models import Ayush
import datetime
from .models import *

# Create your views here.
# View for register page 
def Registerpage(request): 
        return render(request,"app/register.html")



#Views for USer Registration
def UserRegister(request):
    if request.method == "POST":
        fname = request.POST.get("fname")
        lname = request.POST.get("lname")
        email = request.POST.get("email")
        contact = request.POST.get("contact")
        password = request.POST.get("password")
        cpassword = request.POST.get("cpassword")

        # USER already exists 
        user = User.objects.filter(Email=email)

        if user:
            message = "User with this email already exists"
            return render(request, "app/register.html", {'msg': message})
        else:
            if password == cpassword:
                new_user = User.objects.create(Firstname=fname, Lastname=lname, Email=email, Contact=contact, Password=password)
                message = "User registered successfully"
                return render(request, "app/login.html", {'msg': message})
            else:
                message = "Password and Confirm Password do not match"
                return render(request, "app/register.html", {'msg': message})
    # If not POST, show the registration page
   



#Login Page View
def Loginpage(request):
    return render(request,"app/login.html")



#Login User view
# def LoginUser(request):
#     if request.method == "POST":
#         email = request.POST.get("email")
#         password = request.POST.get("password")

#         # Check if user exists with given email       
       
#         user = User.objects.filter(Email=email)

#         if user:
#           #Getting User Data in Session
#             if user.Password == password:
#                 request.session['Firstname'] = user.Firstname
#                 request.session['Lastname'] = user.Lastname
#                 request.session['Email'] = user.Email
#                 message = "Login successful"
#                 return render(request, "app/home.html", {'msg': message})
#             else:
#                  message = "invalid Password  "
#                  return render(request, "app/login.html", {'msg': message})
#         else:
#             message="Email and Username not Exitst Now ! Register"  
#             return render(request, "app/register.html",{'msg': message})
# #...existing code...


def LoginUser(request):
    if request.method == "POST":
        email = request.POST.get("email")
        password = request.POST.get("password")

        try:
            # Check if user exists with given email
            user = User.objects.get(Email=email)

            # Verify password
            if user.Password == password:
                # Store user data in session
                request.session['Firstname'] = user.Firstname
                request.session['Lastname'] = user.Lastname
                request.session['Email'] = user.Email

                message = "Login successful"
                return render(request, "app/dashboard.html", {'msg': message})
            else:
                message = "Invalid Password"
                return render(request, "app/login.html", {'msg': message})

        except User.DoesNotExist:
            message = "Email not found. Please Register!"
            return render(request, "app/register.html", {'msg': message})

    # If GET request → show login page
    return render(request, "app/login.html")


# Ayushpage 
def AyushPage(request):
    # q = request.GET.get('q', '').strip()
    # results = []
    # if q:
    #     results = Ayush.objects.filter(name__icontains=q)
    ayush_list = Ayush.objects.order_by('name').values('name', 'solution')
    return render(request, "app/ayushpage.html", {"ayush_list": ayush_list})
   
# ...existing code...
#Dashboard View
def Dashboard(request):
    return render(request,"app/dashboard.html")

#Quotation Page View
def QuotationPage(request):
    # purely render template; calculations and PDF are client-side
    return render(request, "app/quotation.html")
def POSPage(request):
    items = Item.objects.all()
    return render(request, "app/pos.html", {"items": items})

def add_item(request):
    if request.method == "POST":

        name = request.POST.get("name")
        price = request.POST.get("price")
        gst = request.POST.get("gst")
        created_at = request.POST.get("created_at")
        image = request.FILES.get("image")

        # CHECK IF ITEM ALREADY EXISTS
        if Item.objects.filter(name__iexact=name).exists():
            messages.error(request, "❌ Item already added!")
            return redirect("additem")

        # SAVE NEW ITEM
        Item.objects.create(
            name=name,
            price=price,
            gst=gst,
            created_at=created_at,
            image=image
        )

        messages.success(request, "✅ Item added successfully!")
        return redirect("additem")

    # SHOW ALL ITEMS IN TABLE
    items = Item.objects.all().order_by("-id")

    return render(request, "app/additem.html", {"items": items})


#  ...existing code...

##############Admin Loginpage###########
def AdminLoginpage(request):
    return render(request,"app/admin/loginpage.html")
def AdminDashboard(request):
    users = User.objects.all().order_by('id')
    users_count = users.count()
    return render(request, "app/admin/dashboard.html", {
        "users_count": users_count})  # pass it to template
#Admin Login User view
def AdminLogin(request):
    if request.method == "POST":
        username = request.POST['username']
        password = request.POST['password']

        # Check if admin exists with given username       
       
        if username == "admin" and password == "admin123":
            request.session['username'] = username
            request.session['password'] = password
            return redirect('admindashboard')                 
        else:
         message="Invalid Admin Credentials"  
         return render(request, "app/admin/loginpage.html",{'msg': message})        
def UserList(request):
         users = User.objects.all().order_by('id')
         return render(request, "app/admin/user_list.html", {"users": users})