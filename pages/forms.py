from django import forms
from .models import DataFile

class DataFileForm(forms.ModelForm):
    class Meta:
        model = DataFile
        fields = ['title', 'file']
        
        # This dictionary links specific CSS classes to the HTML inputs
        widgets = {
            'title': forms.TextInput(attrs={
                'class': 'form-control', 
                'placeholder': 'e.g., Q1 Sales Data'
            }),
            'file': forms.FileInput(attrs={
                'class': 'form-control',
                'accept': '.csv'  # specific attribute to limit selection to CSVs
            }),
        }