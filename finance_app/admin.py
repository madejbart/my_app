from django.contrib import admin

# Register your models here.
from .models import Company, Profile, Endpoint, InvestmentType, MyInvestment
from .models import Spendings, MySpendings, BodyCheck, Dish, Vocabulary, Vocab_cat, Language, StudentProfile

admin.site.register(Company)
admin.site.register(Profile)
admin.site.register(Endpoint)
admin.site.register(InvestmentType)
admin.site.register(MyInvestment)
admin.site.register(Spendings)
admin.site.register(MySpendings)
admin.site.register(BodyCheck)
admin.site.register(Dish)
admin.site.register(Vocabulary)
admin.site.register(Vocab_cat)
admin.site.register(Language)
admin.site.register(StudentProfile)

