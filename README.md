# 🏨 Hotel & Restaurant API

Web services REST basés sur le processus métier BPMN d'un hôtel et restaurant.

## 📋 Services

### 1. Service Réservations (`/reservations`)
Gère le cycle complet d'une réservation client :
- `POST /reservations/` — Créer une réservation (avec émission automatique de facture)
- `GET /reservations/` — Lister toutes les réservations
- `GET /reservations/{id}` — Détail d'une réservation
- `PUT /reservations/{id}/payer` — Encaisser le paiement
- `GET /reservations/factures/jour` — Tableau de bord comptable du jour

### 2. Service Ménage & Stock (`/menage`)
Gère le ménage des chambres et le stock des articles :
- `POST /menage/rapport` — Notifier le ménage d'une chambre (femme de ménage → réceptionniste)
- `GET /menage/chambres` — Lister toutes les chambres et leur statut
- `GET /menage/chambres/propres` — Chambres propres disponibles à la vente
- `GET /menage/stock` — Voir le stock des articles
- `PUT /menage/stock` — Réapprovisionner le stock

### 3. Service Restaurant (`/restaurant`)
Gère le menu et les commandes du restaurant :
- `GET /restaurant/menu` — Afficher le menu (diffusé sur site web et Facebook)
- `POST /restaurant/commandes` — Passer une commande
- `GET /restaurant/commandes` — Lister toutes les commandes
- `GET /restaurant/commandes/{id}` — Détail d'une commande

## 🚀 Installation et lancement

```bash
# Installer les dépendances
pip install -r requirements.txt

# Lancer le serveur
uvicorn main:app --reload
```

## 📖 Documentation interactive

Une fois le serveur lancé, ouvrez votre navigateur :
- Swagger UI : http://localhost:8000/docs
- ReDoc : http://localhost:8000/redoc

## 🏠 Catégories de chambres et tarifs

| Catégorie | Tarif / nuit |
|-----------|-------------|
| Standard | 50 000 MGA |
| Suite Senior | 120 000 MGA |
| Suite Prestige | 250 000 MGA |

## 📦 Articles par chambre (consommés par nuitée)
- Gel douche × 1
- Papier hygiénique × 1
- Pantoufle × 1
- Brosse à dent × 1
