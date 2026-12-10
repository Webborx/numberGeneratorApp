from  django.forms import forms,ModelForm
from . models import numb


class numbersform(ModelForm):
    class Meta:
        model=numb
        fields="__all__"


from django import forms
from .models import numb

class numbersform(forms.ModelForm):
    class Meta:
        model = numb
        fields = ['inputnumb', 'Areacode', 'countrycode']
