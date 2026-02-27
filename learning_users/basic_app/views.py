from django.shortcuts import render
from basic_app.forms import UserForm, UserProfileInfoForm #1.14
from django.urls import reverse #1.15 different with teacher  #urls #core.urlresolvers
from django.contrib.auth.decorators import login_required #1.15
from django.http import HttpResponseRedirect, HttpResponse #1.15
from django.contrib.auth import authenticate, login, logout #1.15





def index(request):
    return render(request, 'basic_app/index.html') #this will be the home page 

@login_required #1.15
def user_logout(request): #1.15
    logout(request)
    return HttpResponseRedirect(reverse('index'))

@login_required #1.15 special page require a login
def special(request):
    return HttpResponse("You are logged in, Nice!")

def register(request): #register page
    
    registered = False  #in the registration.html have if registered is true

    if request.method == 'POST': #create a variable call it user_form
        user_form = UserForm(data=request.POST)
        profile_form = UserProfileInfoForm(data=request.POST)

        if user_form.is_valid() and profile_form.is_valid():
            user = user_form.save() #save the user_form to the database 
            user.set_password(user.password) #set password function
            user.save() #save again


            profile = profile_form.save(commit=False)
            profile.user = user

            if 'profile_pic' in request.FILES:
                profile.profile_pic = request.FILES['profile_pic']
                
            profile.save() #we need to save it

            registered = True
        else:
            print(user_form.errors,profile_form.errors)
    else:
        user_form = UserForm()
        profile_form = UserProfileInfoForm()

    return render(request, 'basic_app/registration.html',
                  {'user_form':user_form,
                   'profile_form':profile_form,
                   'registered': registered})

def user_login(request):
    if request.method=='POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(username=username, password=password)
        if user: #if we have a user
            if user.is_active:
                login(request,user) #if user is active log in the user go to the index page or home page 
                return HttpResponseRedirect(reverse('index'))
            else:
                return HttpResponse('ACCOUNT NOT ACTIVE')
        else:
            print('Someone tried to login and failed')
            print('Username:{}and password {}'.format(username,password))
            return HttpResponse('Invalid login details supplied!')
    else: 
        return render(request, 'basic_app/login.html')

            
        