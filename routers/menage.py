from fastapi import APIRouter, HTTPException
from models.schemas import RapportMenage, ChambreStatut, StockArticles, StatutChambre, CategorieChombre

router = APIRouter()

# Stock simulé en mémoire
stock_db: StockArticles = StockArticles(
    gel_douche=50,
    papier_hygienique=50,
    pantoufle=50,
    brosse_dent=50
)

# Statut des chambres
chambres_db: dict[int, ChambreStatut] = {
    101: ChambreStatut(numero_chambre=101, statut=StatutChambre.propre, categorie=CategorieChombre.standard),
    102: ChambreStatut(numero_chambre=102, statut=StatutChambre.propre, categorie=CategorieChombre.standard),
    103: ChambreStatut(numero_chambre=103, statut=StatutChambre.sale, categorie=CategorieChombre.standard),
    201: ChambreStatut(numero_chambre=201, statut=StatutChambre.propre, categorie=CategorieChombre.suite_senior),
    202: ChambreStatut(numero_chambre=202, statut=StatutChambre.sale, categorie=CategorieChombre.suite_senior),
    301: ChambreStatut(numero_chambre=301, statut=StatutChambre.propre, categorie=CategorieChombre.suite_prestige),
}

# Articles consommés par chambre par nuitée
ARTICLES_PAR_CHAMBRE = {
    "gel_douche": 1,
    "papier_hygienique": 1,
    "pantoufle": 1,
    "brosse_dent": 1
}


@router.post("/rapport", summary="Notifier le ménage d'une chambre")
def notifier_menage(rapport: RapportMenage):
    """
    La femme de ménage notifie la réceptionniste après chaque ménage effectué.
    Les articles sont remplacés et la chambre devient propre.
    """
    if rapport.numero_chambre not in chambres_db:
        raise HTTPException(status_code=404, detail="Chambre introuvable")

    chambre = chambres_db[rapport.numero_chambre]

    if rapport.articles_remplaces:
        # Vérifier le stock avant remplacement
        if stock_db.gel_douche < 1 or stock_db.papier_hygienique < 1 \
                or stock_db.pantoufle < 1 or stock_db.brosse_dent < 1:
            raise HTTPException(status_code=400, detail="Stock insuffisant pour remplacer les articles")

        # Déduire du stock
        stock_db.gel_douche -= 1
        stock_db.papier_hygienique -= 1
        stock_db.pantoufle -= 1
        stock_db.brosse_dent -= 1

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


@router.get("/stock", summary="Voir le stock des articles")
def voir_stock():
    return stock_db


@router.put("/stock", summary="Réapprovisionner le stock")
def reapprovisionner(nouveau_stock: StockArticles):
    """
    Le comptable vérifie et réapprovisionne les articles en stock.
    """
    stock_db.gel_douche = nouveau_stock.gel_douche
    stock_db.papier_hygienique = nouveau_stock.papier_hygienique
    stock_db.pantoufle = nouveau_stock.pantoufle
    stock_db.brosse_dent = nouveau_stock.brosse_dent
    return {"message": "Stock mis à jour", "stock": stock_db}
