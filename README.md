# 🚀 Test Technique Trustia

Ce projet est composé de deux parties :

- **Exercice 1** : Script Python de formatage et affichage de texte en console  
- **Exercice 2** : Application web Django de gestion de produits et facturation  

---

## ⚡ Démarrage rapide

```bash
# Cloner le dépôt
git clone <url-du-repo>
cd Test_Technique_Trustia

# Environnement virtuel
python3 -m venv .venv
source .venv/bin/activate

# Installer les dépendances
pip install -r app/requirements.txt

# Initialiser la base de données
cd app
python manage.py migrate

# Lancer le serveur
python manage.py runserver
```

👉 Application disponible sur : http://127.0.0.1:8000/

---

## 📦 Exercice 1 — Affichage de blocs de texte

**Fichier :** `Exercice_1.py`

### 🎯 Objectif
Afficher des blocs de texte formatés et encadrés en console.

### ⚙️ Fonctionnement
- Les données sont stockées dans un dictionnaire (`dictionnaire_phrases`)
- L’ordre d’affichage est contrôlé via `ordre_affichage`
- Les phrases peuvent être activées/désactivées (`afficher`)
- Le texte est automatiquement :
  - mis en minuscules
  - formaté selon une largeur maximale (`MAX_WIDTH`)
  - encadré avec `|` et `-`

### ▶️ Exécution

```bash
python Exercice_1.py
```

### 🛠️ Personnalisation
- Modifier la largeur → `MAX_WIDTH`
- Ajouter un bloc → dictionnaire + ordre_affichage
- Masquer une phrase → `afficher = False`

---

## 🌐 Exercice 2 — Application Django

Application : **facturation**

### 🧩 Fonctionnalités

#### Produits
- Liste paginée
- Barre de recherche (filtre par nom avec `icontains`)
- Création / modification / suppression

#### Factures
- Création avec plusieurs lignes (formset)
- Blocage des produits périmés lors de l ajout à la facture (validation back-end)
- Calcul automatique :
  - total produits
  - total à payer
- Liste et détail des factures
- Mode impression (bouton "Imprimer la facture" + styles print)

---

## 🛠️ Stack technique

- Python 3.11+
- Django 6
- SQLite
- Bootstrap + CSS

---

## 🗄️ Modèles

- **Produit** : nom, prix, date de péremption  
- **Facture** : date + propriétés calculées  
- **LigneFacture** : produit, quantité, sous-total  

---

## 🔗 Routes principales

| URL | Description |
|-----|------------|
| `/` | Redirection vers produits |
| `/produits/` | Liste produits |
| `/produits/nouveau/` | Création |
| `/produits/<id>/modifier/` | Modification |
| `/produits/<id>/supprimer/` | Suppression |
| `/factures/` | Liste factures |
| `/factures/nouvelle/` | Création |
| `/factures/<id>/` | Détail |

---

## 🔒 Sécurité

- Protection CSRF activée (Django par défaut)
- Token présent dans les formulaires POST

---

## 🧪 Tests

Lancer les tests :

```bash
cd app
python manage.py test
```

Tests métier implémentés dans `app/facturation/tests.py` :

- Vérification du calcul de `nombre_total_produits`
- Vérification du calcul de `total_a_payer`
- Vérification du comportement d une facture sans ligne (totaux à 0)
- Vérification qu un produit périmé est refusé dans une ligne de facture
- Vérification qu un produit non périmé est accepté
- Vérification de la recherche produits
- Vérification de la conservation du terme de recherche dans les liens de pagination

### Logs de tests (recommandé)

Pour afficher des logs explicites pendant l exécution des tests :

```bash
cd app
python manage.py test -v 2
```

Les logs commencent par `[TEST]` et détaillent :

- Le scénario en cours d exécution
- Les valeurs calculées
- Les valeurs attendues

---

## 📁 Structure du projet

```text
Test_Technique_Trustia/
├── Exercice_1.py
├── README_Trustia.md
└── app/
    ├── manage.py
    ├── requirements.txt
    ├── db.sqlite3
    ├── projet_trustia/
    └── facturation/
```

---

## 🚀 Améliorations possibles

- Étendre la couverture de tests (cas limites, erreurs de saisie, scénarios complets)
- Renforcer les validations métier
- Implémenter l’authentification
- Configurer un environnement de production
- Mettre en place une CI (lint + tests)
