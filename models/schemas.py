from pydantic import BaseModel
from typing import Optional, List
from enum import Enum
from datetime import date


# ─── RESERVATIONS ────────────────────────────────────────────────────────────

class CategorieChambre(str, Enum):
    standard = "Standard"
    suite_senior = "Suite Senior"
    suite_prestige = "Suite Prestige"

class StatutReservation(str, Enum):
    en_attente = "En attente"
    confirmee = "Confirmée"
    annulee = "Annulée"

class ReservationCreate(BaseModel):
    client_nom: str
    client_prenom: str
    piece_identite: str
    categorie_chambre: CategorieChambre
    date_arrivee: date
    date_depart: date

class Reservation(ReservationCreate):
    id: int
    numero_chambre: int
    montant_total: float
    statut: StatutReservation = StatutReservation.en_attente

class Facture(BaseModel):
    reservation_id: int
    client_nom: str
    montant: float
    date_emission: date
    payee: bool = False


# ─── MENAGE & STOCK ──────────────────────────────────────────────────────────

class StatutChambre(str, Enum):
    propre = "Propre"
    sale = "Sale"
    en_cours = "En cours de nettoyage"

class RapportMenage(BaseModel):
    numero_chambre: int
    femme_menage: str
    articles_remplaces: bool = True

class ChambreStatut(BaseModel):
    numero_chambre: int
    statut: StatutChambre
    categorie: CategorieChambre

class StockArticles(BaseModel):
    gel_douche: int
    papier_hygienique: int
    pantoufle: int
    brosse_dent: int


# ─── RESTAURANT ──────────────────────────────────────────────────────────────

class ItemMenu(BaseModel):
    nom: str
    description: str
    prix: float

class CommandeCreate(BaseModel):
    client_nom: str
    items: List[str]
    reservation_id: Optional[int] = None  # Si addition avec chambre

class Commande(CommandeCreate):
    id: int
    montant_total: float
    transfert_chambre: bool = False
