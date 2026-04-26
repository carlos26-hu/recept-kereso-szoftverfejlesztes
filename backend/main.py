from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from database import SessionLocal, DBRecipe, DBIngredient
from typing import List
from pydantic import BaseModel

app = FastAPI(title="Recipe API")

# ==========================================
# PYDANTIC MODELLEK (DTO-k)
# ==========================================
class IngredientSchema(BaseModel):
    name: str
    amount: str
    unit: str

    class Config:
        from_attributes = True

class RecipeSchema(BaseModel):
    id: int
    title: str
    instructions: str
    ingredients: List[IngredientSchema]

    class Config:
        from_attributes = True

# ==========================================
# ADATBÁZIS FÜGGŐSÉG (Dependency)
# ==========================================
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# ==========================================
# API VÉGPONTOK
# ==========================================

@app.get("/recipes", response_model=List[RecipeSchema])
def get_all_recipes(db: Session = Depends(get_db)):
    """Visszaadja az összes receptet."""
    return db.query(DBRecipe).all()


@app.get("/recipes/{recipe_id}", response_model=RecipeSchema)
def get_recipe_by_id(recipe_id: int, db: Session = Depends(get_db)):
    """Keresés recept azonosító (ID) alapján."""
    recipe = db.query(DBRecipe).filter(DBRecipe.id == recipe_id).first()
    if not recipe:
        raise HTTPException(status_code=404, detail="A recept nem található")
    return recipe


@app.get("/recipes/search/ingredient", response_model=List[RecipeSchema])
def search_by_ingredient(name: str, db: Session = Depends(get_db)):
    """Keresés összetevő neve alapján (részleges egyezés is)."""
    recipes = db.query(DBRecipe).join(DBIngredient).filter(
        DBIngredient.name.ilike(f"%{name}%")
    ).all()
    
    if not recipes:
        raise HTTPException(status_code=404, detail="Nem található ilyen összetevőt tartalmazó recept")
        
    return recipes