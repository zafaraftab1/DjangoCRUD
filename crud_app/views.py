from django.shortcuts import render,redirect
from crud_app.models import *
from django.shortcuts import HttpResponse
from django.views import View
from .models import student
from .forms import addStudentForm
from django.views.decorators.csrf import csrf_exempt

# Create your views here.
#def home(request):
    #return render(request,'test/base.html')

class home(View):
    def get(self,request):
        student_data = student.objects.all()
        return render(request,'test/home.html',{'student_data':student_data})

class Add_students(View):
    def get(self,request):
        fm = addStudentForm()
        return render(request,"test/add_data.html",{'form':fm})

    def post(self, request):
        fm = addStudentForm(request.POST)
        if fm.is_valid():
            fm.save()
            return redirect('/')
        return render(request, "test/add_data.html", {'form': fm})


class update_student(View):
    def get(self,request,id):
        student_data = student.objects.get(id=id)
        form = addStudentForm(instance=student_data)
        return render(request, "test/update_student.html",{'form':form,'student_data':student_data})

    def post(self, request,id):
        student_data = student.objects.get(id=id)
        form = addStudentForm(request.POST, instance=student_data)
        if form.is_valid():
            form.save()
            return redirect('/')
        return render(request, "test/update_student.html", {'form': form,'student_data':student_data})



class delete_student(View):
    def get(self,request):
        student_data = student.objects.all()
        return render(request, "test/delete_student.html",{'student_data':student_data})

    def post(self,request):
        selected_students = request.POST.getlist('selected_students')
        student.objects.filter(id__in=selected_students).delete()
        return redirect('/')


class signup(View):
    def get(self,request):
        return render(request,'test/signin_signup.html')
class contact(View):
    def get(self,request):
        return render(request,"test/contact.html")


from django.shortcuts import redirect


def bulk_delete_student(request):
    if request.method == 'POST':
        student_ids = request.POST.getlist('student_ids')
        student_data.objects.filter(id__in=student_ids).delete()
    return redirect('home')
