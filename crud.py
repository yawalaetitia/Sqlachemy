from database import SessionLocal
from models import User
from sqlalchemy import select, update, delete

#Creation d'utilisateur
def create_user(username: str, email: str, password: str, genre: str, poste: str):
    db = SessionLocal()
    try:
        new_user = User(
            username=username,
            email=email,
            password=password,
            genre=genre,
            poste=poste
        )
        db.add(new_user)       # Prépare l’insertion
        db.commit()            # Exécute l’INSERT dans PostgreSQL
        db.refresh(new_user)   # Recharge l’objet pour récupérer l’id auto
        return new_user
    finally:
        db.close()

#Afficher les utilisateur

def read_one_user(user_id: int) -> User| None:
    db = SessionLocal()
    try:
        result = db.execute(select(User).where(User.id==user_id))
        return result.scalars().one()
    finally:
        db.close()
        


def read_all_users() -> list[User]:
    db = SessionLocal()
    try:
        result = db.execute(select(User))
        users = result.scalars().all()  # scalars() récupère les objets User
        return users
    finally:
        db.close()


# Mise à jour

def update_user(user_id:int, **changes):
    db = SessionLocal()
    try:
        requet= update(User).where(User.id == user_id).values(**changes)
        result = db.execute(requet)
        db.commit()
        return result.rowcount
    finally:
        db.close()

# Suppression d'un ou plusieur utilisateur(s)

def delete_user_if_exist(user_id:int) -> bool :
    db = SessionLocal()
    try:
#Verifier l'existence de l'utilisateur        
        check_stmt = select(User).where(User.id==user_id)
        exist = db.execute(check_stmt).first()
        if not exist:
            return False
#Supprimer l'utilisateur

        requet= delete(User).where(User.id == user_id)
        result = db.execute(requet)
        db.commit()

        return result.rowcount
    finally:
        db.close()

        
