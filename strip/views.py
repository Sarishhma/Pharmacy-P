import json
from django.conf import settings
from django.http import JsonResponse, HttpResponseBadRequest
from django.views.decorators.csrf import csrf_exempt
import stripe
from .models import Payment

stripe.api_key = settings.STRIPE_SECRET_KEY


@csrf_exempt
def create_payment_intent(request):
    if request.method != "POST":
        return HttpResponseBadRequest("Only POST method is allowed")

    try:
        data = json.loads(request.body.decode("utf-8"))
        total = data.get('total')
        currency = data.get("currency", "inr").lower()
        
        if total is None:
            return HttpResponseBadRequest("Amount is missing: total parameter required")
        
        amount_in_cents = int(round(float(total) * 100))
        if amount_in_cents <= 0:
            return JsonResponse({'error': 'Amount must be greater than zero'}, status=400)
        intent = stripe.PaymentIntent.create(
            amount=amount_in_cents,
            currency=currency
        )
        payment =Payment.objects.create(
          stripe_payment_intent_id = intent.id,
          amount=amount_in_cents,
          currency=currency,
          status = Payment.STATUS_PENDING  
        )
        return JsonResponse({'clientSecret': intent.client_secret})
       
    except Exception as e:
        return JsonResponse({'error': str(e)}, status=400)  