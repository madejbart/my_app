from django.shortcuts import render
from django.urls import reverse_lazy
from django.views.generic import ListView, UpdateView, CreateView, DeleteView
from .models import Profile, Company, MyInvestment, Spendings, BodyCheck
# Create your views here.

def index(request):
    """The home page for finance."""
    return render(request, 'index.html')
class ProfilesView(ListView):
    model = Profile
    context_object_name = "profiles"
    template_name = "profiles.html"

class InvestmentsView(ListView):
    model = MyInvestment
    context_object_name = "myinvestments"
    template_name = "investments.html"

class InvestmentsCreateView(CreateView):
    model = MyInvestment
    success_url = reverse_lazy("finance_app:investments")
    template_name =  "new_investment.html"
    fields = "__all__"


class SpendingsView(ListView):
    model = Spendings
    context_object_name = "spendings"
    template_name = "spendings.html"

class BodyResultsView(ListView):
    model = BodyCheck
    context_object_name = "bodyresults"
    template_name = "bodyresults.html"

class BodyResultsCreateView(CreateView):
    model = BodyCheck
    success_url = reverse_lazy("finance_app:bodyresults")
    template_name = "new_bodyresults.html"
    fields = "__all__"
