# Hotel & Restaurant API — INFO_572

Web services RESTful pour la gestion d'un hôtel et restaurant, basés sur le workflow BPMN du cours SOA & Microservices.

## Technologies

- **Python 3.10+**
- **FastAPI** — framework web
- **Pydantic** — validation des données
- **Uvicorn** — serveur ASGI

## Installation

```bash
pip install -r requirements.txt
```

## Lancer le serveur

```bash
uvicorn main:app --reload
```

Documentation interactive disponible sur : `http://localhost:8000/docs`

---

## Web Services

### 1. `/reservations` — Gestion des réservations

| Méthode | Route | Description |
|---------|-------|-------------|
| POST | `/reservations/` | Créer une réservation (avec émission auto de facture) |
| GET | `/reservations/` | Lister toutes les réservations |
| GET | `/reservations/factures/jour` | Tableau de bord comptable du jour |
| GET | `/reservations/{id}` | Détail d'une réservation |
| PUT | `/reservations/{id}/payer` | Encaisser la facture |
| PUT | `/reservations/{id}/annuler` | Annuler une réservation |

**Catégories de chambres et tarifs (MGA/nuit) :**
- Standard : 50 000 MGA
- Suite Senior : 120 000 MGA
- Suite Prestige : 250 000 MGA

---

### 2. `/menage` — Ménage & Stock

| Méthode | Route | Description |
|---------|-------|-------------|
| POST | `/menage/rapport` | Femme de ménage notifie après ménage d'une chambre |
| GET | `/menage/chambres` | Lister toutes les chambres et leur statut |
| GET | `/menage/chambres/propres` | Chambres propres disponibles à la vente |
| PUT | `/menage/chambres/{num}/statut` | Mettre à jour le statut d'une chambre |
| GET | `/menage/stock` | Voir le stock des articles |
| PUT | `/menage/stock` | Réapprovisionner le stock |

**Articles consommés par chambre par nuitée :**
- 1 gel douche, 1 papier hygiénique, 1 pantoufle, 1 brosse à dent

---

### 3. `/restaurant` — Restaurant

| Méthode | Route | Description |
|---------|-------|-------------|
| GET | `/restaurant/menu` | Voir le menu (diffusé sur site web et Facebook) |
| GET | `/restaurant/menu/{id}` | Détail d'un plat |
| POST | `/restaurant/commandes` | Passer une commande |
| GET | `/restaurant/commandes` | Lister toutes les commandes |
| GET | `/restaurant/commandes/{id}` | Détail d'une commande |

---

## Auteur

**dev45631** — jean.odilon.randrianarisoa@esti.mg  
Cours : SOA & Microservices — INFO_572
