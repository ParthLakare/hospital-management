from django import forms
from .models import DoctorModel, PatientModel, AppointmentModel

class DoctorsModelForm(forms.ModelForm):
    class Meta:
        model = DoctorModel
        fields = ['name', 'contact', 'email', 'spec', 'is_available']


class PatientsModelForm(forms.ModelForm):
    class Meta:
        model = PatientModel
        fields = ['name', 'contact', 'email', 'address', 'cause']
        

class AppointmentsModelForm(forms.ModelForm):
    class Meta:
        model = AppointmentModel
        fields = ['doctor', 'patient', 'app_date', 'app_time', 'status']                
        widgets = {
            'app_date': forms.DateInput(attrs={'type': 'date'}),
            'app_time': forms.TimeInput(attrs={'type': 'time'}),
        }
