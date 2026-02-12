from django import forms

from crud_app.models import student


class addStudentForm(forms.ModelForm):
    class Meta:
        model = student
        fields = ['name', 'father_name', 'roll','department','city']
        widgets = {
            'name': forms.TextInput(attrs={'class':'form-control'}),
            'father_name': forms.TextInput(attrs={'class':'form-control'}),
            'roll': forms.TextInput(attrs={'class':'form-control'}),
            'department': forms.TextInput(attrs={'class':'form-control'}),
            'city': forms.TextInput(attrs={'class':'form-control'}),
        }