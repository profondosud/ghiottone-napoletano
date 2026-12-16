"""CARTA — unico punto da modificare per piatti, prezzi e allergeni.
Fonti: mantelSAGUNTO.pdf (local, ott. 2026), flyerCOMUN-1.pdf (para llevar, ott. 2026),
IMG-20261008-WA00601.pdf (postres, ott. 2026), Vinos-Nov2023.pdf (vini, nov. 2023).
p = prezzo nel locale, t = prezzo asporto/domicilio (None = non disponibile).
a = allergeni (numeri come nella carta). Dove le due carte non coincidono si mostra l'UNIONE.
"""
ALLERGENS = {
 1:("Gluten","Glutine","Gluten"),2:("Crustáceos","Crostacei","Crustaceans"),3:("Frutos de cáscara","Frutta a guscio","Nuts"),
 4:("Huevo","Uova","Egg"),5:("Lácteos","Latticini","Dairy"),6:("Sésamo","Sesamo","Sesame"),7:("Pescado","Pesce","Fish"),
 8:("Soja","Soia","Soy"),9:("Moluscos","Molluschi","Molluscs"),10:("Altramuces","Lupini","Lupin"),11:("Cacahuetes","Arachidi","Peanuts"),
 12:("Apio","Sedano","Celery"),13:("Mostaza","Senape","Mustard"),14:("Sulfitos","Solfiti","Sulphites")}

ING = { # ingrediente: (es, it, en)
 "tom":("tomate","pomodoro","tomato"),"moz":("mozzarella","mozzarella","mozzarella"),"buf":("mozzarella de búfala","mozzarella di bufala","buffalo mozzarella"),
 "ahu":("mozzarella ahumada","provola affumicata","smoked mozzarella"),"par":("parmesano","parmigiano","parmesan"),"alb":("albahaca","basilico","basil"),
 "ore":("orégano","origano","oregano"),"aceo":("aceite de oliva","olio d'oliva","olive oil"),"ajo":("ajo","aglio","garlic"),"dry":("tomate seco","pomodori secchi","sun-dried tomato"),
 "york":("jamón york","prosciutto cotto","cooked ham"),"sal":("salami napoli","salame napoli","Napoli salami"),"salp":("salami napoli picante","salame napoli piccante","spicy Napoli salami"),
 "acep":("aceite picante","olio piccante","chilli oil"),"ceb":("cebolla","cipolla","onion"),"fra":("salchicha frankfurt","würstel","frankfurter"),"pat":("patatas fritas","patatine fritte","fries"),
 "cha":("champiñones","champignon","mushrooms"),"anc":("anchoas","acciughe","anchovies"),"alc":("alcaparras","capperi","capers"),"oli":("olivas negras","olive nere","black olives"),
 "sals":("salchicha napolitana","salsiccia napoletana","Neapolitan sausage"),"pan":("panceta italiana","pancetta italiana","Italian pancetta"),"ruc":("rúcula","rucola","rocket"),
 "car":("carne picada","carne macinata","minced meat"),"bbq":("salsa barbacoa","salsa barbecue","barbecue sauce"),"parm":("parmigiana de berenjenas","parmigiana di melanzane","aubergine parmigiana"),
 "gre":("grelos (friarielli)","friarielli","friarielli greens"),"req":("requesón","ricotta","ricotta"),"cic":("cicoli (bacón napolitano)","cicoli napoletani","cicoli (Neapolitan pork crackling)"),
 "cpar":("crema de parmesano","crema di parmigiano","parmesan cream"),"eme":("emmental","emmental","emmental"),"gor":("gorgonzola","gorgonzola","gorgonzola"),"gra":("grana padano","grana padano","grana padano"),
 "atu":("atún","tonno","tuna"),"nat":("nata","panna","cream"),"cro":("croqueta de patata","crocchè di patate","potato croquette"),"pim":("pimienta negra","pepe nero","black pepper"),
 "cal":("calabacín","zucchine","courgette"),"ber":("berenjena","melanzane","aubergine"),"rojo":("pimiento rojo","peperone rosso","red pepper"),"alca":("alcachofas","carciofi","artichokes"),
 "cpec":("crema de pecorino","crema di pecorino","pecorino cream"),"gua":("guanciale","guanciale","guanciale"),"ccar":("crema carbonara","crema carbonara","carbonara cream"),
 "cher":("crema de cherry amarillo","crema di datterino giallo","yellow cherry tomato cream"),"ser":("jamón serrano","prosciutto crudo serrano","serrano ham"),"cab":("queso de cabra","formaggio di capra","goat's cheese"),
 "tch":("tomate cherry","pomodorini","cherry tomato"),"coc":("cochinillo asado al horno","porchetta al forno","roast suckling pig"),"pho":("patatas al horno","patate al forno","roast potatoes"),
 "lpar":("láminas de parmesano","scaglie di parmigiano","parmesan shavings"),"pes":("pesto","pesto","pesto"),"calc":("crema de alcachofa","crema di carciofi","artichoke cream"),
 "cpis":("crema de pistacho","crema di pistacchio","pistachio cream"),"mor":("mortadela de Bolonia","mortadella di Bologna","mortadella from Bologna"),"gpis":("granella de pistacho","granella di pistacchio","chopped pistachio"),
 "ctru":("crema de trufa","crema di tartufo","truffle cream"),"bol":("boletus","porcini","porcini mushrooms"),"ndu":("nduja calabresa","'nduja calabrese","Calabrian 'nduja"),"car2":("cebolla caramelizada","cipolla caramellata","caramelised onion")}

