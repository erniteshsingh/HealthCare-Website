from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login as auth_login
from django.contrib import messages
from .models import Register
from django.contrib.auth.decorators import login_required
from django.contrib.auth import logout
from django.db import IntegrityError
from home.models import (
    Doctors,
    Appointment,
    Contact,
    Login,
    Patient,
)
from django.shortcuts import get_object_or_404, redirect


# views from here
# profile
@login_required
def profile(request):
    appointments = Appointment.objects.filter(email=request.user.email)
    context = {"appointments": appointments}
    return render(request, "profile.html", context)


# Logout
def logout_view(request):
    logout(request)
    return redirect("login")


# Base page
def base(request):
    return render(request, "base.html")


# Home page
def index(request):
    patients = Patient.objects.all()
    doctors = Doctors.objects.all()
    context = {"doctors": doctors, "patients": patients}
    return render(request, "index.html", context)


# Patient Login
def login(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")
        user = authenticate(request, username=username, password=password)
        print(user)
        if user is not None:
            auth_login(request, user)
            return redirect("/")
        else:
            return render(
                request, "login.html", {"error": "Invalid username or password"}
            )
    return render(request, "login.html")


# Patient Register
def register(request):
    if request.method == "POST":
        username = request.POST["username"]
        first_name = request.POST["name"]
        email = request.POST["email"]
        password = request.POST["password"]
        phone = request.POST["phone"]
        #  Save into Login model
        Login.objects.create(username=username, email=email)
        if User.objects.filter(username=username).exists():
            return render(
                request,
                "register.html",
                {"error": "Ye username already exist"},
            )
        try:
            user = User.objects.create_user(
                username=username,
                email=email,
                password=password,
                first_name=first_name,
            )
            user.save()
            ins = Register(
                username=username,
                email=email,
                password=password,
                phone=phone,
                first_name=first_name,
            )
            ins.save()
            return redirect("login")
        except IntegrityError:
            return render(
                request,
                "register.html",
                {
                    "error": "Registration fail ho gaya. Username ya Email duplicate hai."
                },
            )

    return render(request, "register.html")


# Contact
def contact(request):
    if request.method == "POST":
        name = request.POST["name"]
        email = request.POST["email"]
        msg = request.POST["message"]

        Contact.objects.create(name=name, email=email, msg=msg)
        messages.success(
            request, "Thank You, We will connect with you within 30 Minutes"
        )
        return render(request, "contact.html")
    return render(request, "contact.html")


# About
def about(request):
    doctors = Doctors.objects.all()
    context = {"doctors": doctors}
    return render(request, "about.html", context)


# Appointment


def appointment(request):
    # code of doctors page from here!

    lists = [
        "NiteshSingh",
        "PritiJha",
        "KhushiSingh",
        "RandhirRay",
        "MithleshRay",
        "SanjanaPatel",
    ]

    doctors = Doctors.objects.all()
    logins = Login.objects.all()
    if request.method == "POST":
        name = request.POST.get("name")
        email = request.POST.get("email")
        phone = request.POST.get("phone")
        date = request.POST.get("date")
        time = request.POST.get("time")
        message = request.POST.get("message", "")
        doctor_id = request.POST.get("doctor")
        doctorName = Doctors.objects.get(id=doctor_id)
        emails = [login.email for login in logins]

        # Email from login page

        #  Adding patient according to their docotr choice

        # doctor chice pgae end here

        if email in emails:
            Appointment.objects.create(
                name=name,
                email=email,
                phone=phone,
                doctorName=doctorName,
                date=date,
                time=time,
                message=message,
            )
            messages.success(request, "Your appointment has been booked successfully!")

        else:
            messages.success(request, "Sorry  email! does not exist!!")
    context = {"doctors": doctors}
    return render(request, "appointment.html", context)


# delete Appointment
def delete_appointment(request, id):
    appointment = get_object_or_404(Appointment, id=id)
    appointment.delete()
    return redirect("profile")


from django.shortcuts import render, get_object_or_404, redirect
from .models import Appointment


def update_appointment(request, id):
    appointment = get_object_or_404(Appointment, id=id)
    doctors = Doctors.objects.all()
    context = {"appointment": appointment, "doctors": doctors}
    if request.method == "POST":
        appointment.name = request.POST.get("name")
        appointment.phone = request.POST.get("phone")
        appointment.date = request.POST.get("date")
        appointment.time = request.POST.get("time")
        appointment.doctorName = request.POST.get("doctor")
        appointment.save()
        return redirect("profile")
    return render(request, "update_appointment.html", context)
