"""
URL configuration for tutorgen project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path

from development import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('',views.loadpage,name="home.html"),
    path('homeurl',views.loadpage),
    path('abouturl', views.loadaboutpage),
    path('servicesurl', views.loadservicepage),
    path('paymenturl', views.loadpaymentpage),
    path('signinurl', views.loadloginpage),
    path('signupurl', views.loadregistrationpage),
    path('contacturl', views.loadcontactpage),
    path('tutorsignupurl', views.loadtutorsignuppage),
    path('schoolsignupurl', views.loadschoolsignuppage),
    path('collegesignupurl', views.loadcollegesignuppage),
    path('loginurl', views.loadloginpage),
    path('companyloginurl',views.loadcompanyloginpage),
    path('company_dashboardurl',views.loadcompany_dashboardpage),
    path('schoolstu_dashboardurl',views.loadschoolstu_dashboardpage),
    path('collegestu_dashboardurl',views.loadcollegestu_dashboardpage),
    path('myprofileurl',views.loadmyprofilepage),

    path('tutor_dashboardurl',views.loadtutor_dashboardpage),

    path('tutorsignupdbcode',views.tutorsignupdb),

    path('schoolsignupdbcode',views.schoolsignupdb),

    path('collegesignupdbcode',views.collegesignupdb),

    path('companyloginurl',views.loadcompanyloginpage),
    path('logindbcode',views.logindb),
    path('companylogindb',views.companylogin),

#company password setting
    path('companypasswordurl',views.companypassword),

    path('viewclonerequesturl',views.clonerequest),

    path('orderdburl',views.loadtutorrequest),
    path('tutorsectionurl',views.loadtutorrequest),

#tutor clone order
    path('viewcloneorderurl',views.loadtutorclonereqpage),
    path('tutorclonedb',views.loadtutorclonedbpage),

#tutor delete password
    path('deletepassurl',views.loaddeletepasspage),
    path('deleteaccdb',views.deletedbcode),

#schoolstu delete password
    path('schdeleteaccurl',views.loadschdeleteaccpage),
    path('deleteschaccdb',views.deletedbcode),
#collegestu delete password
    path('clgdeleteaccurl',views.loadclgdeleteaccpage),
    path('deleteclgaccdb',views.deletedbcode),

#contact form
    path('contacturl',views.loadcontactpage),
    path('contactformdb',views.contacttabledb),
#sign out
    path('signouturl', views.loadpage),
#tutor password setting
    path('passsettingurl', views.tutorpassword),
    path('tutorpassurl',views.LoadTutorPasswordCode),
#company password setting
    path('companypasswordurl', views.companypassword),
    path('companypassurl',views.LoadcompanyPasswordCode),
#schoolstu password setting
    path('schpasssettingurl', views.schoolstupassword),
    path('schoolstupassurl',views.LoadschoolstuPasswordCode),
#collegestu password setting
    path('passsettingurl', views.schoolstupassword),
    path('collegestupassurl',views.LoadcollegestuPasswordCode),


]