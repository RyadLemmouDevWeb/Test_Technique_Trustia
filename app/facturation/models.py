from django.db import models

class Produit(models.Model):
    nom = models.CharField(max_length=200, verbose_name="Nom du produit")
    prix = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="Prix unitaire (€)")
    date_peremption = models.DateField(verbose_name="Date de péremption")

    def __str__(self):
        return f"{self.nom} - {self.prix}€"

class Facture(models.Model):
    date_creation = models.DateTimeField(auto_now_add=True)

    @property
    def nombre_total_produits(self):
        return sum(ligne.quantite for ligne in self.lignes.all())

    @property
    def total_a_payer(self):
        return sum(ligne.sous_total for ligne in self.lignes.all())

    def __str__(self):
        return f"Facture #{self.id} du {self.date_creation.strftime('%d/%m/%Y')}"

class LigneFacture(models.Model):
    facture = models.ForeignKey(Facture, related_name='lignes', on_delete=models.CASCADE)
    produit = models.ForeignKey(Produit, on_delete=models.CASCADE)
    quantite = models.PositiveIntegerField(default=1)

    @property
    def sous_total(self):
        return self.produit.prix * self.quantite
