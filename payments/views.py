from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from students.models import BusPass
from .forms import ApprovalIDForm
from datetime import date
from dateutil.relativedelta import relativedelta
import qrcode
import os
from django.conf import settings as django_settings

DURATION_PRICE = {
    '1': 500,
    '3': 1400,
    '6': 2500,
    '12': 4500,
}

DURATION_LABEL = {
    '1': '1 Month',
    '3': '3 Months',
    '6': '6 Months',
    '12': '1 Year',
}


def generate_qr_code(bus_pass):
    qr_data = (
        f"Pass Number: {bus_pass.pass_number}\n"
        f"Approval ID: {bus_pass.approval_id}\n"
        f"Name: {bus_pass.student.full_name}\n"
        f"Route: {bus_pass.student.route_from} to {bus_pass.student.route_to}\n"
        f"Valid: {bus_pass.start_date} to {bus_pass.end_date}\n"
        f"Amount: Rs.{bus_pass.amount}"
    )
    qr = qrcode.make(qr_data)
    qr_dir = os.path.join(django_settings.MEDIA_ROOT, 'qr_codes')
    os.makedirs(qr_dir, exist_ok=True)
    qr_filename = f"qr_{bus_pass.pass_number}.png"
    qr_path = os.path.join(qr_dir, qr_filename)
    qr.save(qr_path)
    bus_pass.qr_code = f"qr_codes/{qr_filename}"
    bus_pass.save()


@login_required(login_url='login')
def payment_verification(request):
    message = None

    if request.method == 'POST':
        form = ApprovalIDForm(request.POST)
        if form.is_valid():
            approval_id = form.cleaned_data['approval_id']
            duration = form.cleaned_data['duration']
            route_from = form.cleaned_data['route_from']
            route_to = form.cleaned_data['route_to']

            try:
                bus_pass = BusPass.objects.get(
                    approval_id=approval_id,
                    status='approved'
                )

                if bus_pass.payment_status == 'completed':
                    message = 'already_paid'
                else:
                    request.session['approval_id'] = approval_id
                    request.session['duration'] = duration
                    request.session['route_from'] = route_from
                    request.session['route_to'] = route_to

                    return render(request, 'payments/checkout.html', {
                        'bus_pass': bus_pass,
                        'amount': DURATION_PRICE[duration],
                        'duration_label': DURATION_LABEL[duration],
                        'route_from': route_from,
                        'route_to': route_to,
                    })

            except BusPass.DoesNotExist:
                message = 'invalid'
    else:
        form = ApprovalIDForm()

    return render(request, 'payments/payment.html', {
        'form': form,
        'message': message,
    })


@login_required(login_url='login')
def mock_card_payment(request):
    approval_id = request.session.get('approval_id')
    duration = request.session.get('duration')

    if not approval_id or not duration:
        return redirect('payment')

    bus_pass = BusPass.objects.get(approval_id=approval_id)

    return render(request, 'payments/card_payment.html', {
        'bus_pass': bus_pass,
        'amount': DURATION_PRICE[duration],
        'duration_label': DURATION_LABEL[duration],
    })


@login_required(login_url='login')
def process_payment(request):
    if request.method == 'POST':
        approval_id = request.session.get('approval_id')
        duration = request.session.get('duration')
        route_from = request.session.get('route_from')
        route_to = request.session.get('route_to')

        if not approval_id:
            return redirect('payment')

        bus_pass = BusPass.objects.get(approval_id=approval_id)
        months = int(duration)
        amount = DURATION_PRICE[duration]

        bus_pass.payment_status = 'completed'
        bus_pass.final_pass_generated = True
        bus_pass.amount = amount
        bus_pass.start_date = date.today()
        bus_pass.end_date = date.today() + relativedelta(months=months)
        bus_pass.student.route_from = route_from
        bus_pass.student.route_to = route_to
        bus_pass.student.save()
        bus_pass.save()

        generate_qr_code(bus_pass)

        return render(request, 'payments/processing.html', {
            'bus_pass': bus_pass,
        })

    return redirect('payment')


@login_required(login_url='login')
def view_pass(request):
    bus_pass = BusPass.objects.filter(
        student__user=request.user,
        payment_status='completed'
    ).first()

    if not bus_pass:
        return redirect('payment')

    return render(request, 'payments/pass.html', {
        'bus_pass': bus_pass
    })
@login_required(login_url='login')
def qr_view(request):
    bus_pass = BusPass.objects.filter(
        student__user=request.user,
        payment_status='completed'
    ).first()

    if not bus_pass:
        return redirect('payment')

    return render(request, 'payments/qr_code.html', {
        'bus_pass': bus_pass
    })