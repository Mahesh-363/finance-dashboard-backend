from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated

from finance.models import FinancialRecord
from django.db.models import Sum


class DashboardSummaryView(APIView):

    permission_classes = [IsAuthenticated]

    def get(self, request):

        if request.user.role == "admin":
            records = FinancialRecord.objects.all()
        else:
            records = FinancialRecord.objects.filter(
                user=request.user
            )

        total_income = records.filter(
            transaction_type='income'
        ).aggregate(Sum('amount'))['amount__sum'] or 0

        total_expense = records.filter(
            transaction_type='expense'
        ).aggregate(Sum('amount'))['amount__sum'] or 0

        net_balance = total_income - total_expense

        category_summary = records.values(
            'category'
        ).annotate(
            total=Sum('amount')
        )

        recent_transactions = records.order_by('-date')[:5]

        recent_data = [
            {
                "amount": r.amount,
                "type": r.transaction_type,
                "category": r.category,
                "date": r.date
            }
            for r in recent_transactions
        ]

        data = {
            "total_income": total_income,
            "total_expense": total_expense,
            "net_balance": net_balance,
            "category_summary": category_summary,
            "recent_transactions": recent_data
        }

        return Response(data)