import random 
from time import sleep
from models import Joueur 
from db_init import (est_nom_unique, recuperer_persos_db, recuperer_monstres_db, enregistrer_score, get_score_db)
from utils import (TEAM_SIZE, TOP_SCORES_COUNT, error_message_choice, error_message_choice, get_valid_choice, replay, copy_entity, copy_team, afficher_evenements)
def afficher_score(joueur):
	print(f"Score de {joueur.name}: {joueur.waves}")


def creer_joueur(db):
	nom_joueur = recuperer_nom_valide(db)

	return Joueur(nom_joueur)


def recuperer_nom_valide(db):
	while True:
		nom = input("Entrez le nom du joueur: ")
		nom = nom.strip()
		if est_nom_valide(nom, db):
			return nom
		print("Nom invalide ou déjà utilisé, veuillez réessayer.")


def est_nom_valide(nom, db):
	if len(nom) < 3 or len(nom) > 20:
		return False
	if not est_nom_unique(nom, db):
		return False
	return True

def creer_equipe(db):
	persos_db = recuperer_persos_db(db)
	equipe = []
	while not est_equipe_complete(equipe):
		# afficher_equipe(equipe)
		persos_dispo = creer_liste_persos_dispo(persos_db, equipe)
		choix = get_perso_choice(persos_dispo)
		equipe.append(persos_dispo[choix - 1])
	return equipe


def creer_liste_persos_dispo(persos_db, equipe):
	persos_dispo = persos_db.copy()
	for perso in equipe:
		if perso in persos_dispo:
			persos_dispo.remove(perso)
	return persos_dispo


def afficher_equipe(equipe):
	for i in range(TEAM_SIZE):
		if i < len(equipe):
			print(f"{i + 1}. {create_perso_message(equipe[i])}")
		else:
			print(f"{i + 1}. [Vide]")


def est_equipe_complete(equipe):
	return len(equipe) >= TEAM_SIZE

def creer_equipe(db):
	persos_db = recuperer_persos_db(db)
	equipe = []
	while not est_equipe_complete(equipe):
		# afficher_equipe(equipe)
		persos_dispo = creer_liste_persos_dispo(persos_db, equipe)
		choix = get_perso_choice(persos_dispo)
		equipe.append(persos_dispo[choix - 1])
	return equipe


def creer_liste_persos_dispo(persos_db, equipe):
	persos_dispo = persos_db.copy()
	for perso in equipe:
		if perso in persos_dispo:
			persos_dispo.remove(perso)
	return persos_dispo


def afficher_equipe(equipe):
	for i in range(TEAM_SIZE):
		if i < len(equipe):
			print(f"{i + 1}. {create_perso_message(equipe[i])}")
		else:
			print(f"{i + 1}. [Vide]")


def est_equipe_complete(equipe):
	return len(equipe) >= TEAM_SIZE





def create_perso_message(perso):
	return f"{perso['name']} - ATK : {perso['attack']} - HP : {perso['hp']} - DEF : {perso['defense']}"


def create_persos_message(persos):
	message = "Choisissez un perso parmi les suivants:"
	return message


def get_perso_choice(persos):
	message = create_persos_message(persos)
	persos_choice = [create_perso_message(perso) for perso in persos]
	choice = get_valid_choice(message, persos_choice, error_message_choice)
	return choice




def est_entite_en_vie(entite):
	return entite["hp"] > 0


def est_equipe_en_vie(equipe):
	for membre in equipe:
		if est_entite_en_vie(membre):
			return True
	return False


def selectionner_monstre_aleatoire(monstres):
	import random
	print(monstres)
	return random.choice(monstres).copy()

def recuperer_membres_en_vie(equipe):
	membres_en_vie = []
	for membre in equipe:
		if est_entite_en_vie(membre):
			membres_en_vie.append(membre)
	return membres_en_vie

def infliger_degats(atk, defn):
	degats = max(atk["attack"] - defn["defense"], 1)
	defn["hp"] = max(defn["hp"] - degats, 0)
	return f"{atk['name']} inflige {degats} degats a {defn['name']}"

def equipe_attaque_monstre(membres_en_vie, monstre):
	evenements = []
	for membre in membres_en_vie:
		if est_entite_en_vie(monstre):
			evenements.append({"message": infliger_degats(membre, monstre),
			                  "team": copy_team(membres_en_vie), "monster": copy_entity(monstre)})
	return evenements


def choose_target_in_team(equipe):
	return random.choice(equipe)






def monstre_attaque_equipe(monstre, equipe):
	evenements = []
	if not est_entite_en_vie(monstre):
		return []
	membres_en_vie = recuperer_membres_en_vie(equipe)
	target = choose_target_in_team(membres_en_vie)
	evenements.append({"message": infliger_degats(monstre, target),
	                  "monster": copy_entity(monstre), "team": copy_team(equipe)})
	return evenements


def lancer_vague(joueur, equipe, monstre):
	while est_entite_en_vie(monstre) and est_equipe_en_vie(equipe):
		# TODO: Affichage RICH
		evenements = []

		membres_en_vie = recuperer_membres_en_vie(equipe)

		evenements += equipe_attaque_monstre(membres_en_vie, monstre)
		evenements += monstre_attaque_equipe(monstre, equipe)

		afficher_evenements(joueur, evenements)

		# input("")

	return est_equipe_en_vie(equipe)

def lancer_combat_a_mort(db, joueur, equipe):
	monstres = recuperer_monstres_db(db)
	joueur.actual_wave = 1
	while est_equipe_en_vie(equipe):
		monstre = selectionner_monstre_aleatoire(monstres)
		victoire = lancer_vague(joueur, equipe, monstre)
		if victoire:
			joueur.actual_wave += 1
	return joueur.actual_wave




def lancer_jeu(db):
	joueur = creer_joueur(db)

	while True:
		equipe = creer_equipe(db)
		waves = lancer_combat_a_mort(db, joueur, equipe)
		joueur.waves = waves
		afficher_score(joueur)
		afficher_leaderboard_joueur(db, joueur.to_db_score())
		if not replay():
			break
	enregistrer_score(db, joueur.to_db_score())


def get_sorted_scores(list_scores):
	scores = sorted(list_scores, key=lambda x: x["waves"], reverse=True)
	return scores


def afficher_scores(scores):
	for score in scores:
		print(f"{score['player_name']} : {score['waves']}")
	sleep(0.5)


def get_top_scores(list_scores):
	scores = get_sorted_scores(list_scores)
	return scores[:TOP_SCORES_COUNT]


def afficher_leaderboard(db):
	scores_db = get_score_db(db)
	scores = get_top_scores(scores_db)
	afficher_scores(scores)


def afficher_leaderboard_joueur(db, player):
	scores_db = get_score_db(db)
	scores_db.append(player)
	scores = get_top_scores(scores_db)
	afficher_scores(scores)