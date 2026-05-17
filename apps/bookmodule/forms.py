from django import forms
from .models import Book
from .models import Student , Student2, Address2 , Flower
class BookForm(forms.ModelForm):
    class Meta:
        model = Book
        fields = ['title', 'price', 'quantity', 'pubdate', 'rating', 'publisher', 'authors']

        widgets = {
            'pubdate': forms.DateTimeInput(attrs={'type': 'datetime-local'}),
            'authors': forms.CheckboxSelectMultiple(),
        }



class StudentForm(forms.ModelForm):
    class Meta:
        model = Student
        fields = ['name', 'age', 'address']

class Student2Form(forms.ModelForm):
    class Meta:
        model = Student2
        fields = ['name', 'age', 'addresses']

        widgets = {
            'addresses': forms.CheckboxSelectMultiple(),
        }
class FlowerForm(forms.ModelForm):
    class Meta:
        model = Flower
        fields = ['name', 'color', 'price', 'image']