from django import forms
from django.contrib.auth.models import User

class Register_form(forms.ModelForm):
    confirm_password=forms.CharField(widget=forms.PasswordInput(attrs={
        'placeholder':'enter your password'
       })
    )
    class Meta:
        model=User
        fields=['first_name','last_name','email','username','password']
        widgets={
            'password':forms.PasswordInput(attrs={
                'placeholder':'enter your password',
                'class':'password'
           })
        }
    def clean_username(self):#field-level validation
        a=self.cleaned_data['username']
        if len(a)<4:
            raise forms.ValidationError('length should be more than 4, and atleast one digit should be there')
        return a
    
    def clean(self):#form-level validation
        a=super().clean()#method chaining
        pw=a.get('password')
        cp=a.get('confirm_password')
        if pw!=cp:
            raise forms.ValidationError('Password and Confirm password is not matching')

class Login_form(forms.Form):
    username=forms.CharField(widget=forms.PasswordInput(attrs={
        'placeholder':'enter the username'
    }))
    password=forms.CharField(widget=forms.PasswordInput(attrs={
        'placeholder':'enter the password'
    }))

#field level validation-->one single field---clean_fieldname
#form level validation-->more than 1 field