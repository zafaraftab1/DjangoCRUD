import delete

from . import views
from django.urls import path
from .views import home, Add_students, update_student, delete_student,signup,contact

urlpatterns = [
    path('', views.home.as_view(), name='home'),
    path('add-student/', Add_students.as_view(), name='add-student'),
    path('update-student/<int:id>/', update_student.as_view(), name='update-student'),

    path('delete-student/<int:id>/', delete_student.as_view(), name='delete-student'),

    path('bulk-delete-student/', views.bulk_delete_student, name='bulk-delete-student'),

    path('signup/', signup.as_view(), name='signup'),
    path('contact/', views.contact.as_view(), name='contact'),


]