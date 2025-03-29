from django.shortcuts import render ,redirect
from .forms import studentForm, PasswordValidations , add_student_Form
from .models import Student_Table


# Create your views here.

def home(request):
     data=[
          {'name':'Almas' , 'age':25 , 'nationality':'Bangladeshi' , 'profession':'Engineer'},
          {'name':'AFsan' , 'age':15 , 'nationality':'American' , 'profession':'Developer'},
          {'name':'Marium' , 'age':5 , 'nationality':'France' , 'profession':'Tourist'},
          {'name':'Mim' , 'age':21 , 'nationality':'Saudi-Arab' , 'profession':'Student'},
          {'name':'Akash' , 'age':27 , 'nationality':'Russia' , 'profession':'Vlogger'},
     ]
     return render(request,'home.html',{'data':data})



def about(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        password = request.POST.get('password')
        print(name)
        print(password)
    else:
        name = ''      # Default value for GET request
        password = ''  # Default value for GET request
    return render(request, 'about.html',{'name':name, 'pass':password})


def contact(request):
     if request.method=='POST':
          form = studentForm(request.POST)
          #form =  PasswordValidations(request.POST)
         
          if form.is_valid():
               print(form.cleaned_data)
     else:
          form = studentForm()
          #form =  PasswordValidations()
     return render(request,'contact.html',{'form':form})


def add_student(request):
     if request.method=='POST':
          model_form = add_student_Form(request.POST)
          if model_form.is_valid():
               model_form.save()
               print(model_form.cleaned_data)
               #return redirect('show_students')  # ডাটা সেভ হলে লিস্ট পেজে যাবে
     else:
          model_form = add_student_Form()
     return render(request,'add_student.html',{'form':model_form})


def show_students(request):
     students = Student_Table.objects.all()  # Database থেকে সব ডাটা আনা
     return render(request,'show_students.html',{'students': students})

def delete_students(request,id):
     item = Student_Table.objects.get(pk=id)
     item.delete()
     return redirect('show_students')  # ডিলিট করার পর লিস্টে ফেরত যাবে