def P(n,p,t,ing,a=(1,5),hot=0,tn=None): return dict(n=n,p=p,t=t,ing=ing.split(),a=list(a),hot=hot,tn=tn)
def D(n,p,t,es="",it="",en="",a=(),u=0,td=None,tn=None): return dict(n=n,p=p,t=t,d=(es,it,en),a=list(a),u=u,td=td,tn=tn)

MENU = [
 dict(id="entrantes",t=("Entrantes","Antipasti","Starters"),tt=("Rosticceria","Rosticceria","Rosticceria & starters"),img="montanara",items=[
  D("Polpetta della Nonna",14,14,"4 albóndigas de ternera en salsa de tomate San Marzano, con parmesano y un toque de crema de pecorino","4 polpette di vitello in salsa di pomodoro San Marzano, con parmigiano e un tocco di crema di pecorino","4 veal meatballs in San Marzano tomato sauce with parmesan and a touch of pecorino cream",(1,4,5)),
  D("Ensalada de Mango y Manzana",14,14,"Mézclum de brotes, mango, manzana, queso feta, frutos secos, lima y miel","Misticanza, mango, mela, feta, frutta secca, lime e miele","Mixed leaves, mango, apple, feta, nuts, lime and honey",(3,5,6)),
  D("Provolone",15,None,"Provolone fundido con tomate y salami napoli picante","Provolone fuso con pomodoro e salame napoli piccante","Melted provolone with tomato and spicy Napoli salami",(5,)),
  D("Tris di Montanara",15,15,"Masa de pizza frita: mortadela, parmigiana de berenjena, y tomate y albahaca","Pasta di pizza fritta: mortadella, parmigiana di melanzane, pomodoro e basilico","Fried pizza dough three ways: mortadella, aubergine parmigiana, tomato and basil",(1,3,5)),
  D("Tagliere all'Italiana",20,None,"Tabla de quesos y fiambres italianos (3/4 personas)","Tagliere di formaggi e salumi italiani (3/4 persone)","Italian cheese and cured meat board (serves 3–4)",(3,5)),
  D("Burrata Croccante",16,16,"Burrata envuelta en una lámina crujiente, con pesto de albahaca","Burrata avvolta in una sfoglia croccante, con pesto di basilico","Burrata in a crisp wrap, filled with basil pesto",(1,5),td=("Mozzarella de vaca rellena de stracciatella, sobre rúcula y tomate","Mozzarella vaccina ripiena di stracciatella, su rucola e pomodoro","Cow's milk mozzarella filled with stracciatella, on rocket and tomato")),
  D("Parmigiana di Melanzane",16,16,"Pastel de berenjena con tomate, mozzarella y albahaca","Melanzane con pomodoro, mozzarella e basilico","Layered aubergine with tomato, mozzarella and basil",(5,)),
  D("Crocchè",2.5,2.5,"Croqueta de patata con corazón de provola","Crocchetta di patate con cuore di provola","Potato croquette with a provola heart",(1,4,5,12),1),
  D("Arancino",4,4,"Croqueta de arroz con salsa boloñesa y corazón de mozzarella","Crocchetta di riso con ragù e cuore di mozzarella","Rice croquette with bolognese sauce and a mozzarella heart",(1,4,5,12),1),
  D("Arancino Tartufo e Porcini",4,4,"Croqueta de arroz con trufa, crema de parmesano y boletus","Crocchetta di riso con tartufo, crema di parmigiano e porcini","Rice croquette with truffle, parmesan cream and porcini",(1,5),1),
  D("Frittatina di Pasta Carbonara",4,4,"Croqueta de pasta con guanciale, pecorino, bechamel y salsa carbonara","Frittatina di pasta con guanciale, pecorino, besciamella e crema carbonara","Fried pasta croquette with guanciale, pecorino, béchamel and carbonara sauce",(1,4,5),1),
  D("Frittatina Mortadella e Pistacchio",4,4,"Croqueta de pasta con mortadela y pistacho","Frittatina di pasta con mortadella e pistacchio","Fried pasta croquette with mortadella and pistachio",(1,3,4,5),1),
  D("Polpetta di Melanzana",4,4,"Albóndiga de berenjena con crema de pecorino","Polpetta di melanzana con crema di pecorino","Aubergine ball with pecorino cream",(1,4,5),1),
  D("Patatas Fritas",3,3,td=("Pequeña 2,00 €","Piccola 2,00 €","Small 2,00 €")),
  D("Pan Casero",3,None,"","","",(1,)),
 ]),
 dict(id="pasta",t=("Pasta","Pasta","Pasta"),img="carbonara",items=[
  D("Bolognesa",15,None,"Espaguetis o macarrones, tomate, carne picada y parmesano","Spaghetti o maccheroni, pomodoro, carne macinata e parmigiano","Spaghetti or macaroni, tomato, minced meat and parmesan",(1,5,12)),
  D("Gnocchi alla Sorrentina",15,None,"Ñoquis, tomate, mozzarella, parmesano y albahaca","Gnocchi, pomodoro, mozzarella, parmigiano e basilico","Gnocchi, tomato, mozzarella, parmesan and basil",(1,5,12)),
  D("Gnocchi al Pesto e Burrata",15,None,"Ñoquis, pesto genovés, tomate cherry, burrata y parmesano","Gnocchi, pesto genovese, pomodorini, burrata e parmigiano","Gnocchi, Genoese pesto, cherry tomato, burrata and parmesan",(1,3,5,11)),
  D("Carbonara",16,None,"Espaguetis o macarrones, guanciale, huevo, pecorino romano y pimienta negra","Spaghetti o maccheroni, guanciale, uovo, pecorino romano e pepe nero","Spaghetti or macaroni, guanciale, egg, pecorino romano and black pepper",(1,4,5)),
  D("Genovese",17,None,"Macarrones con ragú de aguja de ternera y cebolla dulce, cocinado 6–8 horas","Maccheroni con ragù di vitello e cipolla dolce, cotto 6–8 ore","Macaroni with veal and sweet onion ragù, cooked for 6–8 hours",(1,5,12,14)),
  D("Pasta e Patate",17,None,"Pasta mixta en crema de patata con scamorza ahumada, parmesano y pimienta negra","Pasta mista in crema di patate con scamorza affumicata, parmigiano e pepe nero","Mixed pasta in potato cream with smoked scamorza, parmesan and black pepper",(1,5)),
  D("Fiocchi di Pera",18,None,"Saquitos de pasta fresca rellenos de queso y pera, con salsa gorgonzola y nueces","Fagottini di pasta fresca ripieni di formaggio e pera, con gorgonzola e noci","Fresh pasta parcels filled with cheese and pear, in gorgonzola and walnut sauce",(1,3,5)),
  D("Fettuccine al Tartufo",18,None,"Pasta fresca con salchicha napolitana, champiñones, salsa de trufa y parmesano","Pasta fresca con salsiccia napoletana, champignon, salsa al tartufo e parmigiano","Fresh pasta with Neapolitan sausage, mushrooms, truffle sauce and parmesan",(1,4,5)),
 ]),
 dict(id="pizzas",t=("Pizzas","Pizze","Pizzas"),img="mortadella",items=[
  P("Focaccia",9,9,"aceo ore",(1,)),P("Marinara DOP",12,12,"tom ore ajo dry",(1,)),P("Margherita",13,13,"tom moz par alb"),P("Bambino",14.5,14.5,"tom moz york par"),
  P("Salame",14.5,14.5,"tom moz par sal"),P("Diavola",14.5,14.5,"tom moz salp par acep",hot=1),P("Prosciutto e Cipolla",15,15,"tom moz york par ceb"),P("Potato",16,16,"tom moz fra par pat"),
  P("Prosciutto e Funghi",16.5,16.5,"tom moz york par cha"),P("Napoletana 2.0",16.5,16.5,"tom anc alc ore oli",(1,5,7)),P("Bufala DOP",16.5,16.5,"tom buf par alb"),P("Salsiccia e Funghi",16.5,16.5,"tom moz sals par cha"),
  P("Pancetta e Rucola",16.5,17,"tom moz pan par ruc"),P("Barbacoa",17,17,"tom moz car bbq par sal"),P("Parmigiana",17,17,"tom moz par parm"),P("Contadina",17,17,"tom moz sals cha par ceb"),
  P("Salsiccia e Friarielli",17,17,"ahu sals par gre",hot=1),P("Calzone Fritto",17,17,"tom moz req york par cha"),P("Pizza Fritta con Cicoli",17,17,"cic req tom par ahu"),P("Calzone Napoletano",17,17,"tom sal req par moz"),
  P("5 Formaggi",17.5,17.5,"cpar moz eme gor par gra"),P("Tonno e Cipolla",17.5,17.5,"moz atu ceb dry par oli",(1,5,7)),P("Crocco Pizza",17.5,17.5,"nat york moz cro par pim"),P("Quattro Stagioni",17.5,17.5,"tom moz oli york par cha"),
  P("Vegetale",17.5,17.5,"tom moz cal ber rojo par cha"),P("Capricciosa",17.5,17.5,"tom moz york alca oli par cha"),P("Calzone",18,17,"tom moz req york par cha"),P("Carbonara",18,18,"cpec gua moz pim par ccar",(1,4,5)),
  P("Bufala Gialla",18,18,"cher buf par alb"),P("Provola e Pepe Gialla",18,18,"cher ahu pim par alb"),P("Cabrona",18,18,"ser moz cab tch par ruc"),P("Porchetta e Patata",18,17,"moz coc pho par cpec"),
  P("Bufalina",18,18,"tch buf ser ruc lpar"),P("Pesto e Bufala",18,18,"pes buf tch alb par gra",(1,3,5)),P("Pancetta e Carciofi",19,19,"pan alca calc par ahu"),P("Mortadella e Pistacchio",19,19,"cpis moz mor gpis par gra",(1,3,5)),
  P("Tartufo e Porcini",19,19,"ctru moz sals par bol"),P("Lucifer",19,19,"dry moz ndu cab par car2",hot=1),
 ]),
 dict(id="postres",t=("Postres","Dolci","Desserts"),img="cannolo",items=[
  D("Tiramisù",7,7,a=(1,3,4,5)),D("Tiramisù al Pistacchio",7,7,a=(1,3,4,5)),
  D("Babà",7,7,"Bizcocho bañado en ron","Dolce lievitato imbevuto di rum","Rum-soaked sponge",(1,4)),
  D("Cannolo Siciliano",7,7,"Tubo de hojaldre frito relleno de requesón de oveja, cubierto de pistacho o Nutella","Cialda fritta ripiena di ricotta di pecora, con pistacchio o Nutella","Fried pastry tube filled with sheep's ricotta, topped with pistachio or Nutella",(1,3,4,5)),
  D("Panna Cotta",7,7,"Nutella, caramelo, pistacho, frutos del bosque o limón","Nutella, caramello, pistacchio, frutti di bosco o limone","Nutella, caramel, pistachio, berries or lemon",(3,5),td=("Nutella o frutos del bosque","Nutella o frutti di bosco","Nutella or berries")),
  D("Straccetti Nutella o Pistacchio",9,9,"Tiras de masa frita, ideal para compartir entre 2/3","Striscioline di pasta fritta, ideali da dividere in 2/3","Fried dough strips, ideal for 2–3 to share",(1,3,5)),
  D("Ricotta e Pera",7,7,"Cheesecake de requesón dulce y pera","Cheesecake di ricotta dolce e pera","Sweet ricotta and pear cheesecake",(1,3,4,5)),
  D("Cioccolato Bianco e Pistacchio",7,7,"Cheesecake de chocolate blanco y pistacho","Cheesecake al cioccolato bianco e pistacchio","White chocolate and pistachio cheesecake",(1,3,4,5)),
 ]),
]
def L(n,p): return (n if isinstance(n,tuple) else (n,n,n),p)
DRINKS = [ # gruppi compatti, solo locale
 (("Bebidas","Bibite","Drinks"),[L(("Agua 50 cl","Acqua 50 cl","Water 50 cl"),"2,50"),L(("Agua con gas","Acqua frizzante","Sparkling water"),"3,00"),L(("EstaThé limón","EstaThé limone","EstaThé lemon iced tea"),"3,00"),L(("EstaThé melocotón","EstaThé pesca","EstaThé peach iced tea"),"3,00"),L("Aquarius","3,00"),L("Nestea","3,00"),L("Bitter Kas","3,00"),L("Coca-Cola, Fanta","3,00"),L("Tinto de verano","4,00"),L("Aperol Spritz","8,00"),L(("Sangría (tinto o blanco)","Sangria (rossa o bianca)","Sangria (red or white)"),"18,00")]),
 (("Cervezas","Birre","Beers"),[L("Moretti 1/3","4,00"),L("Peroni 1/3","4,00"),L("Nastro Azzurro 1/3","4,00"),L("Ambar Especial 1/3","2,80"),L("Ambar 0,0 1/3","3,80"),L("Ambar Export 1/3","3,80"),L(("Ambar sin gluten 1/3","Ambar senza glutine 1/3","Ambar gluten-free 1/3"),"3,80"),L(("Chupitos","Amari e shot","Shots"),"3,00")]),
 (("De barril","Alla spina","On tap"),[L("Ambar Especial, caña","2,50"),L("Ambar Especial, doble","3,00"),L("Ambar Especial, tanque","4,00"),L("Ambar Export, caña","3,50"),L("Ambar Export, doble","4,50"),L("Ambar Export, tanque","6,00"),L(("Jarra 1 L Ambar Especial","Caraffa 1 L Ambar Especial","1 L jug Ambar Especial"),"18,00"),L(("Jarra 1 L Ambar Tostada","Caraffa 1 L Ambar Tostada","1 L jug Ambar Tostada"),"20,00")]),
 (("Café","Caffè","Coffee"),[L("Espresso","1,80"),L("Cortado","2,30"),L(("Café con leche","Caffellatte","Coffee with milk"),"2,50"),L("Bombón","2,50"),L("Americano","2,50"),L("Carajillo","3,00"),L(("Infusión","Infuso","Herbal tea"),"2,00"),L(("Descafeinado","Decaffeinato","Decaf"),"2,00"),L(("Con hielo","Con ghiaccio","Over ice"),"+0,20")]),
 (("Vinos tintos","Vini rossi","Red wines"),[L(("Copa de la casa (Heterogenesis)","Calice della casa (Heterogenesis)","House glass (Heterogenesis)"),"3,50"),L("El Tuerto (Rioja crianza)","19,00"),L("Mariluna (tempranillo, bobal)","19,00"),L("Chianti bio","16,00"),L("Grande Amore (rosso di Puglia)","16,00")]),
 (("Vinos blancos","Vini bianchi","White wines"),[L(("Copa de la casa (Heterogenesis)","Calice della casa (Heterogenesis)","House glass (Heterogenesis)"),"3,50"),L("Ojo Plato (Rueda verdejo)","17,00"),L("Mariluna (verdejo, macabeo)","19,00"),L("El Tuerto (tempranillo Rioja)","19,00"),L("Falanghina","19,00"),L("Lambrusco Gabrielle Margherita","12,00")]),
]
DRINKS_T = [ # asporto / domicilio
 (("Bebidas","Bibite","Drinks"),[L(("Agua","Acqua","Water"),"2,00"),L(("Agua con gas","Acqua frizzante","Sparkling water"),"2,50"),L(("EstaThé limón","EstaThé limone","EstaThé lemon iced tea"),"2,50"),L(("EstaThé melocotón","EstaThé pesca","EstaThé peach iced tea"),"2,50"),L("Coca-Cola 2 L / Zero","3,50"),L("Coca-Cola 0,33","2,50"),L(("Fanta naranja 0,33","Fanta arancia 0,33","Fanta orange 0.33"),"2,50"),L(("Fanta limón 0,33","Fanta limone 0,33","Fanta lemon 0.33"),"2,50"),L("Nestea","2,50")]),
 (("Cervezas","Birre","Beers"),[L("Ambar 33 cl","2,50"),L("Radler","2,50"),L("Moretti 1/3","4,00"),L("Nastro Azzurro 1/3","4,00")]),
]
