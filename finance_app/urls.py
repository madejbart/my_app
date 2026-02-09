"""Defines URL patterns for finance_app."""
from django.urls import path
from . import views

app_name = 'finance_app'
urlpatterns = [
    path('', views.index, name="index"),
    path("investments/add", views.InvestmentsCreateView.as_view(), name="new_investment"),
    path("bodyresults/add", views.BodyResultsCreateView.as_view(), name="new_bodyresult"),
    path("bodyresults", views.BodyResultsView.as_view(), name="bodyresults"),
    path('profiles', views.ProfilesView.as_view(), name="profiles"),
    path('spendings', views.SpendingsView.as_view(), name="spendings"),
    path('investments', views.InvestmentsView.as_view(), name="investments")
]



