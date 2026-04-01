from django import forms
from django.forms import inlineformset_factory
from django.utils import timezone
from .models import Facture, LigneFacture, Produit


class ProduitForm(forms.ModelForm):
    date_peremption = forms.DateField(
        input_formats=['%Y-%m-%d', '%d/%m/%Y', '%d-%m-%Y'],
        widget=forms.DateInput(
            format='%Y-%m-%d',
            attrs={
                'type': 'date',
                'class': 'form-control',
            }
        ),
        help_text='Formats acceptés: JJ/MM/AAAA ou AAAA-MM-JJ',
    )

    class Meta:
        model = Produit
        fields = ['nom', 'prix', 'date_peremption']
        widgets = {
            'nom': forms.TextInput(attrs={'class': 'form-control'}),
            'prix': forms.NumberInput(attrs={'class': 'form-control', 'step': '0.01'}),
        }


class LigneFactureForm(forms.ModelForm):
    class Meta:
        model = LigneFacture
        fields = ['produit', 'quantite']
        widgets = {
            'produit': forms.Select(attrs={'class': 'form-control'}),
            'quantite': forms.NumberInput(attrs={'class': 'form-control', 'min': '1'}),
        }

    def clean_produit(self):
        produit = self.cleaned_data.get('produit')
        if produit and produit.date_peremption < timezone.localdate():
            raise forms.ValidationError(
                "Ce produit est perime et ne peut pas etre ajoute a une facture."
            )
        return produit

LigneFactureFormSet = inlineformset_factory(
    Facture, 
    LigneFacture, 
    form=LigneFactureForm,
    extra=1,                        
    can_delete=False,
    min_num=1,
    validate_min=True
)