#nom= input ("quel est votre nom ? ")
#age = input("quel est votre age ? ")

"""try:
    age_prochain =int(age) + 1
except ValueError:
    print("erreur: vous devez rentrer un nombre")
else:
    print (f"vous etes  {nom} et l'an prochain vous aurez {age_prochain}") """
#---------------------------------------------------------------------------------------
#boucle while: tant que
# n = 0   
""" print(n)
n = 1      # reacffecte une valeur
print(n)
n = n + 1  # incrementer
print(n) """
#----------------------------------------------------------------------------------------
""" while n < 10:
    print(f"la valeur de n est: {n}")
    n=n+ 1 """

#----------------------------------------------------------------------------------------
# mot_de_passe=" "
# while not mot_de_passe =="mame1985":
#     mot_de_passe = input("Veuillez entrer un mot de passe valide " )

# print("mot de passe correct: acces autorisé")

#---------------------------------------------------------------------------------------
 # demander le nom
nom=""
age =0 

def demander_nom():
    global nom
    while nom =="":
        nom= input ("quel est votre nom ? ")    
   


# demander l'age  

def demander_age():
    global age
    while age == 0:
        age_str = input("quel est votre age ?" )
        try:
            age =int(age_str)
        except ValueError:
            print("erreur: vous devez rentrer un nombre pour l'age")

# on utilise toujours le mot clé RETURN, lorsqu'on attend un resultat

demander_nom()
demander_age()

# Afficher les resultats

print (f"vous etes  {nom} et vous aurez {age} ans")

print (f"L'an prochain vous aurez {age+ 1} ans")