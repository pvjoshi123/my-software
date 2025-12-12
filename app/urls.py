from django.urls import path,include
from . import views
from django.conf import settings
from django.conf.urls.static import static
urlpatterns = [
    path("",views.Registerpage,name="registerpage"),
    path("register/", views.UserRegister,name="register"),
    path("loginpage/", views.Loginpage,name="loginpage"),
    path("loginuser/", views.LoginUser,name="login"),
    path("ayushpage/", views.AyushPage, name="ayushpage"),
    path("dashboard/", views.Dashboard, name="dashboard"),
    path("quotation/", views.QuotationPage, name="quotation"),  # added quotation path
    path("pos/", views.POSPage, name="pos"),
    path("additem/", views.add_item, name="additem"),
    
  
    #####Admin Loginpage URL#####
    path("adminloginpage/", views.AdminLoginpage, name="adminloginpage"),  # added admin login path
    path("admindashboard/", views.AdminDashboard, name="admindashboard"),  # added admin dashboard path
    path("adminlogin/", views.AdminLogin, name="adminlogin"),  # added admin login user path
    path("userlist/", views.UserList, name="user_list"),  # added user list path
]
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)