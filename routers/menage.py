from fastapi import APIRouter, HTTPException
from models.schemas import RapportMenage, ChambreStatut, StockArticles, StatutChambre, CategorieChambre

router = APIRouter()

# Stock simulé en mémoire
stock_db: StockArticles = StockArticles(
    gel_douche=50,
    papier_hygienique=50,
    pantoufle=50,
    brosse_dent=50
)

# Statut initial des chambres
chambres_db: dict[int, ChambreStatut] = {
    101: ChambreStatut(numero_chambre=101, statut=StatutChambre.propre,   categorie=CategorieChambre.standard),
    102: ChambreStatut(numero_chambre=102, statut=StatutChambre.propre,   categorie=CategorieChambre.standard),
    103: ChambreStatut(numero_chambre=103, statut=StatutChambre.sale,     categorie=CategorieChambre.standard),
    201: ChambreStatut(numero_chambre=201, statut=StatutChambre.propre,   categorie=CategorieChambre.suite_senior),
    202: ChambreStatut(numero_chambre=202, statut=StatutChambre.sale,     categorie=CategorieChambre.suite_senior),
    301: ChambreStatut(numero_chambre=301, statut=StatutChambre.propre,   categorie=CategorieChambre.suite_prestige),
}

# Articles consommés par chambre par nuitée (selon le cahier des charges)
ARTICLES_PAR_CHAMBRE = {
    "gel_douche": 1,
    "papier_hygienique": 1,
    "pantoufle": 1,
    "brosse_dent": 1
}


@router.post("/rapport", summary="Notifier le ménage d'une chambre")
def notifier_menage(rapport: RapportMenage):
    """
    La femme de ménage notifie la réceptionniste après chaque ménage effectué par chambre.
    Les articles sont remplacés et la chambre devient propre.
    Seules les chambres propres sont vendues par l'hôtel.
    """
    if rapport.numero_chambre not in chambres_db:
        raise HTTPException(status_code=404, detail="Chambre introuvable")

    chambre = chambres_db[rapport.numero_chambre]

    if rapport.articles_remplaces:
        # Vérifier le stock avant remplacement
        if (stock_db.gel_douche < 1 or stock_db.papier_hygienique < 1
                or stock_db.pantoufle < 1 or stock_db.brosse_dent < 1):
            raise HTTPException(
                status_code=400,
                detail="Stock insuffisant pour remplacer les articles. Réapprovisionnement nécessaire."
            )

        # Déduire du stock
        stock_db.gel_douche -= ARTICLES_PAR_CHAMBRE["gel_douche"]
        stock_db.papier_hygienique -= ARTICLES_PAR_CHAMBRE["papier_hygienique"]
        stock_db.pantoufle -= ARTICLES_PAR_CHAMBRE["pantoufle"]
        stock_db.brosse_dent -= ARTICLES_PAR_CHAMBRE["brosse_dent"]

        chambre.statut = StatutChambre.propre

    return {
        "message": f"Ménage chambre {rapport.numero_chambre} enregistré",
        "femme_menage": rapport.femme_menage,
        "statut_chambre": chambre.statut,
        "stock_restant": stock_db
    }


@router.get("/chambres", summary="Lister toutes les chambres et leur statut")
def lister_chambres():
    return list(chambres_db.values())


@router.get("/chambres/propres", summary="Lister les chambres propres disponibles à la vente")
def chambres_propres():
    """
    Seules les chambres propres sont vendues par l'hôtel.
    """
    propres = [c for c in chambres_db.values() if c.statut == StatutChambre.propre]
    return {"chambres_propres": propres, "nombre": len(propres)}


@router.put("/chambres/{numero}/statut", summary="Mettre à jour le statut d'une chambre")
def maj_statut_chambre(numero: int, statut: StatutChambre):
    if numero not in chambres_db:
        raise HTTPException(status_code=404, detail="Chambre introuvable")
    chambres_db[numero].statut = statut
    return {"message": f"Chambre {numero} → {statut}", "chambre": chambres_db[numero]}


@router.get("/stock", summary="Voir le stock des articles")
def voir_stock():
    """
    Le comptable vérifie les restes des articles en stock pour les chambres.
    """
    return stock_db


@router.put("/stock", summary="Réapprovisionner le stock")
def reapprovisionner(nouveau_stock: StockArticles):
    """
    Le comptable réapprovisionne les articles en stock après vérification.
    """
    stock_db.gel_douche = nouveau_stock.gel_douche
    stock_db.papier_hygienique = nouveau_stock.papier_hygienique
    stock_db.pantoufle = nouveau_stock.pantoufle
    stock_db.brosse_dent = nouveau_stock.brosse_dent
    return {"message": "Stock mis à jour avec succès", "stock": stock_db}
