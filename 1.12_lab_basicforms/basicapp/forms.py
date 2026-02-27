from django import forms

class SupportTicketForm(forms.Form):    #should be FormName
    full_name = forms.CharField(
        max_length=100,
        label='Full Name',
        widget=forms.TextInput(attrs={
            'class':'form-control',
            'placeholder': 'Enter your first and last name'  #Full name must contain at least 2 words (first + last name).
        })
    )

    email = forms.EmailField(
        label= 'Email Address',
        widget=forms.EmailInput(attrs={
            'class':'form-control',
            'placeholder': 'Enter your email'
        })
    )

    message = forms.CharField(
        label='Message',
        widget=forms.Textarea(attrs={
            'class':'form-control',
            'rows':5,
            'placeholder':'Describe your issue (minimum 20 characters)' #Message must be at least 20 characters.
        })
    )
    
    CATEGORY_CHOICES = [
        ('', 'Select a category'), #empty choice
        ('login', 'Login problem'),
        ('payment', 'Payment'),
        ('bug', 'Bug report'),
        ('other', 'Other')
    ]

    category = forms.ChoiceField(
        choices=CATEGORY_CHOICES,
        required=False, #可选字段
        widget=forms.Select(attrs={
            'class':'form-control'
        })
    )

    
    def clean_full_name(self):
        full_name = self.cleaned_data.get('full_name')
        if full_name:                      #3. check if the name is contains two words
            words = full_name.split()
            if len(words)<2:
                raise forms.ValidationError("Please enter both first and last name.") #Full name with only one word → should show errors
        return full_name


    def clean_message(self):
        message = self.cleaned_data.get('message')
        if message and len(message.strip())<20:
            raise forms.ValidationError("Message must be at least 20 characters long.") #Message shorter than 20 chars → should show errors
        return message






"""
Create a form class called SupportTicketForm with these fields:
Full name
Email
Textarea
Optional: Category(dropdown menu)
     "Login problem"
      "Payment"
      "Bug report"
       "Other"

Validation requirments:
Message must be at least 20 characters.
Full name must contain at least 2 words (first + last name).


Testing checklist:
Submit an empty form → should show errors
Submit an invalid email → should show errors
Message shorter than 20 chars → should show errors
Full name with only one word → should show errors
"""