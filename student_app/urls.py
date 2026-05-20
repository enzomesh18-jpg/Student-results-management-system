from django.urls import path
from . import views

urlpatterns = [

    # DASHBOARD
    path('', views.dashboard, name='dashboard'),

    # STUDENTS
    path('students/', views.student_list, name='student_list'),
    path('students/add/', views.add_student, name='add_student'),
    path('students/edit/<int:student_id>/', views.edit_student, name='edit_student'),
    path('students/delete/<int:student_id>/', views.delete_student, name='delete_student'),
    # COURSES
    path('courses/', views.course_list, name='course_list'),
    path('courses/add/', views.add_course, name='add_course'),
    path('courses/edit/<int:course_id>/', views.edit_course, name='edit_course'),
    path('courses/delete/<int:course_id>/', views.delete_course, name='delete_course'),
    # UNITS
    path('units/<int:course_id>/', views.unit_list, name='unit_list'),
    path('units/add/<int:course_id>/', views.add_unit, name='add_unit'),
    path('units/edit/<int:unit_id>/', views.edit_unit, name='edit_unit'),
    path('units/delete/<int:unit_id>/', views.delete_unit, name='delete_unit'),
 # RESULTS
path('results/', views.result_list, name='result_list'),
path('results/add/', views.add_result, name='add_result'),
path('results/edit/<int:result_id>/', views.edit_result, name='edit_result'),
path('results/delete/<int:result_id>/', views.delete_result, name='delete_result'),

path('students/<int:student_id>/results/', views.student_results, name='student_results'),
]