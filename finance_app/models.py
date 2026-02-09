from django.db import models
from datetime import datetime

# Create your models here.
class Company(models.Model):
    """a Company that I should take a look """
    name = models.CharField(max_length=20)
    country = models.CharField(max_length=20)
    sector = models.CharField(max_length=20)

class InvestmentType(models.Model):
    """Type of Investment that is connected to MyInvestment model """
    """capital - yes for used capital for the investment, work_force - yes for time invested for the investment"""
    name = models.CharField(max_length=20)
    capital = models.BooleanField(blank=True, null=True)
    work_force = models.BooleanField(blank=True, null=True)
    def __str__(self):
        return f"{self.name}"

#
class MyInvestment(models.Model):
    """ Real investments that I purchased """
    name = models.CharField(max_length=20)
    priceOpen = models.IntegerField(blank=True, null=True)
    currency = models.CharField(max_length=3, default="USD")
    type = models.ForeignKey(to=InvestmentType, on_delete=models.PROTECT, related_name="myinvestemnts")
    actual_price = models.IntegerField(blank=True, null=True)
    actualtotalreturn = models.IntegerField(blank=True, null=True)
    datepurchase = models.DateTimeField(blank=True, null=True, default=datetime.now())
    timespanweeks = models.IntegerField(blank=True, null=True)
    class Meta:
        verbose_name_plural = 'myinvestments'
        db_table = 'myinvestment'

class Profile(models.Model):
    """a Profile of companies for searching deeper """
    profile_name = models.CharField(max_length=20)
    date_updated = models.DateTimeField(blank=True, null=True, default=datetime.now())
    frequency = models.IntegerField(blank=True, null=True)
    marketCapMoreThan = models.IntegerField(blank=True, null=True)
    marketCapLowerThan = models.IntegerField(blank=True, null=True)
    priceMoreThan = models.IntegerField(blank=True, null=True)
    priceLowerThan = models.IntegerField(blank=True, null=True)
    betaMoreThan = models.IntegerField(blank=True, null=True)
    betaLowerThan = models.IntegerField(blank=True, null=True)
    volumeMoreThan = models.IntegerField(blank=True, null=True)
    volumeLowerThan = models.IntegerField(blank=True, null=True)
    dividendMoreThan = models.IntegerField(blank=True, null=True)
    dividendLowerThan = models.IntegerField(blank=True, null=True)
    industry = models.CharField(max_length=20, blank=True)
    country = models.CharField(max_length=20, blank=True)
    sector = models.CharField(max_length=20, blank=True)
    enabled = models.BooleanField(blank=True, null=True)

    class Meta:
        verbose_name_plural = 'profiles'
        db_table = 'profile'

class Result(models.Model):
    date_result = models.DateTimeField(blank=True, null=True)
    profile = models.ForeignKey(to=Profile, on_delete=models.PROTECT, related_name="results")


class Endpoint(models.Model):
    endpoint_name = models.CharField(max_length=20)
    date_updated = models.DateTimeField(blank=True, null=True, default=datetime.now())
    endpoint_data_type = models.CharField(max_length=60)
    enabled = models.BooleanField(blank=True, null=True)
    frequency = models.IntegerField(blank=True, null=True)

    class Meta:
        verbose_name_plural = 'endpoints'
        db_table = 'endpoint'

class Spendings(models.Model):
    """a category of spendings """
    spending_name = models.CharField(max_length=30)
    regular = models.BooleanField(blank=False, null=False, default=False)
    investment = models.BooleanField(blank=False, null=False, default=False)
    account = models.CharField(max_length=30)
    def __str__(self):
        return f"{self.spending_name}"

class MySpendings(models.Model):
    name = models.CharField(max_length=30)
    category = models.ForeignKey(to=Spendings, on_delete=models.PROTECT, related_name="myspendings")
    weeklyAmount = models.FloatField()
    currency = models.CharField(max_length=5)

    class Meta:
        verbose_name_plural = 'myspendings'
        db_table = 'myspending'


class BodyCheck(models.Model):
    """a body check info """
    result_name = models.CharField(max_length=30)
    inrvalue = models.FloatField(blank=False, null=False)
    inrdatetime = models.DateTimeField(blank=False, null=False)
    bloodpressurevalue = models.IntegerField(blank=True, null=True)
    bloodpressdate = models.DateTimeField(blank=True, null=True)
    def __str__(self):
        return f"{self.result_name}"

class Dish(models.Model):
    """dishes for self cooking """
    dish_name = models.CharField(max_length=30)
    ingredient1 = models.CharField(max_length=30)
    ingredient2 = models.CharField(max_length=30)
    ingredient3 = models.CharField(max_length=30)
    ingredient4 = models.CharField(max_length=30)
    ingredient5 = models.CharField(max_length=30)
    description = models.CharField(max_length=100)
    def __str__(self):
        return f"{self.dish_name}"

class Vocab_cat(models.Model):
    """group of vocabulary"""
    name = models.CharField(max_length=30, default='default')
    description = models.CharField(max_length=100)
    def __str__(self):
        return f"{self.name}"


class Language(models.Model):
    """language of vocabulary"""
    lang_name = models.CharField(max_length=30, default='english')
    def __str__(self):
        return f"{self.lang_name}"

class Vocabulary(models.Model):
    """vocabulary for self learning"""
    word = models.CharField(max_length=30)
    description = models.CharField(max_length=100)
    category = models.ForeignKey(to=Vocab_cat, on_delete=models.PROTECT, blank=False, default='default_cat')
    language_level = models.ForeignKey(to=Language, on_delete=models.PROTECT, blank=False, default='english_l')
    synonym1 = models.CharField(max_length=30, blank=True)
    synonym2 = models.CharField(max_length=30, blank=True)
    example1 = models.CharField(max_length=130)
    example2 = models.CharField(max_length=130, blank=True)
    def __str__(self):
        return f"{self.word}"
    class Meta:
        verbose_name_plural = 'vocabs'
        db_table = 'vocabulary'

class StudentProfile(models.Model):
    """ Student profile description"""
    studentname = models.CharField(max_length=60)
    learningLevel = models.ForeignKey(to=Language, on_delete=models.PROTECT, blank=False, default=False)
    category_learning = models.ForeignKey(to=Vocab_cat, on_delete=models.PROTECT, blank=False, default=False)
    weeksnumbersforlearning = models.CharField(max_length=60)
    activatelearning = models.BooleanField(blank=False, null=False, default=False)
    def __str__(self):
        return f"{self.studentname}"