from django.urls import path
from . import views
urlpatterns = [
    path('',views.all_students,name='students'),
    path('add_students/',views.add_student,name='add_stduents'),
    path('delete_student/<int:id>/',views.delete_student,name='delete_student')
]
