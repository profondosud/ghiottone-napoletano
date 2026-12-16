"""DATI DEL RISTORANTE — telefoni, orari, link. Dopo ogni modifica: python3 build.py"""
DEMO = True   # True = i motori di ricerca NON indicizzano (demo). Mettere False quando il sito va sul dominio definitivo.
DOMAIN = "https://profondosud.github.io/ghiottone-napoletano" if DEMO else "https://ilghiottonenapoletanovlc.es"
EMAIL = "ilghiottonenapoletanovlc@gmail.com"
INSTAGRAM = "https://www.instagram.com/ilghiottonenapoletano/"
FACEBOOK = "https://www.facebook.com/ilghiottonenapoletano"
SEDI = [
 dict(id="valencia", nome="Valencia", via="C/ de Sagunt, 23", cap="46009 València", tel="34603687272", tel2="34960152519", chiude_we="00:00", voto=4.5),
 dict(id="eliana", nome="L'Eliana", via="Av. Pobla de Vallbona, 2", cap="46183 L'Eliana", tel="34626070763", tel2=None, chiude_we="23:30", voto=4.7),
]
# giorno 0=domenica … 6=sabato, minuti dalla mezzanotte. Lun-gio 20:00-23:30; ven-dom 13:30-16:00 e 20:00-chiude_we
# Valencia: orari del vecchio sito (Google indica 23:30 anche ven-dom: da confermare). L'Eliana: orari di Google, dic. 2026.
def ore(s):
    h=s["chiude_we"]; fine=1440 if h=="00:00" else int(h[:2])*60+int(h[3:])
    return {d: ([[1200,1410]] if d in (1,2,3,4) else [[810,960],[1200,fine]]) for d in range(7)}
# Google (dic. 2026): Valencia 4,5 con 2.351 recensioni. Aggiornare ogni tanto.
GOOGLE = ("4,5", "2.300")
# Recensioni Google già pubblicate sul vecchio sito, nella lingua originale
REVIEWS = [
 ("Sara Vivarini","es","2022-05","Unas pizzas que tampoco puedes encontrar tan fácil en Italia tanto están buenas. Precio óptimo y servicio aún más, gracias sobre todo a Guido por su impecable profesionalidad y su amabilidad."),
 ("Itziar Vila","es","2022-05","Las mejores pizzas de Valencia! Además la ensalada de burrata nos sorprendió muchísimo. Estaba todo increíble! 100% recomendable, es más bonito de noche, para ir a cenar"),
 ("Elisa Nespoli","it","2022-05","Superlativo! Ottima pizza e ottimo servizio. Prezzi molto onesti."),
 ("Paolo Chinese","it","2022-04","Se sei ghiotto di pizza e sei a valenzia ci devi andaré, pizza napoletana Ben presentará e molto buona , io ho mangiato una pizza fritta veramente molti buona. Complimenti."),
 ("Sara Blanco","es","2022-05","Pizza casera de base fina estilo italiana, deliciosa. Buen servicio."),
 ("Rastas Perfectas Valencia","es","2022-05","Excelente comida y trato."),
]

# Testimonianze della pagina "Nuestra Historia" del vecchio sito (fonte non indicata, NON sono di Google).
# Escluse "Paul Trueman" e gli stemmi HTFG/HTF/GFA/LUA: sono contenuti finti della demo del tema WordPress Tastyc.
TESTIMONI = [
 ("Oscar Alemany","es","2022-03","Para todos aquellos que buscan algún restaurante italiano que se diferencie de todos los que actualmente están por Valencia, os recomiendo Ghiottone al 100%. Trato inmejorable, pizzas buenísimas, la mejor pasta carbonara que haya probado jamás. Os habéis ganado un cliente más"),
 ("Andrea Igual","es","2021-12","Fuimos mi novio y yo por casualidad a comer en este fantastico restaurante. Nos trataron genial, la pizza estaba buenísima y la pasta también no defraudó para nada. Volveremos seguramente, muchas gracias a Giuseppe por habernos atendido tan bien!"),
 ("Firmina Piedimonte","it","2022-02","Sono andata con delle amiche al Ghiottone per il mio compleanno, viste le bellissime recensioni che ha questo ristorante su Google. Non ci ha deluso per niente! La pizza era fantastica, i prezzi anche molto buoni, ritorneremo sicuramente"),
]
