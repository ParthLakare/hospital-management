from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect, get_object_or_404
from .models import DoctorModel, PatientModel, AppointmentModel
from .forms import DoctorsModelForm, PatientsModelForm, AppointmentsModelForm

# Create your views here.

#Doctor's CRUD Operation

@login_required(login_url='signin')
def create_doc(request):
    form=DoctorsModelForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect('read_doc')
    return render(request, 'create_doc.html',{'form':form})

@login_required(login_url='signin')
def read_doc(request):
    data = DoctorModel.objects.all()
    return render(request, 'read_doc.html', {'doctors': data})

@login_required(login_url='signin')
def update_doc(request, did):
    record = get_object_or_404(DoctorModel, id=did)
    form = DoctorsModelForm(request.POST or None, instance=record)
    if form.is_valid():
        form.save()
        return redirect('read_doc')
    return render(request, 'update_doc.html', {'form': form})

@login_required(login_url='signin')
def delete_doc(request, did):
    doctor = get_object_or_404(DoctorModel, id=did)
    if request.method == 'POST':
        doctor.delete()
        return redirect('read_doc')
    return render(request, 'delete_doc.html')


#Patient's CRUD Operation

@login_required(login_url='signin')
def create_pat(request):
    form=PatientsModelForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect('read_pat')
    return render(request, 'create_pat.html',{'form':form})

@login_required(login_url='signin')
def read_pat(request):
    data = PatientModel.objects.all()
    return render(request, 'read_pat.html', {'patients': data})

@login_required(login_url='signin')
def update_pat(request, did):
    record = get_object_or_404(PatientModel, id=did)
    form = PatientsModelForm(request.POST or None, instance=record)
    if form.is_valid():
        form.save()
        return redirect('read_pat')
    return render(request, 'update_pat.html', {'form': form})

@login_required(login_url='signin')
def delete_pat(request, did):
    patient = get_object_or_404(PatientModel, id=did)
    if request.method == 'POST':
        patient.delete()
        return redirect('read_pat')
    return render(request, 'delete_pat.html')



#Appointment's CRUD Operation

@login_required(login_url='signin')
def create_app(request):
    form=AppointmentsModelForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect('read_app')
    return render(request, 'create_app.html',{'form':form})


@login_required(login_url='signin')
def read_app(request):
    data = AppointmentModel.objects.all()
    return render(request, 'read_app.html', {'appointments': data})


@login_required(login_url='signin')
def update_app(request, did):
    record = get_object_or_404(AppointmentModel, id=did)
    form = AppointmentsModelForm(request.POST or None, instance=record)
    if form.is_valid():
        form.save()
        return redirect('read_app')
    return render(request, 'update_app.html', {'form': form})


@login_required(login_url='signin')
def delete_app(request, did):
    appointment = get_object_or_404(AppointmentModel, id=did)
    if request.method == 'POST':
        appointment.delete()
        return redirect('read_app')
    return render(request, 'delete_app.html')
