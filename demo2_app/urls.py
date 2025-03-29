

from django.urls import path
from . import views

urlpatterns = [
    path('',views.home,name='home'),
    path('about/',views.about, name='about'),                   # HTML_Form
    path('contact/',views.contact,name='contact'),              # Djano Normal_Form
    path('add_student/',views.add_student,name='add_student'),  # Django Model_Form
    path('show_students/', views.show_students, name='show_students'),
    path('delete_students/<int:id>/', views.delete_students, name='delete_students'),

]
