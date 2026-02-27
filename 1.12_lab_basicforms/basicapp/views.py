from django.shortcuts import render
from basicapp import forms        #can be from . import forms,  '.' means 'basicapp'

# Create your views here.


def home_view(request):
    return render(request, 'basicapp/index.html')

def ticket_view(request):                     #is a form_name_view
    if request.method == 'POST':
        form = forms.SupportTicketForm(request.POST)
        if form.is_valid():                    #处理有效表单数据
            full_name = form.cleaned_data['full_name']
            email = form.cleaned_data['email']
            message = form.cleaned_data['message']
            category = form.cleaned_data.get('category','Not specified')

            #这里可以保存到数据库 或发送电子邮件
            print(f"New ticket from: {full_name} ({email})")
            print(f"Message: {message}")
            print(f"Category:{category}")
            
            #显示成功消息
            return render(request, 'basicapp/success.html',{
                'full_name': full_name
            })
    else:
        form = forms.SupportTicketForm()
    return render(request, 'basicapp/form_page.html', {'form':form})


            



""" #老师写的
            print("VALIDATION SUCCESS!")
            print("NAME:" +form.cleaned_data['name'])
            print("EMAIL:" +form.cleaned_data['email'])
            print("TEXT:" +form.cleaned_data['text'])
"""
            