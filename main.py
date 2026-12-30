from db_init import connect_db, close_db
from utils import get_menu_choice
from game import lancer_jeu, afficher_leaderboard





# _print = builtins.print


# def print(*args, **kwargs):
# _print(*args, **kwargs)
# sleep(0.5)


# Ouvrir DB

# BOUCLE INFINI
# 	Faire choisir utilisateur
# 		recuperer un choix valide (message, options, erreur)
# 			tant que INFINI
# 				Afficher les options
# 				demander un choix
# 				si choix est valid
# 					renvoyer le choix
# 				erreur()
# 			Validite:
# 				verifier que le choix est un entier
# 				verifier que le choix est dans un interval



# 				Creer une equipe
# 					recuperer perso depuis la DB
# 					Boucle tant que l'equipe n'est pas complete
# 						Afficher equipe
# 						creer la liste des persos dispo (persos, team)
# 						recuperer un choix valide (persos dispos)
# 						Ajouter le perso choisi a l'equipe



# lancer vague (equipe, monstre)
# 	Boucle tant que monstre et equipe sont en vie
# 		recuperer liste des membres de l'equipe en vie
# 		equipe attaque monstre
# 			Pour chaque membre de l'equipe en vie
# 				attaque monstre
# 		monstre attaque equipe
# 			selectionner une cible
# 			attaquer cible
# 		afficher les evenements du tour
# 			Afficher Etat des entites
# 				Afficher equipe
# 				Afficher Monstre
# 			Affiche les evenements
# 			Afficher Etat des entites
# 	retourner est equipe en vie ?





def main():
	db = connect_db()
	while True:
		choice = get_menu_choice()
		lancer_processus(choice, db)





def lancer_processus(choice, db):
	if choice == 1:
		lancer_jeu(db)
	elif choice == 2:
		afficher_leaderboard(db)
	elif choice == 3:
		close_db()
		print("Fermeture du programme")
		exit()
	else:
		print("Choix invalide")


# 		2 : Afficher LeaderBoard (DB)
# 			Recuperer les scores
# 			Trier les scores
# 			Recuperer les 3 plus grands scores [-3:-1]
# 			Afficher les scores
# 				pour score dans scores
# 					Afficher score




main()




#lancer_combat 
#	on recupere la liste monstres
#	creer une liste vide des items dispo 
#	pour la premiere vague 
#	tant que au moins 1 hero de l'equipe en est vie 
#		prend un monstre au hazard 
#		lancer_vague avec l'equipe et les monstres
#		si l'equipe a gagne la vague
#			drop_item
#			si une prochaine vague est prevu 
#				choix_items
#				nouvelle vague 
#		sinon tu terminer le combat
#	return le nombre de vagues atteintes 

#lancer_vague 
#	tant que le monstre est vivant et que au moins 1 hero de l'equipe est en vie 
#		appeler tour_combat 
#	si au moins un heros est vivant 
#		return True 
#	sinon return false 

#tour_combat 
#	recup la liste des heros vivants 
#	pour chaque heros vivant 
#		si le monstre est encore en vie 
#			appele attaque_items
#	si le monstre est encore vivant 
#		recup la liste des heros vivants 
# 		choisir un heros vivant au hasard
# 		faire attaquer le monstre contre le heros 
# 	afficher les evenements du tour  	


#fin_de_manche
#       si au moins 1 heros est en vie 
#       	mettre un message comme quoi la manche est gangée
# 			appelle drop_item 
# 			si y'a au moins 1 heros qui est en vie 
#				 appelle choix_items de l'equipe 
# 			return l'equipe et les items dispo a la fin
#       sinon la partie est finis
# 			return l'equipe et les item dispo a la fin  


#drop_item
#       appele de la fonction drop_ranking pour obtenir item
#       si item      
#               recuperer et la mettre dans la liste des items_dispo
#               mettre un message pour dire c'est quoi et les statistiques 
#       sinon 
#               afficher message rien
#       return items_dispo
#  
#               
#drop_ranking 
#       import de rare de mongodb = rare
#       import de ordinaire de mongodb = ordinaire
#       si on un random.random qui va etre inferieur a 0.15
#               si la liste des items n'est pas vide
#                       alors le choix random sera rare
# 						return l'item 
#               sinon return rien 
#       sinon si le nombre est inferieur a 0.65
#               si la liste n'est pas vide 
#                       alors le choix renadom sera ordinaire
#						return l'item
#               sinon return rien 
#       sinon return rien 
#       
#               
#
#               
#choix_items
#       pour chaque heros vivant de l'equipe
#               si  0 item_dispo
#                       alors afficher un message comme quoi il y a rien  
#               sinon affiche le menu avec le choix des items
#                       affiche les stats des items 
#                       quand le joueur va deplacer son choix dans le menu
#                               affiche les stats de l'item 
#                       proposer "ne rein faire"
#                       si joueur choisit un item 
#                               retir de la liste des items dispo
#                               associer l'item avec le heros
#                       sinon ne rien donner au hero 
#       return
#                       
#               
#
#
#


#attaque_items
#		on a un heros et un monstre 
#       appele le menu_tour pour demander de choisir 
#       si le choix passe sont tour 
#               afficher un message comme quoi il passe son tour 
#               terminer le tour pour le heros et passer a un autre 
#       sinon si le heros a choisit attaquer en mode normal 
#				on fait une attaque noremale contre le monstre 
#		sinon si le heros a choisit d'utiliser l'item
# 			si le heros a 0 item
# 				affiche un mess qui dit que on peut rien faire 
# 				propose une attaque normale ou de rien faire 
# 			sinon on appele Menu_Item avec les items du heros 
# 				recupèere l'item choisi
# 				on met les effet de l'item en action (jsp comment le dire autrement)
# 				    
#

#class menu_tour
#       afficher les choix que peut faire le heros
#               Attaque normale
#               Utliser l'item
#				Passer son tour 
#       recupere le choix valide du joueur
#       return 
#
#class menu_item
#       avoir la liste d'items 
#		on affiche les items valide(dispo) et les stats
# 			quand le joueur deplacer la selection les stats changent 
# 		afficher "je passe" pour ne rien faire
# 		return le choix valide 
# 		return l'item choisi ou "je passe" 

