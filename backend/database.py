from sqlalchemy import create_engine, Column, Integer, String, ForeignKey
from sqlalchemy.orm import sessionmaker, relationship
from sqlalchemy.ext.declarative import declarative_base

SQLALCHEMY_DATABASE_URL = "sqlite:///./recipes.db"

engine = create_engine(SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False})
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

class DBRecipe(Base):
    __tablename__ = "recipes"
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, index=True)
    instructions = Column(String)
    ingredients = relationship("DBIngredient", back_populates="recipe", cascade="all, delete-orphan")

class DBIngredient(Base):
    __tablename__ = "ingredients"
    id = Column(Integer, primary_key=True, index=True)
    recipe_id = Column(Integer, ForeignKey("recipes.id"))
    name = Column(String, index=True)
    amount = Column(String)
    unit = Column(String)
    recipe = relationship("DBRecipe", back_populates="ingredients")

def init_db():
    # Táblák létrehozása (ha még nem léteznek)
    Base.metadata.create_all(bind=engine)
    
    db = SessionLocal()
    try:
        # Ellenőrizzük, hogy van-e már adat. Ha van, nem töltjük be újra a tesztadatokat.
        if db.query(DBRecipe).first():
            return

        # 10 tesztrecept listája
       # 10 tesztrecept listája teljes leírásokkal
        recipes_data = [
            {
                "title": "Gulyásleves", 
                "inst": "A finomra vágott vöröshagymát a zsiradékon üvegesre pirítjuk. Hozzáadjuk a kockára vágott marhahúst, és fehéredésig pirítjuk. Lehúzzuk a tűzről, megszórjuk a pirospaprikával, elkeverjük, majd felöntjük egy kevés vízzel. Beletesszük a köményt, a zúzott fokhagymát, a felkockázott paradicsomot és paprikát, majd fedő alatt, a vizet pótolva majdnem puhára pároljuk a húst. Ekkor felöntjük a kívánt mennyiségű vízzel, hozzáadjuk a felkarikázott répákat, a zellert és a kockázott krumplit. Sózzuk, borsozzuk, és addig főzzük, amíg minden zöldség és a hús is teljesen puha nem lesz.", 
                "ing": [
                    ("Marhalábszár", "600", "g"), 
                    ("Burgonya", "400", "g"), 
                    ("Vöröshagyma", "2", "db"),
                    ("Sárgarépa", "2", "db"),
                    ("Fehérrépa", "1", "db"),
                    ("Fűszerpaprika", "2", "evőkanál"),
                    ("Sertészsír", "2", "evőkanál")
                ]
            },
            {
                "title": "Klasszikus Palacsinta", 
                "inst": "A lisztet egy nagy tálba szitáljuk, hozzáadjuk a sót és a cukrot. A tojásokat enyhén felverjük, majd a tejjel együtt a liszthez öntjük. Kézi habverővel simára, csomómentesre keverjük. Fokozatosan, keverés mellett hozzáadjuk a szénsavas ásványvizet, amíg tejszín sűrűségű folyadékot nem kapunk. Végül belekeverjük az olajat is. A tésztát legalább 30 percig hűtőben pihentetjük. Egy palacsintasütőt felhevítünk, vékonyan kiolajozzuk, és merőkanállal annyi tésztát öntünk bele, hogy körbefolyatva vékonyan bevonja az alját. 1-2 perc alatt aranybarnára sütjük, majd megfordítjuk, és a másik oldalát is megsütjük kb. fél perc alatt.", 
                "ing": [
                    ("Finomliszt", "200", "g"), 
                    ("Tej", "300", "ml"), 
                    ("Szénsavas ásványvíz", "200", "ml"),
                    ("Tojás", "2", "db"),
                    ("Olaj", "3", "evőkanál"),
                    ("Só", "1", "csipet")
                ]
            },
            {
                "title": "Sertéspörkölt", 
                "inst": "A vöröshagymát nagyon apróra vágjuk, és a zsíron lassú tűzön üvegesre, puhára pároljuk. Rárakjuk a megtisztított, nagyjából 2x2 cm-es kockákra vágott sertéshúst. Nagyobb lángon, folyamatosan kevergetve addig pirítjuk, amíg a hús minden oldala kifehéredik. A tűzről lehúzva megszórjuk a pirospaprikával, gyorsan elkeverjük, hogy a paprika ne égjen meg, és azonnal felöntjük annyi vízzel, ami éppen csak ellepi. Visszatesszük a tűzre, hozzáadjuk a sót, köményt, a feldarabolt TV paprikát és paradicsomot. Lefedve, lassú tűzön főzzük, az elpárolgó vizet mindig csak egy kevés forró vízzel pótolva, amíg a hús omlósan puha nem lesz, és sűrű, ragacsos szaftja nem képződik.", 
                "ing": [
                    ("Sertéscomb vagy lapocka", "800", "g"), 
                    ("Vöröshagyma", "3", "db"), 
                    ("Sertészsír", "2", "evőkanál"),
                    ("Fűszerpaprika", "2", "evőkanál"),
                    ("TV paprika", "1", "db"),
                    ("Paradicsom", "1", "db")
                ]
            },
            {
                "title": "Tökéletes Rántotta", 
                "inst": "A tojásokat egy tálba ütjük, sózzuk, borsozzuk, és egy villával enyhén felverjük (nem kell túlságosan habosra, csak hogy a sárgája és a fehérje elkeveredjen). Egy tapadásmentes serpenyőben, közepes lángon felolvasztjuk a vajat. Amikor a vaj habzani kezd, ráöntjük a tojást. Hagyjuk pár másodpercig az alját megkötni, majd egy spatulával a serpenyő szélétől a közepe felé toljuk a megkötött részeket, engedve, hogy a folyékony tojás a helyére folyjon. Ezt a finom kevergetést addig folytatjuk, amíg a tojás nagy része megsül, de még krémes, csillogó, szaftos marad. Azonnal lehúzzuk a tűzről (a serpenyő hőjétől még tovább sül egy picit), és friss kenyérrel tálaljuk.", 
                "ing": [
                    ("Tojás", "4", "db"), 
                    ("Vaj", "20", "g"),
                    ("Só", "1", "csipet"),
                    ("Fekete bors", "1", "csipet")
                ]
            },
            {
                "title": "Bolognai Ragú Spagettivel", 
                "inst": "Az apróra vágott hagymát, a lereszelt sárgarépát és a finomra vágott zellert olívaolajon megdinszteljük (sofritto alap). Amikor a zöldségek megpuhultak, hozzáadjuk a darált húst, és magasabb lángon fehéredésig, enyhén barnulásig pirítjuk. Fűszerezzük sóval, borssal, oregánóval és a zúzott fokhagymával. Felöntjük a vörösborral, megvárjuk, amíg az alkohol elpárolog. Ekkor ráöntjük a passzírozott paradicsomot. Amint felforr, takarékra vesszük a lángot, lefedjük, és legalább 2 (de inkább 3) órán keresztül gyöngyöztetve főzzük, időnként megkeverve. Közben a spagettit bő, sós vízben al dente (fogkemény) állagúra főzzük. A leszűrt tésztát a raguval összeforgatva, frissen reszelt parmezánnal tálaljuk.", 
                "ing": [
                    ("Darált marhahús", "500", "g"), 
                    ("Spagetti tészta", "400", "g"), 
                    ("Passzírozott paradicsom (Passata)", "700", "ml"),
                    ("Sárgarépa", "1", "db"),
                    ("Zeller", "1", "kisebb darab"),
                    ("Vöröshagyma", "1", "db")
                ]
            },
            {
                "title": "Cézár Saláta Csirkemellel", 
                "inst": "A csirkemellet sózzuk, borsozzuk, és egy serpenyőben kevés olívaolajon mindkét oldalát aranybarnára sütjük, majd felszeleteljük. A krutonhoz a szikkadt kenyeret felkockázzuk, összeforgatjuk fokhagymás olajjal, és sütőben megpirítjuk. Az öntethez a tojássárgáját, a zúzott fokhagymát, a szardellapasztát (vagy aprított szardellafilét), a mustárt és a citromlevet egy tálban elkeverjük, majd folyamatos keverés mellett, vékony sugárban csurgatva hozzáadjuk az olívaolajat, amíg majonéz sűrűségű emulziót nem kapunk. Végül belekeverjük a reszelt parmezánt. A megmosott, megszárított és darabokra tépkedett római salátát egy nagy tálban alaposan összeforgatjuk az öntettel. Tetejére halmozzuk a csirkecsíkokat, a krutont, és parmezánforgácsokkal díszítjük.", 
                "ing": [
                    ("Római saláta", "2", "fej"), 
                    ("Csirkemell filé", "300", "g"), 
                    ("Parmezán sajt", "80", "g"),
                    ("Kruton (pirított kenyérkocka)", "100", "g"),
                    ("Tojássárgája", "2", "db"),
                    ("Olívaolaj", "100", "ml")
                ]
            },
        ]
        # Tesztadatok betöltése
        for r in recipes_data:
            new_recipe = DBRecipe(title=r["title"], instructions=r["inst"])
            for i_name, i_amt, i_unit in r["ing"]:
                new_recipe.ingredients.append(DBIngredient(name=i_name, amount=i_amt, unit=i_unit))
            db.add(new_recipe)
        
        db.commit()
    finally:
        db.close()

# Ez a sor gondoskodik róla, hogy az adatbázis és a tesztadatok
# automatikusan inicializálódjanak, amikor a fájlt a main.py beimportálja.
init_db()