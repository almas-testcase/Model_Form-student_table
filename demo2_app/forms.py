from django import forms
from django.core import validators
from .models import Student_Table

class studentForm(forms.Form):
    #   name=forms.CharField()
    #   email=forms.EmailField()
    #   id=forms.NumberInput()
    #   age=forms.IntegerField()
    #   date=forms.DateField()
    #   appoinment=forms.DurationField()
    #   SIZE=[('S','small'),('M','Medium'),('L','Large')]
    #   choice=forms.ChoiceField(choices=SIZE)
    #   MULTI=[('B','Beef'),('M','Mutton'),('C','Chicken-chap'),('S','Thai-soup'),('P','Pina-colada')]
    #   multi_choice=forms.MultipleChoiceField(choices=MULTI)
    #   price=forms.FloatField()
    #   agree=forms.BooleanField()
    
    # validators
      name=forms.CharField(widget=forms.TextInput(attrs={type:''}),help_text='Enter your name',label='Username',validators=[validators.MaxLengthValidator(10,message='Name must be within 10 characters.'),validators.MinLengthValidator(5,message='Name must be at least 5 characters.')])
      email=forms.EmailField(label='Useremail')
      id=forms.IntegerField()
      age=forms.IntegerField(validators=[validators.MaxValueValidator(30,message='Youth under the age of 30 years.'),validators.MinValueValidator(20,message='Age start with 20 years')])
      date=forms.DateField(widget=forms.DateInput(attrs={'type':'date'}))
      appoinment=forms.DateTimeField(widget=forms.DateTimeInput(attrs={'type':'datetime-local'}))
      SIZE=[('S','small'),('M','Medium'),('L','Large')]
      choice=forms.ChoiceField(choices=SIZE,widget=forms.RadioSelect())
      MULTI=[('B','Beef'),('M','Mutton'),('C','Chicken-chap'),('S','Thai-soup'),('P','Pina-colada')]
      multi_choice=forms.MultipleChoiceField(choices=MULTI,widget=forms.CheckboxSelectMultiple())
      price=forms.FloatField(label='product_price')
      comment=forms.CharField(widget=forms.Textarea(),help_text='Give your honest feedback')
      agree=forms.BooleanField()
      #file=forms.FileField(widget=forms.FileInput())



 # hand-in validations
class PasswordValidations(forms.Form):
    email = forms.EmailField()
    password = forms.CharField(widget=forms.PasswordInput())

    def clean(self):
        cleaned_data = super().clean()
        val_email = cleaned_data.get('email')
        val_pass = cleaned_data.get('password')

        # print(val_email)
        # print(val_pass)

        if val_email and '.com' not in val_email:
            raise forms.ValidationError('Enter a valid email')

        if val_pass and len(val_pass) < 5:  # এখানে ইনডেন্ট ঠিক করা হয়েছে
            raise forms.ValidationError('Enter at least 5 chars.')


class add_student_Form(forms.ModelForm):
      class Meta:
           model=Student_Table
           fields = ['name','email','id']
           labels = {
               'name':'username',
               'id'  :'userID',
               'email':'useremail',
           }
           help_texts= {
                'name':'write your name here',
                'email':'Enter a valid email',
                'id':'Enter your ID',
           }
           widgets={
                'name':forms.TextInput(),
                'email':forms.EmailInput()
           }
           
           
           