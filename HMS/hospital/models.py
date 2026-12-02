from django.db import models

# Create your models here.
class DoctorModel(models.Model):
    name = models.CharField(max_length=100)
    contact = models.CharField(max_length=20)
    email = models.EmailField(unique=True)
    spec = models.CharField(max_length=30)
    is_available = models.BooleanField(default=True)

    def __str__(self):
        return self.name


class PatientModel(models.Model):
    name = models.CharField(max_length=100)
    contact = models.CharField(max_length=20)
    email = models.EmailField(unique=True)
    address = models.TextField()
    cause = models.CharField(max_length=100)
    

    def __str__(self):
        return self.name     


class AppointmentModel(models.Model):
    class Status(models.TextChoices):
        PENDING = 'Pending', 'Pending'
        COMPLETED = 'Completed', 'Completed'
        CANCELLED = 'Cancelled', 'Cancelled'

    doctor = models.ForeignKey(DoctorModel, on_delete=models.CASCADE)
    patient = models.ForeignKey(PatientModel, on_delete=models.CASCADE)
    app_date = models.DateField()
    app_time = models.TimeField()
    status = models.CharField(max_length=20, choices=Status.choices, default=Status.PENDING)

    def __str__(self):
        return f'{self.patient} with {self.doctor} on {self.app_date}'


    
