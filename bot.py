# Katab: rg_creation_bot | Fichye: bot.py

# Lis ofisyèl sèvis yo pou afichaj
sevis_rg = [
    "Tableau PVC",
    "Tableau Lumineux",
    "Tableau Métallique",
    "Teintage de vitre",
    "Plaque d'honneur",
    "Impression sur Maillot",
    "Impression sou Képi",
    "Objets Personnalisés",
    "Porte-clés",
    "Tasse",
    "Assiette",
    "Tombler",
    "Poche Téléphone"
]

NIMÈWO_BUSINESS = "+50947321392"
ADMIN_NON = "Robenson"
ADMIN_SURNON = ["ozil", "prado"]

# 1. Mo kle pou salitasyon
mo_kle_salitasyon = ["bonjou", "bonswa", "alo", "salut", "hey", "waw", "yo", "kolega", "bsw", "bjr", "slm", "sa k pase", "sak pase"]

# 2. Mo kle pou repons jeneral (wi, dko, ok)
mo_kle_biznis = [
    "wi", "ui", "we", "wé", "oux", "ouii", "ouff", "yea", "yes", "wè",
    "dk", "ok", "okey", "okay", "dko", "oki", "net", "nèt", "antouka", "yap", "humm", "hum", "enben", "anben", "map tann",
    "sèvis", "sevis", "katalòg", "katalog", "sa n fè", "sa nou fè", "sa n vann", 
    "enfòmasyon", "enfo", "info", "achte", "kòmande", "komande", "enterese", "enterezo",
    "banm we", "banm wè", "montrem", "montre m", "wè sa n genyen"
]

# 3. MEN LIS TOUT MO KLE POU CHAK SÈVIS NÈT (Pou detekte yo si kliyan an tou di sa l bezwen)
mo_kle_tout_sevis = [
    "tablo", "tableau", "pvc", "lumineux", "lumine", "métallique", "metalik", # Pou Tablo yo
    "teintage", "vitre", "vit", "teinte", # Pou Vit yo
    "plaque", "plak", "honneur", "onè", # Pou Plak d'honneur
    "maillot", "mayo", "chemiz", "t-shirt", # Pou Mayo
    "képi", "kepi", "bònè", "bone", # Pou Kèpi
    "objet", "pèsonalize", "personalise", # Pou Objè pèsonalize
    "porte-clés", "pòt kle", "pot kle", # Pou Porte-clés
    "tasse", "tas", "gode", # Pou Tas
    "assiette", "asiyet", "plat", # Pou Asyèt
    "tombler", "tomblo", "tumbler", # Pou Tombler
    "poche", "pòch", "poch", "telefòn", "telefon" # Pou Pòch telefòn
]

def lanse_bot_rg_final():
    print(f"=== BOT RG CRÉATION LIVE SOU NUMÈWO: {NIMÈWO_BUSINESS} ===")
    print("Mòd Tès deteksyon nenpòt sèvis otomatik...")
    
    while True:
        try:
            mesaj = input("\nKliyan: ").strip().lower()
        except (KeyboardInterrupt, EOFError):
            print("\nBot la fèmen."); break
            
        gen_salitasyon = any(mo in mesaj for mo in mo_kle_salitasyon)
        gen_rapo_ak_biznis = any(mo in mesaj for mo in mo_kle_biznis)
        # Kounye a li tcheke pou tout sèvis yo nèt san manke yonn
        gen_nenpòt_sèvis = any(mo in mesaj for mo in mo_kle_tout_sevis)
        
        # 1. SI KLIYAN AN SÈLMAN SALYE
        if gen_salitasyon:
            print(f"Bot: Yo! Byenveni nan RG Création. Èske ou ta renmen m ba w enfòmasyon sou sèvis nou yo?")
            
        # 2. SI LI TOU MANDE YON SÈVIS DIREKTÈMAN (Mayo, Tas, Plak, Vit, elatriye)
        elif gen_nenpòt_sèvis:
            print(f"\nBot: Anben nèt baz! Kòmand ou an pou pwodwi sa a enterese nou anpil. Jis ban m ti detay anplis yo (kantite, style ou vle a)...")
            print(f"Bot: Mwen pral tou pase kontak la ak mesaj ou a bay {ADMIN_NON} (Ozil) pou n pale pri epi n kòmanse travay pou ou. Nou la nèt!")

        # 3. SI LI DI JISTMAN "WI", "DK" OUBYEN "OK" POU L WÈ LIS LA AN ENTIYE
        elif gen_rapo_ak_biznis:
            print(f"\nBot: Pa gen pwoblèm men baz! Men lis tout bèl sèvis nou bay nan RG Création:")
            print("----------------------------------------")
            for sevis in sevis_rg:
                print(f"✨ {sevis}")
            print("----------------------------------------")
            print(f"Bot: Si gen yonn ki enterese w, jis di m sa w bezwen an detay (kantite, style) epi m ap tou pase kontak la bay {ADMIN_NON} (Ozil) pou n pale pri. Nou la nèt!")

        # 4. SI LI PALE SOU ROBENSON / OZIL / PRADO
        elif any(surnon in mesaj for surnon in ADMIN_SURNON) or "robenson" in mesaj:
            print(f"Bot: Wi baz, se {ADMIN_NON} (Ozil / Prado) ki jere RG Création nèt. Se li k mèt afich la!")

        # 5. SI LI DI OREVWA
        elif "orevwa" in mesaj or "mèsi" in mesaj or "mesi" in mesaj or "bye" in mesaj:
            print("Bot: Dk baz, mèsi paske w te ekri RG Création! N ap pale pita, pase yon bèl jounen.")
            break
            
        # 6. SI BOT LA PA FIN KONPRANN
        else:
            print("Bot: M pa fin byen pwan sa w di a non baz. Men si se sèvis RG Création yo w bezwen wè, jis di m 'wi' oswa 'dk' pou m lage yo ba ou.")

if __name__ == "__main__":
    lanse_bot_rg_final()

