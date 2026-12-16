"""DATI DEL RISTORANTE — telefoni, orari, link. Dopo ogni modifica: python3 build.py"""
DEMO = True   # True = i motori di ricerca NON indicizzano (demo). Mettere False quando il sito va sul dominio definitivo.
DOMAIN = "https://ilghiottonenapoletanovlc.es"
EMAIL = "ilghiottonenapoletanovlc@gmail.com"
INSTAGRAM = "https://www.instagram.com/ilghiottonenapoletano/"
FACEBOOK = "https://www.facebook.com/ilghiottonenapoletano"
SEDI = [
 dict(id="valencia", nome="Valencia", via="C/ de Sagunt, 23", cap="46009 València", tel="34603687272", tel2="34960152519", orari=True),
 dict(id="eliana", nome="L'Eliana", via="Av. Pobla de Vallbona, 2", cap="46183 L'Eliana", tel="34626070763", tel2=None, orari=False),
]
# giorno 0=domenica … 6=sabato, minuti dalla mezzanotte
HOURS = {d: ([[1200,1410]] if d in (1,2,3,4) else [[810,960],[1200,1440]]) for d in range(7)}
