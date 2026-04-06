from rest_framework import viewsets
from django_filters.rest_framework import DjangoFilterBackend

from .models import FinancialRecord
from .serializers import FinancialRecordSerializer
from .permissions import RoleBasedPermission


class FinancialRecordViewSet(viewsets.ModelViewSet):

    serializer_class = FinancialRecordSerializer
    permission_classes = [RoleBasedPermission]

    filter_backends = [DjangoFilterBackend]

    filterset_fields = [
        'transaction_type',
        'category',
        'date'
    ]

    def get_queryset(self):
        return FinancialRecord.objects.filter(
            user=self.request.user
        )

    def perform_create(self, serializer):
        serializer.save(
            user=self.request.user
        )