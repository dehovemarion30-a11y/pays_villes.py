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
    list_answers_all_users=[]
    for user in users_list:
        list_answers_user=[]
        print(f"C'est à {user} de jouer")
        for category in list_categories:
            reponse=input(f"donne un ou une {category} commençant par la lettre {lettre} : ")
            list_answers_user.append(reponse)
        list_answers_all_users.append(list_answers_user)
    print("le jeu est finito pipo!!")

def score(list_answers_all_users):
    list_all_answers=[]
    list_scores=[]
    for user in list_answers_all_users:
        for answer in user :
            list_all_answers.append(answer)
    
    for user in list_answers_all_users:
        for answer in user :
            if answer !="":
                if is_unique(answer,list_all_answers):
                    score+=10
                else :
                    score+=5
    list_scores.append(score)
    print("Voici les résultats")
    for i in range(lrd(users_list)):
        print(f"(users_list[i]): (list_score[i])")                    



def is_unique():
    occurrence=0
    for answer in list_all_answers:
        if answer == word:
            occurrence+=1
    if occurrence>1:
        return False
    else:
        return true



#boucle principale
if __name__=="__main__":
    lettre=choose_lettre()
    users_list=gen_users_list()
    list_categories=gen_categories()
    new_game(lettre,users_list,list_categories)
