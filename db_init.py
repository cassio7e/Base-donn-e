def connect_db():
	db = client["arene_rpg"]
	return db

def close_db():
	client.close()