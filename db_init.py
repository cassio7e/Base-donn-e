
import pymongo
import os

client = pymongo.MongoClient(os.getenv("MONGO_URL"))

def connect_db():
	db = client["arene_rpg"]
	return db

def close_db():
	client.close()

def est_nom_unique(nom, db):
	if db["scores"].find_one({"player_name": nom}):
		return False
	return True

def recuperer_persos_db(db):
	return list(db["heros"].find())

def recuperer_monstres_db(db):
	return list(db["ennemis"].find())

def enregistrer_score(db, score):
	db.scores.insert_one(score)

def get_score_db(db):
	return list(db.scores.find())