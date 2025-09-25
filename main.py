from database import engine
from sqlalchemy import text
from database import SessionLocal
import crud


# Exécuter une requête simple
with engine.connect() as conn:
    result = conn.execute(text("SELECT NOW()"))
    print(result.scalar())  # affiche la date/heure du serveur

print("BIENVENUE DANS MON PROGRAMME")

while True:  
    print(""" 
    ================================
    0- Quitter
    1- Afficher la liste des utilisateurs
    2- Créer un nouvel utilisateur
    3- Rechercher un utilisateur par son ID
    4- Supprimer un utilisateur
    5- Modifier un utilisateur
    ================================
    """)

    choix = input("Entrez le numéro de votre choix: ").strip()

    if choix == "0":
        print("Au revoir !")
        break

    elif choix == "1":
        users = crud.read_all_users()
        if not users:
            print("Aucun utilisateur trouvé.")
        else:
            for i in users:
                print(
                    f"Id:{i.id}, Username:{i.username}, Email:{i.email}, "
                    f"Password:{i.password}, Genre:{i.genre}, Post:{i.poste}"
                )

    elif choix == "2":
        print("Création d'un nouvel utilisateur")
        username = input("Nom d'utilisateur: ")
        email    = input("Email: ")
        password = input("Password: ")
        genre    = input("Genre: ")
        poste    = input("Poste: ")
        new_user = crud.create_user(username, email, password, genre, poste)
        print("Créé :", new_user.id, new_user.username)

    elif choix == "3":
        user_id = int(input("ID: "))
        u = crud.read_one_user(user_id)
        if u:
            print(u.id, u.username, u.email, u.password, u.genre, u.poste)
        else:
            print("Utilisateur introuvable")

    elif choix == "4":
        user_id = int(input("ID à supprimer: "))
        if crud.delete_user_if_exist(user_id):
            print("Utilisateur supprimé")
        else:
            print("Utilisateur introuvable")

    elif choix == "5":
        user_id = int(input("ID à modifier: "))
        new_username = input("Nouveau nom : ")
        new_email    = input("Nouvel email: ")
        new_poste    = input("Nouveau poste: ")
        new_genre    = input("Nouveau genre: ")

        data = {}
        if new_genre:   data["genre"]    = new_genre
        if new_email:   data["email"]    = new_email
        if new_poste:   data["poste"]    = new_poste
        if new_username:data["username"] = new_username

        if crud.update_user(user_id, **data):
            print("Mise à jour réussie.")
        else:
            print("Utilisateur introuvable.")

    else:
        print("Choix invalide.")


    



# #Execution du CRUD

# #Créer un utilisateur

# user = crud.create_user("laereite", "laetrete@gmail.com", "1234", "femme", "devr")
# print("Nouvel utilisateur créé :", user.id, user.username)

# #Afficher un ou tous les utilisateur(s)

# users = crud.read_one_user(11)
# print(users)

# users = crud.read_one_user(5)
# print(users)
# print(users.username, users.email)

# #Mise à jour
# user = crud.update_user(5, username="alice", poste="DG")
# print("Utilisateur mis à jour")

# if crud.delete_user_if_exist(5):
#     print("utilisateur supprimé")
# else:
#     print("Aucun utilisateur avec  cet ID")    







