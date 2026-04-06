from django.contrib import admin
from .models import FinancialRecord


@admin.register(FinancialRecord)
class FinancialRecordAdmin(admin.ModelAdmin):

    list_display = (
        'user',
        'amount',
        'transaction_type',
        'category',
        'date'
    )

    list_filter = (
        'transaction_type',
        'category',
        'date'
    )