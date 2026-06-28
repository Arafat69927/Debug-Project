
from django.urls import path
from myApp.views import *

urlpatterns = [
    path('', home, name="home"), 
    path('signupPage/',signupPage,name='signupPage'),
    path('logoutPage/',logoutPage,name='logoutPage'),
    path('signinPage/',signinPage,name='signinPage'),
    path('JobFeed/',JobFeed,name='JobFeed'),

    path('MyProfile/', MyProfile, name='MyProfile'),
    path('appliedjob/',appliedjob,name='appliedjob'),
    path('CreateJob/', CreateJob, name='CreateJob'),
    
    path('addjob/',addjob,name='addjob'),
]

