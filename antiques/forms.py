from django import forms
from django.core.validators import MinLengthValidator, MaxValueValidator, MinValueValidator, RegexValidator
from .models import AntiqueExhibit, Collector


class AntiqueExhibitForm(forms.ModelForm):
    # Валідація для текстового введення колекціонера
    collector_name = forms.CharField(
        label='Ім’я колекціонера',
        validators=[
            MinLengthValidator(3, message="Ім'я повинно містити принаймні 3 символи"),
        ],
        widget=forms.TextInput(attrs={'class': 'form-control'})
    )

    class Meta:
        model = AntiqueExhibit
        fields = ['title', 'origin_year', 'estimated_value', 'description']

        # Декларативна валідація (Аналог анотацій у C#)
        widgets = {
            'title': forms.TextInput(attrs={'class': 'form-control'}),
            'origin_year': forms.NumberInput(attrs={'class': 'form-control'}),
            'estimated_value': forms.NumberInput(attrs={'class': 'form-control'}),
            'description': forms.Textarea(attrs={'rows': 3, 'class': 'form-control'}),
        }

    def clean_estimated_value(self):
        # Приклад кастомної валідації на рівні сервера
        value = self.cleaned_data.get('estimated_value')
        if value and value > 10000000:
            raise forms.ValidationError("Ціна не може перевищувати 10,000,000 грн.")
        return value