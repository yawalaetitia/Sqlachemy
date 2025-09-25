# database.py
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker; 
from sqlalchemy.ext.declarative import declarative_base



# 1) Chaîne de connexion
# Remplacez le mot de passe par le vôtre

DATABASE_URL = "postgresql+psycopg2://fabien:fabien2@localhost:5432/ma_base"

# 2) Création de l'engine

Base = declarative_base()

engine = create_engine(
    DATABASE_URL,
    echo=False,           # True = affiche les requêtes SQL dans la console (optionnel)
    future=True
)
#Fabrique de sessions (pour l’ORM)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


#  Fonction utilitaire pour obtenir une session

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
