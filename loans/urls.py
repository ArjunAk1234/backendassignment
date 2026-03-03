from django.urls import path
from . import views

urlpatterns = [
    path('register/', views.register),
    path('check-eligibility/', views.check_eligibility),
    path('create-loan/', views.create_loan),
    path('loan/<int:loan_id>/', views.view_loan),
    path('loans/<int:customer_id>/', views.view_loans),
    path('customers/', views.view_all_customers),
    path('all-loans/', views.view_all_loans),
]