from django.urls import path
from . import views


urlpatterns = [
    path('', views.store_home, name='store_home'),
    path('index/', views.index, name='index'),
    path('about_us/', views.about_us, name='about_us'),
    path('student_form/', views.student_form_view, name='student_form'),
    path('student_model_form/', views.student_model_form_view, name='student_model_form'),
    path('add_employee/', views.add_employee, name='add_employee'),
]