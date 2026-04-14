from fastapi import APIRouter, HTTPException
from models.schemas import ReservationCreate, Reservation, Facture, CategorieChombre, StatutReservation
from datetime import date

router = APIRouter()

# Base de données simulée en mémoire
reservations_db: dict[int, Reservation] = {}
factures_db: dict[int, Facture] = {}
counter = {"reservation": 1, "facture": 1}

# Tarifs par catégorie
TARIFS = {
    CategorieChombre.standard: 50000,       # MGA
    CategorieChombre.suite_senior: 120000,
    CategorieChombre.suite_prestige: 250000,
}

# Chambres disponibles simulées
CHAMBRES_DISPONIBLES = {
    CategorieChombre.standard: [101, 102, 103],
    CategorieChombre.suite_senior: [201, 202],
    CategorieChombre.suite_prestige: [301],
}


@router.post("/", response_model=Reservation, summary="Créer une réservation")
def creer_reservation(data: ReservationCreate):
    """
    Le client réserve une chambre via le site web.
    Nécessite une pièce d'identité. Une facture est automatiquement émise.
    """
    chambres = CHAMBRES_DISPONIBLES.get(data.categorie_chambre, [])
    if not chambres:
        raise HTTPException(status_code=400, detail="Aucune chambre disponible dans cette catégorie")

    nuits = (data.date_depart - data.date_arrivee).days
    if nuits <= 0:
        raise HTTPException(status_code=400, detail="La date de départ doit être après la date d'arrivée")

    montant = TARIFS[data.categorie_chambre] * nuits
    numero_chambre = chambres[0]

    reservation = Reservation(
        id=counter["reservation"],
        numero_chambre=numero_chambre,
        montant_total=montant,
        statut=StatutReservation.confirmee,
        **data.dict()
    )
    reservations_db[counter["reservation"]] = reservation

    # Émission automatique de la facture
    facture = Facture(
        reservation_id=counter["reservation"],
        client_nom=f"{data.client_prenom} {data.client_nom}",
        montant=montant,
        date_emission=date.today(),
        payee=False
    )
    factures_db[counter["facture"]] = facture
    counter["reservation"] += 1
    counter["facture"] += 1

    return reservation


@router.get("/", summary="Lister toutes les réservations")
def lister_reservations():
    return list(reservations_db.values())


@router.get("/{reservation_id}", response_model=Reservation, summary="Détail d'une réservation")
def get_reservation(reservation_id: int):
    if reservation_id not in reservations_db:
        raise HTTPException(status_code=404, detail="Réservation introuvable")
    return reservations_db[reservation_id]


@router.put("/{reservation_id}/payer", summary="Encaisser le montant de la facture")
def payer_facture(reservation_id: int):
    """
    Encaissement du montant indiqué dans la facture par le réceptionniste.
    """
    facture = next((f for f in factures_db.values() if f.reservation_id == reservation_id), None)
    if not facture:
        raise HTTPException(status_code=404, detail="Facture introuvable")
    if facture.payee:
        raise HTTPException(status_code=400, detail="Facture déjà payée")
    facture.payee = True
    return {"message": "Paiement enregistré", "montant": facture.montant}


@router.get("/factures/jour", summary="Tableau de bord comptable du jour")
def tableau_de_bord():
    """
    Le comptable génère le tableau de bord avec le total des factures du jour.
    """
    aujourd_hui = date.today()
    factures_jour = [f for f in factures_db.values() if f.date_emission == aujourd_hui]
    total = sum(f.montant for f in factures_jour)
    return {
        "date": aujourd_hui,
        "nombre_reservations": len(factures_jour),
        "total_recettes": total,
        "factures": factures_jour
    }
