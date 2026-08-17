import csv
from datetime import date, timedelta
from decimal import Decimal

from django.contrib import messages
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.db.models import Sum
from django.http import HttpResponse
from django.shortcuts import get_object_or_404, redirect, render

from .category_predictor import predict_category
from .forms import ExpenseForm
from .models import Expense

@login_required
def dashboard(request):
    expenses = Expense.objects.filter(user=request.user)
    period = request.GET.get("period", "all")
    today = date.today()

    if period == "today":
        expenses = expenses.filter(date=today)
    elif period == "week":
        expenses = expenses.filter(date__gte=today - timedelta(days=6), date__lte=today)
    elif period == "month":
        expenses = expenses.filter(date__year=today.year, date__month=today.month)

    total = expenses.aggregate(total=Sum("amount"))["total"] or Decimal("0")
    category_data = list(
        expenses.values("category").annotate(total=Sum("amount")).order_by("-total")
    )

    return render(request, "expenses/dashboard.html", {
        "expenses": expenses[:20],
        "total": total,
        "category_data": category_data,
        "period": period,
    })

@login_required
def add_expense(request):
    form = ExpenseForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        expense = form.save(commit=False)
        expense.user = request.user
        expense.category = predict_category(expense.description)
        expense.save()
        messages.success(request, f"Expense added. Category predicted: {expense.category}")
        return redirect("dashboard")
    return render(request, "expenses/expense_form.html", {"form": form, "title": "Add Expense"})

@login_required
def edit_expense(request, pk):
    expense = get_object_or_404(Expense, pk=pk, user=request.user)
    form = ExpenseForm(request.POST or None, instance=expense)
    if request.method == "POST" and form.is_valid():
        expense = form.save(commit=False)
        expense.category = predict_category(expense.description)
        expense.save()
        messages.success(request, "Expense updated successfully.")
        return redirect("dashboard")
    return render(request, "expenses/expense_form.html", {"form": form, "title": "Edit Expense"})

@login_required
def delete_expense(request, pk):
    expense = get_object_or_404(Expense, pk=pk, user=request.user)
    if request.method == "POST":
        expense.delete()
        messages.success(request, "Expense deleted.")
        return redirect("dashboard")
    return render(request, "expenses/delete_confirm.html", {"expense": expense})

def signup(request):
    if request.user.is_authenticated:
        return redirect("dashboard")
    form = UserCreationForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        user = form.save()
        login(request, user)
        return redirect("dashboard")
    return render(request, "expenses/signup.html", {"form": form})

@login_required
def export_csv(request):
    expenses = Expense.objects.filter(user=request.user)
    response = HttpResponse(content_type="text/csv")
    response["Content-Disposition"] = 'attachment; filename="expense_report.csv"'
    writer = csv.writer(response)
    writer.writerow(["Date", "Description", "Amount", "Category", "Notes"])
    for e in expenses:
        writer.writerow([e.date, e.description, e.amount, e.category, e.notes])
    return response

@login_required
def export_pdf(request):
    from reportlab.lib.pagesizes import A4
    from reportlab.pdfgen import canvas

    expenses = Expense.objects.filter(user=request.user)
    response = HttpResponse(content_type="application/pdf")
    response["Content-Disposition"] = 'attachment; filename="expense_report.pdf"'

    p = canvas.Canvas(response, pagesize=A4)
    width, height = A4
    y = height - 50
    p.setFont("Helvetica-Bold", 16)
    p.drawString(50, y, "Smart Expense Tracker - Expense Report")
    y -= 30
    p.setFont("Helvetica", 10)
    p.drawString(50, y, f"User: {request.user.username}")
    y -= 25
    p.drawString(50, y, "Date")
    p.drawString(110, y, "Description")
    p.drawString(300, y, "Amount")
    p.drawString(390, y, "Category")
    y -= 18

    for e in expenses:
        if y < 50:
            p.showPage()
            y = height - 50
        p.drawString(50, y, str(e.date))
        p.drawString(110, y, e.description[:28])
        p.drawString(300, y, f"₹{e.amount}")
        p.drawString(390, y, e.category)
        y -= 16

    p.save()
    return response
