from django.contrib import admin
from .models import Doctor, Patient, Appointment, TimeSlot, Specialization


@admin.register(Specialization)
class SpecializationAdmin(admin.ModelAdmin):
    list_display = ['name']


@admin.register(Doctor)
class DoctorAdmin(admin.ModelAdmin):
    list_display = ['__str__', 'specialization', 'experience_years', 'consultation_fee', 'is_available']
    list_filter = ['specialization', 'is_available']
    search_fields = ['user__first_name', 'user__last_name']


@admin.register(Patient)
class PatientAdmin(admin.ModelAdmin):
    list_display = ['__str__', 'phone', 'blood_group']
    search_fields = ['user__first_name', 'user__last_name']


@admin.register(TimeSlot)
class TimeSlotAdmin(admin.ModelAdmin):
    list_display = ['doctor', 'day_of_week', 'start_time', 'end_time', 'is_active']
    list_filter = ['doctor', 'day_of_week', 'is_active']


@admin.register(Appointment)
class AppointmentAdmin(admin.ModelAdmin):
    list_display = ['patient', 'doctor', 'date', 'time_slot', 'status', 'created_at']
    list_filter = ['status', 'date', 'doctor']
    search_fields = ['patient__user__first_name', 'doctor__user__first_name']
    list_editable = ['status']
    date_hierarchy = 'date'
