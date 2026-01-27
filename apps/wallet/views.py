from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from rest_framework.exceptions import PermissionDenied

from .models import Transaction


class WalletDashboardView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        user = request.user

        # فقط employee اجازه دارد
        if user.role != 'employee':
            raise PermissionDenied("Only employees can access wallet dashboard.")

        # اگر employee object هنوز ساخته نشده
        if not hasattr(user, 'employee'):
            raise PermissionDenied("Employee profile not found.")

        employee = user.employee
        wallet = employee.wallet

        credit_limit = employee.credit_limit
        remaining_credit = wallet.balance
        used_credit = credit_limit - remaining_credit

        transactions = Transaction.objects.filter(
            wallet=wallet
        ).order_by('-created_at')[:10]

        return Response({
            "credit_limit": credit_limit,
            "used_credit": used_credit,
            "remaining_credit": remaining_credit,
            "recent_transactions": [
                {
                    "type": t.type,
                    "amount": t.amount,
                    "description": t.description,
                    "created_at": t.created_at,
                } for t in transactions
            ]
        })
