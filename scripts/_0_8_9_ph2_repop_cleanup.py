from old_repop_scripts.ph2_repop import main as ph2_repop

def main(mongo_db):        
    # repopulate ta1 server
    ph2_repop(mongo_db)
