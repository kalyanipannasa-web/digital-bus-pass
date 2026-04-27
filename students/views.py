# students/views.py

from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from datetime import date, timedelta
import random

from .forms import (
    StudentProfileForm,
    GovernmentEmployeeForm,
    NonGovernmentEmployeeForm,
    CitizenForm,
    PWDForm
)

from .models import BusPass, StudentProfile


@login_required(login_url='login')
def apply_bus_pass(request):
    existing_student = StudentProfile.objects.filter(
        user=request.user
    ).first()

    if request.method == 'POST':
        form = StudentProfileForm(
            request.POST,
            request.FILES,
            instance=existing_student
        )

        if form.is_valid():
            student = form.save(commit=False)
            student.user = request.user
            student.save()

            existing_bus_pass = BusPass.objects.filter(
                student=student
            ).first()

            if not existing_bus_pass:
                pass_number = "BP" + str(
                    random.randint(10000, 99999)
                )

                BusPass.objects.create(
                    student=student,
                    pass_number=pass_number,
                    start_date=date.today(),
                    end_date=date.today() + timedelta(days=30),
                    amount=500,
                    status='pending'
                )

            return redirect('student_dashboard')

    else:
        form = StudentProfileForm(
            instance=existing_student
        )

    return render(
        request,
        'students/apply_pass.html',
        {'form': form}
    )


@login_required(login_url='login')
def check_status(request):
    bus_pass = BusPass.objects.filter(
        student__user=request.user
    ).first()

    return render(
        request,
        'students/status.html',
        {'bus_pass': bus_pass}
    )


@login_required(login_url='login')
def request_renewal(request):
    bus_pass = get_object_or_404(
        BusPass,
        student__user=request.user
    )
    bus_pass.renewal_requested = True  # ✅ use boolean field
    bus_pass.save()
    return redirect('check_status')


@login_required(login_url='login')
def select_pass_type(request):
    return render(
        request,
        'students/select_pass_type.html'
    )


@login_required(login_url='login')
def government_employee_apply(request):
    if request.method == 'POST':
        form = GovernmentEmployeeForm(
            request.POST,
            request.FILES
        )

        if form.is_valid():
            employee = form.save(commit=False)
            employee.user = request.user
            employee.save()

            return redirect('student_dashboard')

    else:
        form = GovernmentEmployeeForm()

    return render(
        request,
        'students/government_employee.html',
        {'form': form}
    )


@login_required(login_url='login')
def non_government_employee_apply(request):
    if request.method == 'POST':
        form = NonGovernmentEmployeeForm(
            request.POST,
            request.FILES
        )

        if form.is_valid():
            employee = form.save(commit=False)
            employee.user = request.user
            employee.save()

            return redirect('student_dashboard')

    else:
        form = NonGovernmentEmployeeForm()

    return render(
        request,
        'students/non_government_employee.html',
        {'form': form}
    )


@login_required(login_url='login')
def citizen_apply(request):
    if request.method == 'POST':
        form = CitizenForm(
            request.POST,
            request.FILES
        )

        if form.is_valid():
            citizen = form.save(commit=False)
            citizen.user = request.user
            citizen.save()

            return redirect('student_dashboard')

    else:
        form = CitizenForm()

    return render(
        request,
        'students/citizenform.html',
        {'form': form}
    )


@login_required(login_url='login')
def pwd_apply(request):
    if request.method == 'POST':
        form = PWDForm(
            request.POST,
            request.FILES
        )

        if form.is_valid():
            pwd = form.save(commit=False)
            pwd.user = request.user
            pwd.save()

            return redirect('student_dashboard')

    else:
        form = PWDForm()

    return render(
        request,
        'students/pwd_form.html',
        {'form': form}
    )
@login_required(login_url='login')
def student_dashboard(request):
    bus_pass = BusPass.objects.filter(
        student__user=request.user
    ).first()

    student = StudentProfile.objects.filter(
        user=request.user
    ).first()

    from notifications.models import Notification
    notifications = Notification.objects.filter(
        user=request.user
    ).order_by('-created_at')[:5]

    context = {
        'bus_pass': bus_pass,
        'student': student,
        'user': request.user,
        'notifications': notifications,
    }

    return render(request, 'students/dashboard.html', context)