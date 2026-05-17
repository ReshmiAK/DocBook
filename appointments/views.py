from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import AuthenticationForm
from django.contrib import messages
from django.utils import timezone
from .models import Doctor, Patient, Appointment, Specialization
from .forms import PatientRegisterForm, AppointmentBookForm


def home(request):
    doctors = Doctor.objects.filter(is_available=True).select_related('user', 'specialization')[:6]
    specializations = Specialization.objects.all()
    return render(request, 'appointments/home.html', {
        'doctors': doctors,
        'specializations': specializations,
    })


def register(request):
    if request.user.is_authenticated:
        return redirect('dashboard')
    if request.method == 'POST':
        form = PatientRegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, 'Account created! Welcome to DocBook.')
            return redirect('dashboard')
    else:
        form = PatientRegisterForm()
    return render(request, 'appointments/register.html', {'form': form})


def login_view(request):
    if request.user.is_authenticated:
        return redirect('dashboard')
    if request.method == 'POST':
        form = AuthenticationForm(data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect('dashboard')
        else:
            messages.error(request, 'Invalid username or password.')
    else:
        form = AuthenticationForm()
    return render(request, 'appointments/login.html', {'form': form})


def logout_view(request):
    logout(request)
    return redirect('login')


@login_required
def dashboard(request):
    try:
        patient = request.user.patient_profile
        appointments = patient.appointments.select_related('doctor__user', 'time_slot').order_by('-date')
        return render(request, 'appointments/dashboard.html', {
            'appointments': appointments,
            'patient': patient,
        })
    except Patient.DoesNotExist:
        # Staff/admin users
        return redirect('/admin/')


def doctor_list(request):
    spec_id = request.GET.get('spec')
    doctors = Doctor.objects.filter(is_available=True).select_related('user', 'specialization')
    if spec_id:
        doctors = doctors.filter(specialization_id=spec_id)
    specializations = Specialization.objects.all()
    return render(request, 'appointments/doctor_list.html', {
        'doctors': doctors,
        'specializations': specializations,
        'selected_spec': int(spec_id) if spec_id else None,
    })


def doctor_detail(request, pk):
    doctor = get_object_or_404(Doctor, pk=pk)
    slots = doctor.time_slots.filter(is_active=True)
    return render(request, 'appointments/doctor_detail.html', {
        'doctor': doctor,
        'slots': slots,
    })


@login_required
def book_appointment(request, pk):
    doctor = get_object_or_404(Doctor, pk=pk)
    patient = get_object_or_404(Patient, user=request.user)

    if request.method == 'POST':
        form = AppointmentBookForm(doctor=doctor, data=request.POST)
        if form.is_valid():
            appt = form.save(commit=False)
            appt.patient = patient
            appt.doctor = doctor
            # Check for duplicate slot
            if Appointment.objects.filter(
                doctor=doctor,
                date=appt.date,
                time_slot=appt.time_slot
            ).exists():
                messages.error(request, 'This slot is already booked. Please choose another.')
            else:
                appt.save()
                messages.success(request, 'Appointment booked successfully!')
                return redirect('dashboard')
    else:
        form = AppointmentBookForm(doctor=doctor)

    return render(request, 'appointments/book_appointment.html', {
        'doctor': doctor,
        'form': form,
    })


@login_required
def cancel_appointment(request, pk):
    appt = get_object_or_404(Appointment, pk=pk, patient__user=request.user)
    if appt.status in ('pending', 'confirmed'):
        appt.status = 'cancelled'
        appt.save()
        messages.success(request, 'Appointment cancelled.')
    return redirect('dashboard')
