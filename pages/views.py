from django.shortcuts import render, redirect
from .utils import create_dashboard
from .models import DataFile
from .forms import DataFileForm

def dashboard(request):
    latest_file = DataFile.objects.last()
    
    if latest_file:
        file_path = latest_file.file.path

        # Pass the correct path to the utility function
        context = create_dashboard('BMW sales data.csv')
        
        # Note: Check if your dashboard template is in templates/dashboard.html or templates/pages/dashboard.html
        return render(request, 'dashboard.html', context)
    else:
        return redirect('upload_file')

def upload_file(request):
    if request.method == 'POST':
        # render(request, 'upload_file.html', {'form': form})
        form = DataFileForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('dashboard')
    else:
        form = DataFileForm()
    return render(request, 'upload_file.html', {'form': form})


# Create your views here.
