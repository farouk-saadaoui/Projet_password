import hashlib
import json
import os
from flask import Flask, render_template, request

app = Flask(__name__)

chemin = r"C:\Users\farou\Desktop\laplatefroem\dev ops\projets\projet2\password\sauvegarde.json"


def password(c):
    caractere_spe = "!@#$%^&*"
    nb_lettre_maj = 0
    nb_lettre_mini = 0
    nb_chiffre = 0
    nb_caractere_spe = 0

    for e in c:
        if e.isupper():
            nb_lettre_maj += 1
        elif e.islower():
            nb_lettre_mini += 1
        elif e.isdigit():
            nb_chiffre += 1
        if e in caractere_spe:
            nb_caractere_spe += 1

    if (nb_chiffre >= 1 and nb_caractere_spe >= 1 and nb_lettre_maj >= 1 and nb_lettre_mini >= 1 and len(c) >= 8):
        return True
    return False


def hash(texte):
    if password(texte)==True:
        decode = texte.encode("utf-8")
        d = hashlib.sha256(decode).hexdigest()
        return d


def read_pass():
    if not os.path.exists(chemin):
        return []
    with open(chemin, "r", encoding="utf-8") as fichier:
        data = json.load(fichier)
        return data


def save_pass(mdp_saisi):
    if password(mdp_saisi) == False :  # Si les conditions ne sont pas respectées(dans password()), on ne renvoie rien ("")
        return ""

    to_save = hash(mdp_saisi) # enregistre hash(mdp_saisi)  
    data = read_pass() # on lis les donner du fichier json dans le "chemin" 

    if to_save in data: # si le hash du mdp est dans le fichier json deja enregistrer on retourne "Mdp déjà existant !"
        return "Mdp déjà existant !"
    else:  # sinon on ajoute a data(donnees du fichier json) le nouveau mdp hasher et retourne  "Le mot de passe est robuste : haché et sauvegardé !"
        data.append(to_save)
        with open(chemin, "w", encoding="utf-8") as fichier:
            json.dump(data, fichier, indent=4, ensure_ascii=False)

        return "Le mot de passe est robuste : haché et sauvegardé !"

@app.route("/", methods=["GET", "POST"])
def gerer():
    message = ""
    liste_hashs = []
    #ici on utilise une condition if si l'user ne clique sur rien sur le site on se trouve dans la partie [get] donc on passe directement au rendu de la page html sinon c'est du [POST] et on rentre dans indentation .
    if request.method == "POST": #si on clique et saisie qlq chose sur le site on passe sur la partie [post] 
        cx = request.form.get("cx")
        
        if cx == "save":   #on recupere la requet de user si 'save'    
            mdp = request.form.get("mdp", "")
            message = save_pass(mdp)
            # On affiche la liste uniquement si les conditions étaient valides
            if message != "":
                liste_hashs = read_pass()

        elif cx == "read": # sinon on lis les donnees
            liste_hashs = read_pass() # on extrait les donne json du fichier  
            if  len(liste_hashs) == 0: # si la longuer de lsite_hashs null et change le message n :"Aucun mot de passe enregistré."
                message = "Aucun mot de passe enregistré."

    return render_template("index.html", message=message, hashs=liste_hashs)


if __name__ == "__main__":
    app.run(debug=True)

    