from django.contrib import admin
from .models import Expense

@admin.register(Expense)
class ExpenseAdmin(admin.ModelAdmin):
    list_display = ("user", "description", "amount", "date", "category")
    list_filter = ("category", "date")
    search_fields = ("description", "notes", "user__username")
