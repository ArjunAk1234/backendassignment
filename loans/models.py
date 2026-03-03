from django.db import models
class Customer(models.Model):
 first_name=models.CharField(max_length=50)
 last_name=models.CharField(max_length=50)
 age=models.IntegerField()
 phone_number=models.CharField(max_length=20)
 monthly_income=models.FloatField()
 approved_limit=models.FloatField()
 current_debt=models.FloatField(default=0)
class Loan(models.Model):
 customer=models.ForeignKey(Customer,on_delete=models.CASCADE)
 loan_amount=models.FloatField()
 interest_rate=models.FloatField()
 tenure=models.IntegerField()
 monthly_installment=models.FloatField()
 emis_paid_on_time=models.IntegerField(default=0)
