import math
from .models import Loan
def calculate_emi(P,R,N):
 r=R/(12*100)
 return round(P*r*(1+r)**N/((1+r)**N-1),2)
def calculate_credit_score(customer):
 loans=Loan.objects.filter(customer=customer)
 score=50+loans.filter(emis_paid_on_time__gte=10).count()*5-loans.count()*2
 return max(0,min(100,score))
def interest_slab(score):
 return 10 if score>50 else 12 if score>30 else 16 if score>10 else None
