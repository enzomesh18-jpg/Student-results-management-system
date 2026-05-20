from django import forms
from .models import Student, StudentUnitResult

class StudentForm(forms.ModelForm):
    class Meta:
        model = Student
        fields = '__all__'


class ResultForm(forms.ModelForm):
    class Meta:
        model = StudentUnitResult
        fields = '__all__'
