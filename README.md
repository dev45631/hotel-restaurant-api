# Hotel & Restaurant API — INFO_572
> Cours : SOA, Docker & Kubernetes
> Disponible sur:https://github.com/dev45631/hotel-restaurant-api

Web services RESTful pour la gestion d'un hôtel et restaurant, basés sur le workflow BPMN.

## Technologies
- **Python 3.11** + **FastAPI** + **Uvicorn**
- **Docker** — conteneurisation
- **Docker Compose** — orchestration locale
- **Kubernetes** — déploiement en production

---

## 🐳 Lancer avec Docker

### Option 1 — Docker Compose (recommandé pour le développement)
```bash
docker compose up --build
```
L'API sera disponible sur : http://localhost:8000/docs

### Option 2 — Docker seul
```bash
# Construire l'image
docker build -t hotel-api .

# Lancer le conteneur
docker run -p 8000:8000 hotel-api
```

---

## ☸️ Déployer avec Kubernetes

### Pré-requis : publier l'image sur Docker Hub
```bash
docker build -t dev45631/hotel-api:latest .
docker push dev45631/hotel-api:latest
```
> ⚠️ Remplacez `votre-username` dans `k8s/deployment.yaml` par votre vrai username Docker Hub.

### Déployer
```bash
kubectl apply -f k8s/deployment.yaml
kubectl apply -f k8s/service.yaml
```

### Vérifier que tout tourne
```bash
kubectl get pods
kubectl get services
```

### (Local avec minikube)
```bash
minikube service hotel-api-service
```

---

## 🚀 Sans Docker (installation classique)
```bash
pip install -r requirements.txt
uvicorn main:app --reload
```

---

## Web Services

### 1. `/reservations` — Réservations
| Méthode | Route | Description |
|---------|-------|-------------|
| POST | `/reservations/` | Créer une réservation + facture auto |
| GET | `/reservations/` | Lister toutes les réservations |
| GET | `/reservations/factures/jour` | Tableau de bord comptable |
| GET | `/reservations/{id}` | Détail d'une réservation |
| PUT | `/reservations/{id}/payer` | Encaisser la facture |
| PUT | `/reservations/{id}/annuler` | Annuler une réservation |

**Tarifs (MGA/nuit) :** Standard 50 000 · Suite Senior 120 000 · Suite Prestige 250 000

### 2. `/menage` — Ménage & Stock
| Méthode | Route | Description |
|---------|-------|-------------|
| POST | `/menage/rapport` | Notifier le ménage d'une chambre |
| GET | `/menage/chambres` | Statut de toutes les chambres |
| GET | `/menage/chambres/propres` | Chambres disponibles à la vente |
| PUT | `/menage/chambres/{num}/statut` | Mettre à jour le statut |
| GET | `/menage/stock` | Voir le stock des articles |
| PUT | `/menage/stock` | Réapprovisionner le stock |

### 3. `/restaurant` — Restaurant
| Méthode | Route | Description |
|---------|-------|-------------|
| GET | `/restaurant/menu` | Voir le menu |
| GET | `/restaurant/menu/{id}` | Détail d'un plat |
| POST | `/restaurant/commandes` | Passer une commande |
| GET | `/restaurant/commandes` | Lister les commandes |
| GET | `/restaurant/commandes/{id}` | Détail d'une commande |

---
