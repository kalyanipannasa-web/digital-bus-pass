from django.urls import path
from .views import (
    payment_verification,
    mock_card_payment,
    process_payment,
    view_pass,
    qr_view
)

urlpatterns = [
    path('payment/', payment_verification, name='payment'),
    path('card-payment/', mock_card_payment, name='mock_card_payment'),
    path('process-payment/', process_payment, name='process_payment'),
    path('pass/', view_pass, name='view_pass'),
    path('qr/', qr_view, name='qr_view'),
]