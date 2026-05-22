#import
import string
import random

#les fonction
def choose_lettre():
    alphabet=string.ascii_lowercase
    alphabet_list=list(alphabet)
    lettre=random.choice(alphabet_list)
    return lettre
    
def gen_users_list():
    users_list=[]
    user="__"
    while user!="":
        user=input("quel est le nom du nouveau joueur? Laissez vide pour terminer")
        if user!="":
            users_list.append(user)
    return users_list    

def gen_categories():
    list_categories=["pays","ville","animal","fruit"]
    return list_categories

def new_game(lettre,users_list,list_categories):
    print(f"nous jouons avec la lettre: {lettre}")
    for user in users_list:
        print(f"C'est à {user} de jouer")
        for category in list_categories:
            reponse=input(f"donne un ou une{category} commençant par la lettre {lettre}")



#boucle principale
if __name__=="__main__":
    lettre=choose_lettre()
    users_list=gen_users_list()
    list_categories=gen_categories()
    new_game(lettre,users_list,list_categories)
