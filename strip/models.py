from django.db import models
from django.conf import settings
class Payment (models.Model):
  STATUS_PENDING=' Pending'
  STATUS_SUCCEDED='Succeded'
  STATUS_FAILED='Failed'

  STATUS_CHOICES=[
    (STATUS_PENDING,'Pending'),
     (STATUS_SUCCEDED,'Succeded'),
      (STATUS_FAILED,'Failed'),
  ]
  user = models.ForeignKey(settings.AUTH_USER_MODEL,on_delete=models.CASCADE,null=True,blank=True)
  stripe_payment_intent_id = models.CharField(max_length=100,unique=True)
  amount=models.IntegerField()
  currency= models.CharField(max_length=100,default='inr')
  status =models.CharField(max_length=100,choices=STATUS_CHOICES,default=STATUS_PENDING)
  created_at = models.DateTimeField(auto_now_add=True)
  updated_at=models.DateTimeField(auto_now=True)
  def __str__(self):
    return f"{self.stripe_payment_intent_id}-{self.amount}-{self.currency}"

