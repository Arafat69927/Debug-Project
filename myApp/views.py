from django.shortcuts import render,redirect
from django.contrib.auth import authenticate,login,logout
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from myApp.models import *


@login_required
def home(req):
    return render(req, 'home.html')


def signupPage(req):
    if req.method == "POST":
        username = req.POST.get('username')
        email = req.POST.get('email')
        password = req.POST.get('password')
        confirm_password = req.POST.get('confirm_password')
        user_type = req.POST.get('user_type')
        
        if password==confirm_password:
            
            Custom_User.objects.create_user(
                username=username,
                password=password,
                email=email,
                user_type=user_type,
                )
  
        messages.success(req, "Account created successfully.")
        return redirect ("signinPage")

    return render(req, 'signup.html')


def signinPage(req):

    if req.method == "POST":

        username= req.POST.get('username')
        password= req.POST.get('password')

        user = authenticate(username=username, password=password)

      

        if user:
            login(req,user)
            return redirect("JobFeed")
        else:
            messages.warning(req, "User not found")
            

    return render(req,'login.html')

def logoutPage(req):

    logout(req)

    return redirect('signinPage')

@login_required
def JobFeed(req):
    
    Job=JobModel.objects.filter()
    
    context={
        'Jobs':Job
    }
    
    
    return render(req,"JobFeed.html",context)



def MyProfile(req):


    return render(req,'profile.html')


def appliedjob(req):

    return render(req,'AppliedJob.html')


def CreateJob(req):
    create_data = JobModel.objects.all()
    context={
        'cre_dic':create_data
    }
    
    return render(req,'CreateJob.html',context)

def addjob(req):
    if req.user.user_type == 'recruiter':

        if req.method == 'POST':
            user = req.POST.get('user')
            job_title=req.POST.get('job_title')
            company_name=req.POST.get('company_name')
            location=req.POST.get('location')
            description=req.POST.get('description')
            salary=req.POST.get('salary')
            employment_type=req.POST.get('employment_type')
            application_deadline=req.POST.get('application_deadline')

            JobModel.objects.create(
                user=user,
                job_title=job_title,
                company_name=company_name,
                location=location,
                description=description,
                salary=salary,
                employment_type=employment_type,
                application_deadline=application_deadline
            )
            return redirect('CreateJob')
      
    return render(req,'addJobPage.html')