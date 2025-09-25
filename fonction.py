("""
a = input("entrer un nombre : ")
b = input("entrer un nombre : ")
def addition(a,b):
              return int(a) + int(b)
             
resultat = addition(a,b)     
print("le resultat est:", resultat) 
 """)     

("""

def bonjour():
              return "Bonjour"
reponse= bonjour()
print(reponse,"je suis laetitia")""")

("""
nom= input("Entrer un nom: ")
def saluer(nom):
              return "nom"
reponse= saluer(nom)
print("Bonjour",reponse)""")
#fonction addition
("""
x=int(input("Entrer un nombre: "))
y=int(input("Entrer un nombre: "))
def addition(x,y):
          return int(x) + int(y)
resultat= addition(x,y)
print(f"l'addition de {x} et {y} est:",resultat)""")

#fonction paire_impaire
x=int(input("Entrer un nombre: "))
def paire_ou_impaire(x):
              if x % 2 == 0:
               print(f"{x} est paire")
              else:
                       print(f"{x} est impaire")
paire_ou_impaire(x)

