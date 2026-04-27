from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from students.models import BusPass


def admin_dashboard(request):
    total_applications = BusPass.objects.count()
    pending_applications = BusPass.objects.filter(status='pending').count()
    approved_applications = BusPass.objects.filter(status='approved').count()
    rejected_applications = BusPass.objects.filter(status='rejected').count()
    renewal_requests = BusPass.objects.filter(renewal_requested=True).count()
    payment_completed = BusPass.objects.filter(payment_status='completed').count()
    applications = BusPass.objects.all().order_by('-created_at')

    context = {
        'total_applications': total_applications,
        'pending_applications': pending_applications,
        'approved_applications': approved_applications,
        'rejected_applications': rejected_applications,
        'renewal_requests': renewal_requests,
        'payment_completed': payment_completed,
        'applications': applications,
    }
    return render(request, 'adminpanel/dashboard.html', context)


def application_detail(request, pk):
    application = get_object_or_404(BusPass, pk=pk)

    if request.method == 'POST':
        action = request.POST.get('action')
        if action == 'approve':
            application.status = 'approved'
            messages.success(request, "Application approved successfully!")
        elif action == 'reject':
            application.status = 'rejected'
            messages.success(request, "Application rejected.")
        application.save()
        return redirect('admin_dashboard')

    return render(request, 'adminpanel/application_detail.html', {'application': application})