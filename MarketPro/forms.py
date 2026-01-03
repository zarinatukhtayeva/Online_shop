from django import forms
from .models import Buyurtma

class BuyurtmaForm(forms.ModelForm):
    class Meta:
        model = Buyurtma
        fields = ['ism', 'familiya', 'telefon', 'manzil']
        widgets = {
            'ism': forms.TextInput(attrs={'class': 'w-full px-4 py-3 rounded-xl border border-gray-200 focus:ring-2 focus:ring-blue-500 outline-none'}),
            'familiya': forms.TextInput(attrs={'class': 'w-full px-4 py-3 rounded-xl border border-gray-200 focus:ring-2 focus:ring-blue-500 outline-none'}),
            'telefon': forms.TextInput(attrs={'class': 'w-full px-4 py-3 rounded-xl border border-gray-200 focus:ring-2 focus:ring-blue-500 outline-none', 'placeholder': '+998'}),
            'manzil': forms.Textarea(attrs={'class': 'w-full px-4 py-3 rounded-xl border border-gray-200 focus:ring-2 focus:ring-blue-500 outline-none', 'rows': 3}),
        }    