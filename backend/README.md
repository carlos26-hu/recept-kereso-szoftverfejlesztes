# Recept Kezelő API (Backend)

Ez egy FastAPI és SQLAlchemy alapú, backend alkalmazás, amely recepteket és azok összetevőit kezeli. Az adatok tárolására egy lokális SQLite adatbázist (`recipes.db`) használ. 

Az alkalmazás az első indításkor automatikusan létrehozza az adatbázist, és feltölti 10 darab minta recepttel a könnyebb tesztelés érdekében.

## Funkciók (Végpontok)

Az API az alábbi funkciókat biztosítja:
* **Összes recept lekérése:** `/recipes`
* **Recept keresése azonosító (ID) alapján:** `/recipes/{id}`
* **Receptek szűrése összetevő neve alapján:** `/recipes/search/ingredient?name={szöveg}`

## Előfeltételek

* **Python 3.9** vagy újabb verzió telepítve.

## Telepítés és Beállítás

1. **A projekt mappájának megnyitása:**
   Nyisd meg a terminált (vagy parancssort) a projekt backend mappájában, ahol a `main.py` és a `database.py` fájlok találhatók.

2. **Virtuális környezet létrehozása és aktiválása (Ajánlott):**
   * Windows rendszeren:
     ```bash
     python -m venv venv
     venv\Scripts\activate
     ```
   * macOS / Linux rendszeren:
     ```bash
     python3 -m venv venv
     source venv/bin/activate
     ```

3. **Szükséges csomagok telepítése:**
   Futtasd az alábbi parancsot a függőségek telepítéséhez:
   ```bash
   pip install fastapi uvicorn sqlalchemy pydantic

## Hasznalat:

   A fejlesztői szerver indításához futtasd a következő parancsot a terminálban

uvicorn main:app --reload


Sikeres indítás esetén az adatbázis (recipes.db) automatikusan létrejön a mappában.

A tesztfelület a http://127.0.0.1:8000/docs cimen,
a receptek lekérése a http://127.0.0.1:8000/recipes cimen elérhető.