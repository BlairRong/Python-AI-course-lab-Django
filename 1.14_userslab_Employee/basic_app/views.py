from django.shortcuts import render
from basic_app.forms import UserForm, UserProfileInfo, UserProfileInfoForm #1.14 new add
from django.urls import reverse #1.15
from django.contrib.auth.decorators import login_required #1.15
from django.http import HttpResponseRedirect,HttpResponse #1.15
from django.contrib.auth import authenticate,login,logout #1.15

#from django.contrib.auth.decorators import login_required #lab deepseek
# Create your views here.


def index(request):
    return render(request, 'basic_app/index.html') #this is the home page


def register(request):
    
    registered = False

    if request.method == 'POST':  #we want to get both forms information
        user_form = UserForm(data=request.POST)
        profile_form = UserProfileInfoForm(data=request.POST)

        if user_form.is_valid() and profile_form.is_valid():

            user = user_form.save()
            user.set_password(user.password)
            user.save()

            profile = profile_form.save(commit=False) #check there is a picture before the user save
            profile.user = user

            if 'profile_pic' in request.FILES:
                profile.profile_pic = request.FILES['profile_pic'] #csd pdf file
            
            profile.save()

            registered = True
        else:
            print(user_form.errors, profile_form.errors)
    
    else:
        user_form = UserForm()
        profile_form = UserProfileInfoForm()
    
    return render(request, 'basic_app/registration.html',
                  {'user_form':user_form,
                   'profile_form':profile_form,
                   'registered':registered})


def user_login(request): #1.15
    if request.method == "POST":
        username = request.POST.get('username')
        password = request.POST.get('password')
        #djagon builtin method 
        user = authenticate(username=username, password=password)

        if user: #if we have user
            if user.is_active:
                login(request,user)
                return HttpResponseRedirect(reverse('index'))
            else:
                return HttpResponse("ACCOUNT NOT ACTIVE")
        else:
            print('Someone tried to login and failed')
            print("Username:{} and password{}".format(username,password))
            return HttpResponse("Invalid login details supplied!")
    else:
        return render(request, 'basic_app/login.html')
 
        
@login_required #1.15
def user_logout(request): #1.15 if user log out go back to index/home page
    logout(request)
    return HttpResponseRedirect(reverse('index'))


@login_required  # 1.14 ds labs make sure only login user can access to my profile page
def profile_preview(request): #获取当前用户 #special page
    user = request.user

    try: #获取用户的扩展信息
        user_profile = UserProfileInfo.objects.get(user=user) 
    except UserProfileInfo.DoesNotExist:
        user_profile = None  #如果用户还没有扩展信息 创建一个空的
    
    context = {
        'user': user,
        'user_profile':user_profile,
    }
    return render(request, 'basic_app/profile_preview.html', context)  #this is the profilepreview page