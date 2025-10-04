from django.db import models


# Create your models here.
# Register Model
class Register(models.Model):
    username = models.CharField(max_length=50)
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=10)
    password = models.CharField(max_length=40)
    first_name = models.CharField(max_length=50, default="Unknown")
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.username


# Login Model
class Login(models.Model):
    username = models.CharField(max_length=50)
    email = models.EmailField(unique=True)


# Doctor Model
class Doctors(models.Model):
    id = models.AutoField(primary_key=True)
    doctorName = models.CharField(max_length=50)
    qualification = models.CharField(max_length=50)
    designation = models.CharField(max_length=50)
    image = models.ImageField(upload_to="doctors/")

    def __str__(self):
        return self.doctorName


# Patient Model
class Patient(models.Model):
    name = models.CharField(max_length=100)
    desc = models.CharField(max_length=300)
    longdesc = models.CharField(max_length=400)

    def __str__(self):
        return self.name


# Appointment Model
class Appointment(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    phone = models.CharField(max_length=15)
    doctorName = models.CharField(max_length=50)
    date = models.DateField()
    time = models.TimeField()
    message = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} ({self.date})"


# contact Model
class Contact(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    msg = models.TextField(blank=True)

    def __str__(self):
        return f"{self.name}"


# Doctors
