from fastapi import FastAPI
from routers import reservations, menage, restaurant

app = FastAPI(
    title="Hotel & Restaurant API",
    description="Web services pour la gestion d'un hôtel et restaurant - INFO_572",
    version="1.0.0"
)

app.include_router(reservations.router, prefix="/reservations", tags=["Réservations"])
app.include_router(menage.router, prefix="/menage", tags=["Ménage & Stock"])
app.include_router(restaurant.router, prefix="/restaurant", tags=["Restaurant"])

@app.get("/")
def root():
    return {"message": "Bienvenue sur l'API Hotel & Restaurant - INFO_572"}
