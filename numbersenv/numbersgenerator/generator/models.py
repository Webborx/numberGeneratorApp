from django.db import models


# Create your models here.
class numb(models.Model):
    inputnumb= models.IntegerField(null=False)
    countrycode=models.IntegerField(null=False)
    Areacode=models.IntegerField(null=False)

    def __str__(self):
        return f"{self.inputnumb} {self.countrycode}{self.Areacode}"
    
class numb(models.Model):
    inputnumb = models.IntegerField()
    Areacode = models.CharField(max_length=5)
    countrycode = models.CharField(max_length=5)

    def __str__(self):
        return f"{self.countrycode} {self.Areacode}"







