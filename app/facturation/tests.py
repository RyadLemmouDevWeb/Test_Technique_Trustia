from decimal import Decimal
import logging
from datetime import timedelta

from django.test import TestCase
from django.urls import reverse
from django.utils import timezone

from .forms import LigneFactureForm
from .models import Facture, LigneFacture, Produit


logger = logging.getLogger("facturation.tests")
if not logger.handlers:
	handler = logging.StreamHandler()
	handler.setFormatter(logging.Formatter("[TEST] %(message)s"))
	logger.addHandler(handler)
logger.setLevel(logging.INFO)
logger.propagate = False


class FactureModelTests(TestCase):
	@classmethod
	def setUpClass(cls):
		super().setUpClass()
		logger.info("Demarrage de la suite de tests FactureModelTests")

	def setUp(self):
		logger.info("Preparation des donnees de test (produits)")
		self.produit_a = Produit.objects.create(
			nom="Clavier",
			prix=Decimal("29.90"),
			date_peremption="2030-01-01",
		)
		self.produit_b = Produit.objects.create(
			nom="Souris",
			prix=Decimal("15.50"),
			date_peremption="2030-01-01",
		)

	def test_nombre_total_produits_calcule_la_somme_des_quantites(self):
		logger.info("Test nombre_total_produits: creation d'une facture avec 2 lignes")
		facture = Facture.objects.create()
		LigneFacture.objects.create(facture=facture, produit=self.produit_a, quantite=2)
		LigneFacture.objects.create(facture=facture, produit=self.produit_b, quantite=3)
		resultat = facture.nombre_total_produits
		logger.info("Resultat nombre_total_produits=%s (attendu=5)", resultat)

		self.assertEqual(resultat, 5, "Le nombre total de produits doit etre egal a 5")

	def test_total_a_payer_calcule_la_somme_des_sous_totaux(self):
		logger.info("Test total_a_payer: calcul des sous-totaux de la facture")
		facture = Facture.objects.create()
		LigneFacture.objects.create(facture=facture, produit=self.produit_a, quantite=2)
		LigneFacture.objects.create(facture=facture, produit=self.produit_b, quantite=3)
		resultat = facture.total_a_payer
		logger.info("Resultat total_a_payer=%s (attendu=106.30)", resultat)

		self.assertEqual(resultat, Decimal("106.30"), "Le total a payer doit etre egal a 106.30")

	def test_facture_sans_lignes_donne_zero(self):
		logger.info("Test facture sans lignes: verification des valeurs par defaut")
		facture = Facture.objects.create()
		nombre = facture.nombre_total_produits
		total = facture.total_a_payer
		logger.info("Resultats facture vide: nombre_total_produits=%s, total_a_payer=%s", nombre, total)

		self.assertEqual(nombre, 0, "Une facture sans ligne doit avoir 0 produit")
		self.assertEqual(total, 0, "Une facture sans ligne doit avoir un total a payer de 0")


class LigneFactureFormTests(TestCase):
	def test_refuse_un_produit_perime(self):
		produit_perime = Produit.objects.create(
			nom="Lait",
			prix=Decimal("2.40"),
			date_peremption=timezone.localdate() - timedelta(days=1),
		)
		form = LigneFactureForm(data={"produit": produit_perime.id, "quantite": 1})

		self.assertFalse(form.is_valid())
		self.assertIn("Ce produit est perime", str(form.errors))

	def test_accepte_un_produit_non_perime(self):
		produit_valide = Produit.objects.create(
			nom="Pates",
			prix=Decimal("1.80"),
			date_peremption=timezone.localdate() + timedelta(days=10),
		)
		form = LigneFactureForm(data={"produit": produit_valide.id, "quantite": 2})

		self.assertTrue(form.is_valid(), form.errors)


class ProduitSearchViewTests(TestCase):
	def setUp(self):
		for idx in range(11):
			Produit.objects.create(
				nom=f"Pommes {idx}",
				prix=Decimal("3.20"),
				date_peremption="2030-01-01"
			)
		Produit.objects.create(nom="Poires", prix=Decimal("4.10"), date_peremption="2030-01-01")

	def test_recherche_filtre_la_liste_des_produits(self):
		reponse = self.client.get(reverse("produit_list"), {"q": "pomm"})

		self.assertContains(reponse, "Pommes 0")
		self.assertNotContains(reponse, "Poires")

	def test_pagination_conserve_le_terme_de_recherche(self):
		reponse = self.client.get(reverse("produit_list"), {"q": "pomm"})

		self.assertContains(reponse, "?page=2&q=pomm")
