from django.shortcuts import render
from basic_app.forms import UserForm, UserProfileInfo, UserProfileInfoForm #1.15
from django.urls import reverse #1.15
from django.contrib.auth.decorators import login_required #1.15
from django.http import HttpResponseRedirect,HttpResponse #1.15
from django.contrib.auth import authenticate,login,logout #1.15
#1.15
# Create your views here.


def index(request):
    return render(request, 'basic_app/index.html') #home page


def register(request):

    registered = False

    if request.method =='POST':
        user_form = UserForm(data=request.POST)
        profile_form = UserProfileInfoForm(data=request.POST)

        if user_form.is_valid() and profile_form.is_valid():

            user = user_form.save()
            user.set_password(user.password)
            user.save()

            profile = profile_form.save(commit=False)
            profile.user = user

            if 'profile_pic' in request.FILES:
                profile.profile_pic = request.FILES['profile_pic']
                
            profile.save()

            registered = True
        else:
            print(user_form.errors, profile_form.errors)
    
    else:
        user_form = UserForm()
        profile_form = UserProfileInfoForm()
    
    return render(request,'basic_app/registration.html',
                  {'user_form':user_form,
                   'profile_form':profile_form,
                   'registered':registered})


def user_login(request):
    if request.method == "POST":
        username = request.POST.get('username') #username is from login.html-name
        password = request.POST.get('password')

        user = authenticate(username=username,password=password)
        if user:
            if user.is_active:
                login(request,user)
                return HttpResponseRedirect(reverse('index')) #login go to homepage
            else:
                return HttpResponse("ACCOUNT NOT ACTIVE")
        else:
            print('Someone tried to login and failed')
            print('Username:{} and password{}'.format(username,password))
            return HttpResponse('Invalid login details supplied!')
    else: 
        return render(request, 'basic_app/login.html')


@login_required
def user_logout(request):
    return HttpResponseRedirect(reverse('index'))


@login_required  # 1.15 ds labs make sure only login user can access to my profile page
def my_profile(request): #获取当前用户 #special page
    user = request.user

    try: #获取用户的扩展信息
        user_profile = UserProfileInfo.objects.get(user=user) 
    except UserProfileInfo.DoesNotExist:
        user_profile = None  #如果用户还没有扩展信息 创建一个空的
    
    context = {
        'user': user,
        'user_profile':user_profile,
    }
    return render(request, 'basic_app/profile.html', context)  #this is the profilepreview page

