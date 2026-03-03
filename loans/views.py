
from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import Customer, Loan
from .serializers import CustomerSerializer, LoanSerializer
from .utils import calculate_emi, calculate_credit_score, interest_slab


@api_view(['POST'])
def register(request):
    d = request.data
    approved = round((36 * d['monthly_income']) / 100000) * 100000

    customer = Customer.objects.create(
        first_name=d['first_name'],
        last_name=d['last_name'],
        age=d['age'],
        phone_number=d['phone_number'],
        monthly_income=d['monthly_income'],
        approved_limit=approved
    )

    return Response(CustomerSerializer(customer).data)


@api_view(['POST'])
def check_eligibility(request):
    customer = Customer.objects.get(id=request.data['customer_id'])

    score = calculate_credit_score(customer)
    slab = interest_slab(score)

    emi = calculate_emi(
        request.data['loan_amount'],
        request.data['interest_rate'],
        request.data['tenure']
    )

    return Response({
        "customer_id": customer.id,
        "approval": slab is not None,
        "interest_rate": request.data['interest_rate'],
        "corrected_interest_rate": slab,
        "tenure": request.data['tenure'],
        "monthly_installment": emi
    })


@api_view(['POST'])
def create_loan(request):
    customer = Customer.objects.get(id=request.data['customer_id'])

    slab = interest_slab(calculate_credit_score(customer))

    if slab is None:
        return Response({"loan_approved": False})

    emi = calculate_emi(
        request.data['loan_amount'],
        slab,
        request.data['tenure']
    )

    loan = Loan.objects.create(
        customer=customer,
        loan_amount=request.data['loan_amount'],
        interest_rate=slab,
        tenure=request.data['tenure'],
        monthly_installment=emi
    )

    return Response({
        "loan_id": loan.id,
        "loan_approved": True,
        "monthly_installment": emi
    })


@api_view(['GET'])
def view_loan(request, loan_id):
    loan = Loan.objects.get(id=loan_id)
    return Response(LoanSerializer(loan).data)


@api_view(['GET'])
def view_loans(request, customer_id):
    loans = Loan.objects.filter(customer_id=customer_id)
    return Response(LoanSerializer(loans, many=True).data)

@api_view(['GET'])
def view_all_customers(request):
    customers = Customer.objects.all()
    return Response(CustomerSerializer(customers, many=True).data)


@api_view(['GET'])
def view_all_loans(request):
    loans = Loan.objects.all()
    return Response(LoanSerializer(loans, many=True).data)