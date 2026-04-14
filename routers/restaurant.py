from fastapi import APIRouter, HTTPException
from models.schemas import CommandeCreate, Commande, ItemMenu

router = APIRouter()

# Menu simulé
menu_db: dict[int, ItemMenu] = {
    1: ItemMenu(nom="Romazava", description="Plat traditionnel malgache", prix=15000),
    2: ItemMenu(nom="Ravitoto", description="Feuilles de manioc au porc", prix=12000),
    3: ItemMenu(nom="Vary amin'anana", description="Riz aux brèdes", prix=8000),
    4: ItemMenu(nom="Mofo gasy", description="Galettes malgaches", prix=3000),
    5: ItemMenu(nom="Lasopy", description="Soupe de légumes", prix=5000),
}

commandes_db: dict[int, Commande] = {}
counter = {"commande": 1}


@router.get("/menu", summary="Afficher le menu du restaurant")
def voir_menu():
    """
    Le menu est diffusé sur le site web et la page Facebook.
    """
    return list(menu_db.values())


@router.post("/commandes", response_model=Commande, summary="Passer une commande")
def passer_commande(data: CommandeCreate):
    """
    Le client commande depuis le restaurant.
    Si reservation_id est fourni, la facture est additionnée avec la chambre.
    """
    # Calculer le montant total
    montant = 0
    for item_nom in data.items:
        item = next((m for m in menu_db.values() if m.nom == item_nom), None)
        if not item:
            raise HTTPException(status_code=404, detail=f"Plat '{item_nom}' introuvable dans le menu")
        montant += item.prix

    transfert = data.reservation_id is not None

    commande = Commande(
        id=counter["commande"],
        montant_total=montant,
        transfert_chambre=transfert,
        **data.dict()
    )
    commandes_db[counter["commande"]] = commande
    counter["commande"] += 1

    return commande


@router.get("/commandes", summary="Lister toutes les commandes")
def lister_commandes():
    return list(commandes_db.values())


@router.get("/commandes/{commande_id}", summary="Détail d'une commande")
def get_commande(commande_id: int):
    if commande_id not in commandes_db:
        raise HTTPException(status_code=404, detail="Commande introuvable")
    return commandes_db[commande_id]
