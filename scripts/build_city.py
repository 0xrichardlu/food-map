import unicodedata
"""Build src/data/cities/<city>.json from scan results.
Usage: python3 scripts/build_city.py <cityId> [--report]
Inputs: scripts/out/<city>.json (gmaps-scan), scripts/out/<city>-pick.json (select.py), scripts/out/michelin-levels.json
Rules: Google rating must be > 4.0, not closed, inside the city radius, Michelin names must match.
"""
import json, math, re, sys, urllib.parse
from select_lib import CENTERS, CITY_NAMES, PLZ, CAP, STATE, COUNTRY, POSTCODE_DIGITS  # noqa
CTRY = COUNTRY.get(sys.argv[1], 'DE')
FR = CTRY == 'FR'
NEWC = CTRY not in ('DE', 'FR')  # countries with a single 'local' cuisine category
def _area(s):  # UK outward area letters -> number ('SW' -> 19*27+23)
    return sum((ord(ch) - 64) * 27 ** i for i, ch in enumerate(reversed(s.upper())))
class _UK:
    R = re.compile(r'\b([A-Z]{1,2})\d[A-Z\d]? ?\d[A-Z]{2}\b')
    def search(self, a):
        m = self.R.search(a); return m and _Num(_area(m.group(1)))
class _IE:
    def search(self, a):
        m = re.search(r'\bD(\d{2}|6W)\b', a) or re.search(r'\bDublin (\d{1,2})\b', a)
        if m: return _Num(99 if m.group(1) == '6W' else int(m.group(1)))
        m = re.search(r'\b([AC-Y])(\d{2}) ?[A-Z0-9]{4}\b', a)  # Eircode routing key outside Dublin: 'T12' -> 8412
        return m and _Num(ord(m.group(1)) * 100 + int(m.group(2)))
class _MT:  # Maltese postcode 'VLT 1117' -> area letters as number
    R = re.compile(r'\b([A-Z]{3}) ?\d{4}\b')
    def search(self, a):
        m = self.R.search(a); return m and _Num(_area(m.group(1)))
class _Num:
    def __init__(self, v): self.v = str(v)
    def group(self, i): return self.v
PCRE = _UK() if CTRY == 'GB' else _IE() if CTRY == 'IE' else _MT() if CTRY == 'MT' else re.compile(r'\b(\d{3} ?\d{2})\b' if CTRY in ('CZ', 'SE', 'GR', 'FI', 'SK') else r'\b(\d{2}-\d{3})\b' if CTRY == 'PL' else r'\b(\d{%d})\b' % POSTCODE_DIGITS[CTRY])  # '110 00' / '00-950'
SAME = [c for c in PLZ if COUNTRY.get(c, 'DE') == CTRY]  # 4-digit postcodes overlap across countries (Wien 1010 / Bruxelles 1000)
# local cuisine per new country: Google 'kind' words, shop-name regex, review-topic regex
LOCAL = {
 'IT': (['italian', 'pizza', 'trattoria', 'osteria', 'roman', 'tuscan', 'venetian', 'neapolitan', 'sicilian', 'piedmontese', 'emilian', 'lombard', 'ligurian', 'apulian', 'sardinian', 'calabrian', 'pasta shop', 'piadineria', 'focacceria'],
        r'trattoria|osteria|ristorante|pizz|enoteca|taverna|hostaria|antica|da [a-z]', r'carbonara|cacio e pepe|amatriciana|gricia|risotto|ossobuco|lasagn|tortellini|tagliatelle|ragù|ragu|pizza|arancin|cannol|panelle|cicchett|bigoli|sarde|vitello tonnato|agnolotti|bistecca|ribollita|pappardelle|lampredotto|carciof|supplì|suppli|porchetta|cotoletta|mozzarella|burrata|pasta'),
 'ES': (['spanish', 'tapas', 'basque', 'catalan', 'andalusian', 'galician', 'asturian', 'valencian', 'paella', 'pintxo', 'castilian', 'canarian', 'cider bar', 'bodega', 'mediterranean', 'market cuisine', 'modern cuisine', 'seafood', 'rice restaurant', 'grill', 'asador', 'churreria', 'marisqueria'],
        r'taberna|tasca|bodega|meson|mesón|casa |bar [a-z]|cervecer|marisquer|asador|pintxo|freiduria|freiduría|arrocer', r'paella|tapas|jamón|jamon|croqueta|patatas bravas|tortilla|pintxo|pulpo|gambas|churro|salmorejo|gazpacho|cochinillo|bocadillo|calamares|txuleta|chuleta|bacalao|pimientos|fideuà|fideua|arroz|vermut|sangria|sangría|cava'),
 'NL': (['dutch', 'brown cafe', 'eetcafe', 'pancake', 'herring', 'gastropub', 'beer hall', 'brewpub', 'market cuisine', 'traditional', 'classic cuisine', 'modern cuisine', 'modern european', 'regional', 'country food', 'seafood'],
        r'eetcaf[eé]|bruin caf|pannenkoek|haring|proeflokaal|brouwerij|\bcaf[eé] [a-z]', r'bitterbal|stroopwafel|herring|haring|pancake|poffertje|kroket|croquette|stamppot|appeltaart|apple pie|dutch|kibbeling|frites|patat|rijsttafel'),
 'BE': (['belgian', 'brasserie', 'french', 'bistro', 'friterie', 'fry shop', 'beer hall', 'brewpub', 'flemish', 'gastropub', 'waffle', 'chocolate', 'market cuisine', 'traditional', 'classic cuisine', 'modern cuisine', 'modern european', 'regional', 'country food', 'seafood'],
        r'brasserie|estaminet|frit|frituur|bistro|taverne|staminee|brouwerij|\bchez\b|wafel|gaufre', r'moules|mussel|frites|fries|waffle|gaufre|wafel|carbonnade|stoofvlees|stew|waterzooi|vol-au-vent|stoemp|croquette|shrimp|chocolate|praline|beer|tripel|lambic|gueuze|kriek|speculoos|chicon|endive'),
 'CH': (['swiss', 'fondue', 'raclette', 'german', 'austrian', 'french', 'bistro', 'brasserie', 'beer hall', 'brewpub', 'tavern', 'gastropub'],
        r'zunfthaus|wirtschaft|gasthaus|gasthof|beiz|stübli|stubli|brasserie|café du|cafe du|bistrot|\bchez\b|kronenhalle|zeughauskeller|walliser|chalet', r'fondue|raclette|rösti|rosti|röschti|geschnetzelt|zürcher|zurich-style|älplermagronen|malakoff|filets de perche|perch|cordon bleu|schnitzel|bratwurst|cervelat|chocolate|wine|veal|leberli|capuns|pizokel'),
 'PT': (['portuguese', 'tasca', 'seafood', 'grill', 'churrasqueira', 'marisqueira', 'petiscos', 'traditional', 'market cuisine', 'modern cuisine', 'regional', 'mediterranean'],
        r'tasca|taberna|marisqueira|churrasqueira|cervejaria|casa |adega|petisc|tasquinha|pastelaria|confeitaria|bifana|francesinha', r'bacalhau|cod|sardine|sardinha|pastel de nata|custard tart|francesinha|bifana|polvo|octopus|caldo verde|ginjinha|port wine|vinho verde|amêijoas|clams|prego|arroz de marisco|seafood rice|cataplana|chouriço|tripas|leitão'),
 'CZ': (['czech', 'bohemian', 'pub', 'beer hall', 'brewpub', 'brewery', 'tavern', 'gastropub', 'traditional', 'modern cuisine', 'market cuisine', 'central european'],
        r'hosp|pivnice|pivovar|restaurace|lokál|lokal|u [a-zž]|kavárna|kavarna|bistro|jídelna', r'svíčková|svickova|goulash|guláš|gulas|knedlík|dumpling|pilsner|beer|pork knuckle|koleno|duck|kachna|schnitzel|řízek|trdelník|chimney cake|smažený sýr|fried cheese|tatarák|tartare|kulajda|sauerkraut'),
 'HU': (['hungarian', 'csárda', 'bistro', 'wine bar', 'traditional', 'modern cuisine', 'market cuisine', 'central european'],
        r'csárda|csarda|vendéglő|vendeglo|étterem|etterem|kifőzde|bisztró|bistro|cukrászda|kávéház|kavehaz|borbár', r'goulash|gulyás|gulyas|lángos|langos|paprikash|paprikás|chimney cake|kürtőskalács|kurtos|dobos|somlói|strudel|rétes|pörkölt|stew|tokaji|pálinka|palinka|halászlé|fish soup|stuffed cabbage|töltött|duck|libamáj|foie'),
 'DK': (['danish', 'nordic', 'scandinavian', 'smørrebrød', 'bakery', 'traditional', 'modern cuisine', 'market cuisine', 'new nordic', 'seafood'],
        r'smørrebrød|smorrebrod|kro|bageri|kaffe|bodega|vinbar|nordisk|nordic|hot dog|pølse', r'smørrebrød|smorrebrod|open sandwich|herring|sild|pastry|danish|cinnamon|kanelsnegl|frikadeller|meatball|flæskesteg|pork roast|pølse|hot dog|rye bread|rugbrød|aquavit|akvavit|stjerneskud|new nordic|fermented'),
 'SE': (['swedish', 'scandinavian', 'nordic', 'new nordic', 'traditional', 'modern cuisine', 'market cuisine', 'seafood'],
        r'krog|kvarter|bistro|husmans|matbar|fik|bageri|kaffe|nordisk|nordic', r'meatball|köttbullar|kottbullar|herring|sill|toast skagen|skagen|kanelbulle|cinnamon bun|cardamom|semla|gravlax|lingonberry|fika|smörgås|princess cake|prinsesstårta|reindeer|husmanskost|new nordic'),
 'NO': (['norwegian', 'scandinavian', 'nordic', 'new nordic', 'traditional', 'modern cuisine', 'market cuisine', 'seafood'],
        r'bistro|kro|bakeri|kaffe|nordisk|nordic|fisk|sjømat', r'salmon|laks|cod|torsk|klippfisk|reindeer|reinsdyr|brunost|brown cheese|kanelbolle|skillingsbolle|cinnamon bun|cardamom|fish soup|fiskesuppe|whale|lutefisk|lamb|fårikål|new nordic|king crab'),
 'PL': (['polish', 'pierogi', 'milk bar', 'traditional', 'modern cuisine', 'market cuisine', 'central european', 'eastern european'],
        r'pierogarnia|bar mleczny|karczma|gospoda|restauracja|bistro|zapiekank|cukiernia|piekarnia|wódka|wodka', r'pierogi|dumpling|żurek|zurek|bigos|kotlet|schabowy|placki|gołąbki|golabki|kiełbasa|kielbasa|zapiekanka|obwarzanek|pączki|paczki|barszcz|borscht|duck|kaczka|vodka|wódka|sernik|cheesecake'),
 'GR': (['greek', 'taverna', 'tavern', 'mediterranean', 'seafood', 'ouzeri', 'meze', 'souvlaki', 'gyro', 'traditional', 'modern cuisine', 'market cuisine', 'cretan'],
        r'taverna|ταβέρνα|ouzeri|ouzo|mezed|souvlak|gyro|psarotaverna|kafeneio|kafenio|bougatsa', r'souvlaki|gyros|moussaka|spanakopita|tzatziki|feta|horiatiki|greek salad|loukoumades|baklava|octopus|grilled fish|calamari|ouzo|retsina|dolmades|souvlaki|kebab|bougatsa|freddo|frappe|meze'),
 'HR': (['croatian', 'dalmatian', 'balkan', 'mediterranean', 'seafood', 'traditional', 'modern cuisine', 'market cuisine', 'istrian'],
        r'konoba|gostionica|restoran|bistro|pivnica|slastičarn|vinoteka|buregdžinica|pekara', r'peka|black risotto|crni rižot|squid ink|ćevapi|cevapi|burek|štrukli|strukli|pašticada|pasticada|octopus|hobotnica|grilled fish|oysters|ston|truffle|tartufi|fritule|rožata|prosciutto|pršut|cheese|paški|sarma'),
 'FI': (['finnish', 'scandinavian', 'nordic', 'new nordic', 'traditional', 'modern cuisine', 'market cuisine', 'seafood'],
        r'ravintola|bistro|kahvila|leipomo|kauppahalli|market hall|nordic|baari', r'salmon soup|lohikeitto|reindeer|poro|karelian|karjalanpiirakka|rye bread|ruisleipä|korvapuusti|cinnamon bun|cardamom|vendace|muikku|baltic herring|silakka|lingonberry|puolukka|meatball|lihapullat|new nordic|sauna'),
 'TR': (['turkish', 'anatolian', 'ottoman', 'kebab', 'meze', 'meyhane', 'seafood', 'mediterranean', 'traditional', 'modern cuisine', 'market cuisine', 'lokanta', 'balık'],
        r'lokanta|meyhane|kebap|kebab|ocakbaşı|ocakbasi|köfte|kofte|pide|lahmacun|börek|borek|baklava|tatlı|tatli|kahve|çay|balık|balik|dürüm|durum|simit|künefe|kunefe|mantı|manti', r'kebab|kebap|döner|doner|iskender|köfte|kofte|lahmacun|pide|meze|baklava|künefe|kunefe|simit|börek|borek|mantı|manti|balık ekmek|fish sandwich|turkish breakfast|kahvaltı|kahvalti|turkish coffee|türk kahvesi|turkish delight|lokum|raki|rakı|ayran|kokoreç|kokorec|midye|stuffed mussels|adana|urfa'),
 'SK': (['slovak', 'czech', 'central european', 'eastern european', 'traditional', 'modern cuisine', 'market cuisine', 'creative'],
        r'slovak|reštaurácia|restauracia|krčma|krcma|koliba|salaš|salas|hostinec|výčap|vycap|kaviareň|kaviaren|cukráreň|cukraren', r'slovak|garlic soup|cheese dumplings|potato pancake|bryndzové|bryndzove|halušky|halusky|pirohy|kapustnica|cesnaková|cesnakova|schnitzel|vyprážaný|vyprazany|lokše|lokse|bratislavské rožky|rozky|kofola|tatratea|goulash|guláš|gulas|dumplings'),
 'LV': (['latvian', 'baltic', 'eastern european', 'nordic', 'traditional', 'modern cuisine', 'market cuisine', 'creative'],
        r'latvia|krogs|restorāns|restorans|kafejnīca|kafejnica|bistro|beer|alus|central market', r'latvian|grey peas|pelēkie zirņi|pelekie zirni|rye bread|rupjmaize|rasols|sklandrausis|black balsam|balzams|herring|siļķe|silke|pīrāgi|pirāgi|pirags|kvass|kvas|smoked fish|beer'),
 'LT': (['lithuanian', 'baltic', 'eastern european', 'traditional', 'modern cuisine', 'market cuisine', 'creative'],
        r'lithuan|restoranas|užeiga|uzeiga|karčema|karcema|kavinė|kavine|bistro|alaus', r'lithuanian|cepelinai|zeppelin|šaltibarščiai|saltibarsciai|cold beetroot soup|kibinai|kugelis|šakotis|sakotis|vėdarai|vedarai|potato pancake|bulviniai|kepta duona|fried bread|garlic bread|beer'),
 'BG': (['bulgarian', 'balkan', 'eastern european', 'traditional', 'modern cuisine', 'market cuisine', 'grill', 'creative'],
        r'bulgar|механа|mehana|ресторант|restorant|kebapcheta|скара|skara|баничарница|banitsa|sladkarnitsa', r'bulgarian|banitsa|баница|shopska|шопска|kebapche|кебапче|kyufte|кюфте|tarator|таратор|moussaka|мусака|kavarma|каварма|lyutenitsa|лютеница|sirene|rakia|ракия|yogurt|кисело мляко|grill'),
 'RO': (['romanian', 'balkan', 'eastern european', 'traditional', 'modern cuisine', 'market cuisine', 'grill', 'creative'],
        r'romanian|românesc|romanesc|restaurant tradițional|traditional|cramă|crama|berărie|berarie|hanul|han |bistro|cofetărie|cofetarie|patiserie', r'romanian|sarmale|mici|mititei|ciorbă|ciorba|papanași|papanasi|mămăligă|mamaliga|polenta|tochitură|tochitura|cozonac|covrigi|zacuscă|zacusca|plum brandy|țuică|tuica|palinca|grill'),
 'BA': (['bosnian', 'balkan', 'traditional', 'modern cuisine', 'market cuisine', 'grill', 'creative'],
        r'bosnian|ćevabdžinica|cevabdzinica|aščinica|ascinica|buregdžinica|buregdzinica|restoran|kafana|slastičarna|slasticarna|baščaršija|bascarsija', r'bosnian|ćevapi|cevapi|burek|pita|begova|sogan dolma|klepe|japrak|baklava|tufahija|bosnian coffee|grill'),
 'ME': (['montenegrin', 'balkan', 'mediterranean', 'seafood', 'traditional', 'modern cuisine', 'market cuisine', 'grill'],
        r'montenegr|konoba|restoran|kafana|pekara', r'montenegrin|njeguški|njeguski|prosciutto|kačamak|kacamak|black risotto|crni rižot|octopus|seafood|mussels|ćevapi|cevapi|grill'),
 'AL': (['albanian', 'balkan', 'mediterranean', 'traditional', 'modern cuisine', 'market cuisine', 'grill'],
        r'albanian|tradicional|traditional|zgara|byrektore|furra|restorant|oda', r'albanian|tavë kosi|tave kosi|fërgesë|fergese|byrek|qofte|qofte|tave|raki|grill'),
 'CY': (['cypriot', 'greek', 'mediterranean', 'meze', 'taverna', 'seafood', 'traditional', 'modern cuisine', 'market cuisine'],
        r'cypriot|taverna|tavern|meze|psistaria|ouzeri|kafeneio', r'cypriot|meze|halloumi|souvla|souvlaki|kleftiko|sheftalia|loukoumades|commandaria|tavern'),
 'MK': (['macedonian', 'balkan', 'traditional', 'modern cuisine', 'market cuisine', 'grill'],
        r'macedon|kafana|механа|mehana|restoran|skara|скара|ресторан', r'macedonian|tavče|tavce|gravče|ajvar|pastrmajlija|kebapi|ćevapi|shopska|šopska|ohrid trout|grill'),
 'GE': (['georgian', 'traditional', 'modern cuisine', 'market cuisine', 'grill', 'caucasian'],
        r'georgian|khinkal|khachapur|sakhli|machakhela|ресторан|restaurant', r'georgian|khinkali|khachapuri|adjaruli|mtsvadi|pkhali|badrijani|lobio|churchkhela|chakapuli|ojakhuri|qvevri|kvevri|chacha|georgian wine'),
 'AM': (['armenian', 'traditional', 'modern cuisine', 'market cuisine', 'grill', 'caucasian', 'barbecue'],
        r'armenian|tavern|pandok|lavash|khorovats|ресторан|restaurant', r'armenian|khorovats|lavash|dolma|tolma|harissa|khash|gata|ghapama|armenian brandy|armenian wine|zhingyalov'),
 'MD': (['moldovan', 'moldavian', 'eastern european', 'traditional', 'modern cuisine', 'market cuisine', 'romanian'],
        r'moldov|restaurant|casa|crama|placinte|plăcinte|ресторан', r'moldovan|moldavian|placinte|plăcinte|mamaliga|mămăligă|zeama|sarmale|moldovan wine|grill'),
 'XK': (['albanian', 'kosovar', 'balkan', 'traditional', 'modern cuisine', 'market cuisine', 'grill'],
        r'albanian|kosov|tradicional|traditional|zgara|qebaptore|byrektore|furra|restorant|oda', r'albanian|kosovar|flija|flia|pite|byrek|qofte|qebapa|tavë|tave|pershut|raki|grill'),
 'EE': (['estonian', 'nordic', 'baltic', 'traditional', 'modern cuisine', 'market cuisine', 'creative'],
        r'kõrts|korts|trahter|kohvik|pubi|tavern', r'kiluvõileib|sprat|black bread|rye bread|leib|verivorst|blood sausage|mulgipuder|kama|herring|räim|elk|wild boar|kringel|vana tallinn|marzipan|smoked fish'),
 'LU': (['luxembourgish', 'french', 'traditional', 'modern cuisine', 'market cuisine', 'classic cuisine', 'creative'],
        r'brasserie|bistrot|bistro|wënzer|winstub|pâtisserie', r'judd mat gaardebounen|judd|kniddelen|bouneschlupp|gromperekichelcher|quetschentaart|rieslingspaschtéit|riesling pie|crémant|cremant|moselle|bouchée|feierstengszalot|wäinzoossiss'),
 'IS': (['icelandic', 'nordic', 'traditional', 'modern cuisine', 'seafood', 'market cuisine', 'creative'],
        r'fish market|fiskmarkað|kaffi|bakarí|bakari|hot dog|pylsur', r'lamb soup|kjötsúpa|plokkfiskur|fish stew|hot dog|pylsa|skyr|arctic char|cod|langoustine|humar|lobster soup|puffin|whale|rúgbrauð|rye bread|kleina|cinnamon bun|brennivín'),
 'MT': (['maltese', 'mediterranean', 'traditional', 'modern cuisine', 'market cuisine', 'seafood', 'creative', 'pastizzeria'],
        r'pastizz|ta[\' ]|il-|ftira|kantina|crystal palace', r'pastizz|rabbit|stuffat tal-fenek|fenek|ftira|lampuki|aljotta|bragioli|timpana|kinnie|cisk|gbejna|ġbejna|hobz|ħobż|qassatat|imqaret|ravjul|octopus|maltese'),
 'RS': (['serbian', 'balkan', 'traditional', 'modern cuisine', 'market cuisine', 'grill', 'creative'],
        r'kafana|restoran|roštilj|rostilj|pekara|ćevabdžinica|cevabdzinica|poslastičarnica', r'ćevapi|cevapi|pljeskavica|karađorđeva|karadjordjeva|sarma|kajmak|ajvar|burek|gibanica|proja|rakija|šopska|sopska|pasulj|prebranac|mućkalica|kafana|roštilj|grill'),
 'SI': (['slovenian', 'balkan', 'central european', 'traditional', 'modern cuisine', 'market cuisine', 'mediterranean'],
        r'gostilna|gostišče|gostisce|restavracija|bistro|kavarna|slaščičarna|vinoteka|pivnica|klobas', r'štruklji|struklji|potica|kranjska|carniolan sausage|idrija|žlikrofi|zlikrofi|jota|prekmurska|gibanica|ričet|burek|trout|postrv|truffle|kremšnita|cream cake|bled|teran|wine'),
 'GB': (['british', 'english', 'scottish', 'gastropub', 'pub', 'fish and chips', 'modern british', 'traditional', 'modern cuisine', 'market cuisine', 'seafood', 'steakhouse'],
        r'\bpub\b|tavern|arms\b|inn\b|chippy|fish (&|and) chips|chop house|pie (&|and) mash|bakery|café', r'fish (&|and) chips|sunday roast|roast beef|yorkshire pudding|pie|pie (&|and) mash|full english|english breakfast|haggis|scotch egg|sausage roll|bangers|beef wellington|afternoon tea|scone|sticky toffee|cream tea|ale|bitter|gin|whisky|crumpet|black pudding|jellied eel|bacon sandwich|bacon roll'),
 'IE': (['irish', 'british', 'gastropub', 'pub', 'fish and chips', 'traditional', 'modern cuisine', 'market cuisine', 'seafood', 'steakhouse'],
        r'\bpub\b|tavern|chipper|fish (&|and) chips|bakery|café', r'irish stew|guinness|fish (&|and) chips|full irish|irish breakfast|seafood chowder|chowder|soda bread|boxty|coddle|oysters|smoked salmon|black pudding|whiskey|colcannon|beef and guinness'),
 'AT': (['austrian', 'german', 'viennese', 'tyrolean', 'styrian', 'beisl', 'heuriger', 'wine tavern', 'coffee house', 'tavern', 'beer hall', 'brewpub', 'gastropub', 'schnitzel'],
        r'beisl|heurig|gasthaus|gasthof|wirtshaus|stüberl|stuberl|kaffeehaus|caf[eé] [a-z]|bräu|brau|keller|figlm|plachutta|weinhaus', r'schnitzel|tafelspitz|goulash|gulasch|apfelstrudel|strudel|sachertorte|kaiserschmarrn|knödel|dumpling|backhendl|wiener|käsespätzle|kasnocken|kaspressknödel|tiroler|beef broth|melange|pumpkin seed|kürbis|zwiebelrostbraten|boiled beef'),
}
from dishes import TRANS, WARN, KIND, WARN_EN, KIND_EN, LEVEL_EN, DRINK

ROOT = '/Users/richard/Projects/food-map'
city = sys.argv[1]
report = '--report' in sys.argv
lat0, lng0, R = CENTERS[city]
scan = json.load(open(f'{ROOT}/scripts/out/{city}.json'))
pick = json.load(open(f'{ROOT}/scripts/out/{city}-pick.json'))
mich = {('m-' + re.sub(r'[^a-z0-9]+', '-', m['name'].lower().encode('ascii', 'ignore').decode()).strip('-')[:26]): m for m in pick['michelin']}
picked = {x['sid']: x for items in pick['pick'].values() for x in items}
import os
EXP = f'{ROOT}/scripts/queries/{city}-extra.json'
extra = json.load(open(EXP)) if os.path.exists(EXP) else {}

def km(a, b): return 6371 * math.hypot(math.radians(a[0] - b[0]), math.radians(a[1] - b[1]) * math.cos(math.radians(a[0])))
def norm(s): return re.sub(r'[^a-z0-9]', '', s.lower().replace('ö', 'o').replace('ü', 'u').replace('ä', 'a').replace('é', 'e').replace('è', 'e'))

KIND_RULES = (
    ('chinese', ['chinese', 'hot pot', 'dim sum', 'cantonese', 'sichuan', 'taiwanese', 'uyghur', 'hong kong', 'shanghai', 'dumpling', 'noodle shop', 'malatang']),
    ('japanese', ['japanese', 'ramen', 'sushi', 'korean', 'vietnamese', 'thai', 'asian', 'indonesian', 'filipino', 'izakaya', 'udon', 'pho', 'malaysian', 'pan-asian']),
    ('french', ['french', 'bistro', 'brasserie', 'provençal', 'provencal', 'crêperie', 'creperie', 'niçoise', 'nicoise', 'lyonnaise', 'alsatian', 'savoyard', 'corsican']),
    ('world', ['sicilian', 'neapolitan', 'western', 'european', 'modern', 'fusion', 'international', 'fine dining', 'vegan', 'vegetarian', 'mediterran', 'tapas', 'pizza', 'italian', 'turkish', 'greek', 'lebanese', 'syrian', 'indian', 'pakistani', 'nepal', 'mexican', 'spanish', 'falafel', 'kebab', 'doner', 'hamburger', 'burger', 'steak', 'middle eastern', 'mediterranean', 'persian', 'afghan', 'portuguese', 'american', 'taco', 'seafood', 'fish', 'african', 'ethiopian', 'georgian', 'argentin', 'peruvian', 'balkan', 'croatian', 'israeli', 'arab']),
    ('german', ['brewpub', 'german', 'bavarian', 'beer hall', 'brewery', 'austrian', 'rhineland', 'westphalian', 'schnitzel', 'gastropub']),
    ('cafe', ['cafe', 'café', 'coffee', 'espresso', 'bakery', 'ice cream', 'dessert', 'patisserie', 'pastry', 'breakfast', 'brunch', 'tea house', 'cake', 'chocolate', 'gelato', 'confectionery', 'bagel', 'waffle']),
    ('bar', ['bar', 'cocktail', 'pub', 'beer garden', 'wine', 'lounge', 'beer', 'hookah', 'shisha']),
)
NAME_RULES = (
    ('french', r'bistrot|brasserie|bouillon|cr[êe]perie|\bchez\b|winstub|\bbouchon\b|estaminet'),
    ('german', r'brauhaus|brauerei|gaststätte|gasthaus|gaststaette|bierhaus|wirtshaus|stammhaus|kiepenkerl|hofbräu|paulaner'),
    ('chinese', r'china|chinese|uigur|uyghur|lagman|nudelhaus|noodle|panda|dim ?sum|中'),
    ('japanese', r'sushi|ramen|takumi|korea|seoul|kimbap|bibim|pho|viet|saigon|hanoi|thai|wok|asia|bento|sumo|izakaya|bunsik'),
    ('world', r'pizz|trattoria|ristorante|osteria|burger|taco|tapas|bodega|steak|grill|döner|doner|kebab|falafel|india|curry|greek|griech|syri|libanes|orient|alaturka|kapadokya|napoli'),
    ('cafe', r'caf[eé]|kaffee|coffee|röst|eis|bäckerei|backhaus|konditorei|patisserie|bakery|cake|torte'),
    ('bar', r'\bbar\b|pub|wein|whisk|cocktail|lounge'),
)
GENERIC = ('restaurant', 'snack bar', 'buffet restaurant', 'takeout restaurant', 'fast food restaurant', 'family restaurant', 'meal delivery', 'caterer', '')

def category(*a, **k):
    if NEWC:
        kind, mlevel, name = (a + ('', None, ''))[:3]
        kw, nrx, trx = LOCAL[CTRY]
        if mlevel and any(x in mlevel for x in ('一星', '二星', '三星')): return 'fine'
        c = _category(*a, **k)
        kl, nl = (kind or '').lower(), (name or '').lower()
        if any(w in kl for w in kw): return 'local'
        r = _newc_cat(c, kl, nl, kw, nrx, trx, *a, **k)
        if r == 'local' and CTRY in NEWC2:  # a generic 'Restaurant' found by a local query can still be Italian, Spanish, American...
            t = ' '.join(k.get('topics') or (a[4] if len(a) > 4 else ())).lower()
            nat = NEWC2[CTRY]
            if re.search(r'\bpizza \((\d{3,}|[5-9]\d)\)', t) and not re.search(nat + r'\w* (food|cuisine)', t): return 'world'
            if not re.search(nat + r'\w* (food|cuisine)', t) and re.search(r'italian food|italian cuisine|spanish food|spanish cuisine|paella|mexican|quesadilla|philly|tacos|american food|indian|curry|paneer|wood.fired', t): return 'world'
            if not re.search(nat + '|' + trx, t) and re.search(r'italian|spanish|paella|pasta|pizza|carbonara|risotto|tiramisu|burger|quesadilla|taco|mexican|philly|mac and cheese|french', t): return 'world'
        return r
    c = _category(*a, **k)
    if FR and c == 'german': return 'bar' if re.search(r'brew|beer|pub', (a[0] or '').lower()) else 'world'
    if not FR and c == 'french': return 'world'
    return c

NEWC2 = {'SK': 'slovak', 'LV': 'latvian', 'LT': 'lithuanian', 'BG': 'bulgarian', 'RO': 'romanian', 'BA': 'bosnian', 'ME': 'montenegrin', 'AL': 'albanian', 'XK': 'kosovar', 'CY': 'cypriot', 'MK': 'macedonian', 'GE': 'georgian', 'AM': 'armenian', 'MD': 'moldovan'}

def _newc_cat(c, kl, nl, kw, nrx, trx, *a, **k):
    if True:
        nat = {'SK': 'slovak', 'LV': 'latvian', 'LT': 'lithuanian', 'BG': 'bulgarian', 'RO': 'romanian', 'BA': 'bosnian', 'ME': 'montenegrin', 'AL': 'albanian', 'XK': 'kosovar', 'CY': 'cypriot', 'MK': 'macedonian', 'GE': 'georgian', 'AM': 'armenian', 'MD': 'moldovan'}.get(CTRY)
        if nat and (kl in GENERIC or re.search(r'pub|european|grill|beer|brew', kl)) and re.search(nat + r'\w* (food|cuisine|dish|beer)', ' '.join(k.get('topics') or (a[4] if len(a) > 4 else ())).lower()): return 'local'
        if kl not in GENERIC and c not in ('german', 'french'): return c  # Google says it's another cuisine / a café / a bar
        foreign = re.search(r'indian|indiano|corean|korea|cines|chinese|giappon|japan|sushi|ramen|thai|viet|argentin|mexic|messic|peru|vegan|burger|kebab|libanes|lebanes|greek|grec|turk|sichuan|wok|poke|hindu|nepal|afric|etiop|ethiop|brazil|cuban|syri|persian|asia', nl)
        if re.search(nrx, nl) and not foreign: return 'local'
        if c == 'french' and CTRY in ('SK', 'LV', 'LT', 'BG', 'RO', 'BA', 'ME', 'AL', 'XK', 'CY', 'MK', 'GE', 'AM', 'MD'):  # 'Bistro' says nothing about the cuisine here
            return 'japanese' if re.search(r'\bpho\b|vietnam|sushi|ramen|thai|asian|korean', ' '.join(a[4] if len(a) > 4 else ()).lower()) else 'world'
        if c in ('german', 'french'): return 'local' if CTRY in ('CH', 'AT', 'BE', 'SK', 'LV', 'LT', 'BG', 'RO', 'BA', 'ME', 'AL', 'XK', 'MK', 'MD') else 'world'
        if c == 'world' and kl in GENERIC and re.search(trx, ' '.join(k.get('topics') or (a[4] if len(a) > 4 else ())).lower()): return 'local'
        return c

def _category(kind, mlevel, name='', fallback='world', topics=()):
    if mlevel and ('一星' in mlevel or '二星' in mlevel or '三星' in mlevel): return 'fine'
    k = (kind or '').lower(); n = name.lower()
    if k not in GENERIC:
        for cat, words in KIND_RULES:
            if any(w in k for w in words): return cat
    for cat, rx in NAME_RULES:
        if re.search(rx, n): return cat
    t = ' '.join(topics).lower()
    if FR and re.search(r'confit|duck|escargot|steak frites|tartare|boeuf bourguignon|bourguignon|coq au vin|onion soup|crêpe|crepe|galette|bouillabaisse|socca|ratatouille|cassoulet|foie gras|souffl|bouchon|quenelle|tarte flamb|flammekueche|choucroute|fondue|raclette|tartiflette|pintxo|andouillette|welsh', t): return 'french'
    if not FR and re.search(r'schnitzel|haxe|pork knuckle|sauerbraten|currywurst|roulade|spätzle|spaetzle|kaiserschmarr|potato pancake|reibekuchen|fried potatoes|pan-fried potatoes|bratwurst|kölsch|altbier|pils|goulash|venison|cordon bleu', t): return 'german'
    if re.search(r'cake|coffee|cappuccino|croissant|waffle|ice cream|breakfast|brunch', t): return 'cafe'
    if re.search(r'momo|dumpling|noodle|kimchi|sushi|curry', t): return 'japanese' if not re.search(r'curry|tikka|naan', t) else 'world'
    if fallback == 'bar' and re.search(r'cocktail|wine|whisk|gin|beer', t): return 'bar'
    return fallback if fallback in ('german', 'french', 'local', 'cafe', 'bar') else 'world'

def price(s, mmeta):
    if mmeta:
        m = re.match(r'(€+)', mmeta)
        if m: return m.group(1)
    if not s: return '€€'
    nums = [int(x) for x in re.findall(r'\d+', s)]
    hi = nums[-1] if nums else 30
    return '€' if hi <= 20 else '€€' if hi <= 40 else '€€€' if hi <= 80 else '€€€€'

def parse_topic(t):
    m = re.match(r'(.+?) \((\d+)\)$', t)
    return (m.group(1).strip(), int(m.group(2))) if m else (t, 0)

CAT_FIX = {('marbella', 'Restaurante Chino CASA MIAO MIAO'): 'chinese', ('marbella', 'The Charrúa Steakhouse'): 'world', ('marbella', 'La Costa Da Michele'): 'world',
           ('marbella', 'La Dolce Vita - Chiringuito Marbella'): 'world', ('marbella', 'COYA Marbella'): 'world', ('marbella', 'Luxalad Salad Bar Marbella'): 'world',
           ('marbella', 'La Cabrera Marbella'): 'world', ('marbella', 'Maraboo Marbella'): 'world', ('marbella', 'Zozoï'): 'world', ('bolzano', 'Pizzeria Kebab Mezopotamia'): 'world',
           ('cardiff', 'GOODBGR'): 'world', ('cardiff', 'The New York Deli'): 'world', ('cardiff', 'Maison de Bœuf'): 'world', ('leeds', 'JAMROCK LEEDS'): 'world',
           ('lodz', 'Kaukaz – Restauracja Ormiańska'): 'world', ('lodz', 'GeoHouse'): 'world', ('aveiro', 'Nuestra Tierra'): 'world', ('aveiro', 'Sweet Workshop'): 'cafe',
           ('logrono', 'Mr Griego'): 'world', ('gijon', 'Ron Damón Latin Street Food & Bar'): 'world', ('guimaraes', 'Picanha Sal E Brasa'): 'world', ('caceres', 'Bar restaurante El Halcón Milenario Drinks & Games'): 'bar',
           ('olomouc', 'The BLACK STUFF Irish Pub & Whisky Bar'): 'bar', ('olomouc', 'Bistro Mercato per tutti'): 'world', ('pecs', 'Balkán Bisztró'): 'world',
           ('klaipeda', 'Fabrique laipiojimo ir bendradarbystės erdvė'): 'cafe', ('klaipeda', 'Saldusis Biskvitas'): 'cafe', ('nottingham', 'Turtle Bay'): 'world', ('swansea', 'El Pescador Restaurant'): 'world', ('exeter', 'German Doner Kebab (GDK)'): 'world', ('plymouth', 'Salumi Bar And Eatery'): 'world', ('southampton', 'Woosabi'): 'world', ('leicester', 'Shrimp & Co Leicester'): 'world', ('leicester', 'Prawn Theory Leicester'): 'world', ('leicester', 'Jimmys Killer Prawns Leicester'): 'world', ('portsmouth', 'Spinnaker Tower'): 'cafe'}
NOPLZ_OK = {'kotor': r'Kotor|Dobrota|Muo|Prčanj|Prcanj', 'budva': r'Budva|Bečići|Becici|Rafailovići', 'maribor': r'Maribor', 'mostar': r'Mostar', 'ohrid': r'Ohrid|Охрид', 'chisinau': r'Chișinău|Chisinau|Кишинёв|Кишинев', 'batumi': r'Batumi|ბათუმი|Батуми', 'tbilisi': r'Tbilisi|თბილისი|Тбилиси', 'yerevan': r'Yerevan|Երևան|Ереван', 'skopje': r'Skopje|Скопје', 'santorini': r'Santorini|Thira|Fira|Oia|Imerovigli|Firostefani|Kamari|Perissa|Pyrgos|Megalochori|Σαντορίνη', 'rovinj': r'Rovinj|Rovigno', 'bodrum': r'Bodrum|Gümbet|Yalıkavak|Türkbükü|Gündoğan|Bitez', 'corfu': r'Corfu|Kerkyra|Κέρκυρα', 'chania': r'Chania|Χανιά', 'rhodes': r'Rhodes|Rodos|Ρόδος', 'ibiza': r'Ibiza|Eivissa', 'matera': r'Matera', 'siracusa': r'Siracusa|Ortigia', 'pontadelgada': r'Ponta Delgada', 'pristina': r'Prishtin|Pristina|Priština', 'mykonos': r'Mykonos|Mikonos|Μύκονος|Ornos|Psarou|Platis Gialos|Ano Mera', 'nafplio': r'Nafplio|Nafplion|Ναύπλιο', 'evora': r'Évora|Evora', 'prizren': r'Prizren', 'taormina': r'Taormina', 'pula': r'Pula|Pola', 'paphos': r'Paphos|Pafos|Πάφος|Kato Paphos'}
untranslated = {}
shops = []
for sid, r in scan.items():
    if not r or not r.get('rating') or not r.get('lat'): continue
    is_m = sid in mich
    m = mich.get(sid)
    if is_m:  # Michelin lookups were by name: require the name to match
        a, b = norm(m['name']), norm(r['name'] or '')
        if not (a[:6] in b or b[:6] in a): continue
    elif sid in extra:
        if extra[sid].get('match') and norm(extra[sid]['match'])[:8] not in norm(r['name'] or ''): continue  # Google hit is a different shop
        if extra[sid].get('match') and (r.get('count') or 0) < 50: continue  # too few reviews to trust
    elif sid not in picked: continue
    elif km((r['lat'], r['lng']), (picked[sid]['lat'], picked[sid]['lng'])) > 0.5: continue  # search hit a different shop
    if r['rating'] <= 4.0 or r.get('closed'): continue
    if re.search(r'catering|baristakurs|cloud kitchen|museum|health|sports club|hochzeitstorten|maschinen|party box|karaoke|escape|rotes kreuz|drk-|experience world|topgolf|crazy golf|innside by meli|opernhaus|kabarett|domino.s pizza|lieferservice|delikatessen|feinkost|\\bhotel\\b|ophtalmo|clinique|m[ée]dical|novotel|\\bibis\\b', (r['name'] or '').lower()) or re.search(r'caterer|museum|gym|store|supermarket|grocery|wedding|pool hall|bowling|event venue|night club|entertainment|hotel|school|supplier|^park$|barbecue area|function room|wholesaler|tourism|event management|pottery|theater|theatre|karaoke|opera|cabaret|comedy club|massage|\\bspa\\b|beauty|salon', (r.get('kind') or '').lower()):
        if sid not in extra: continue
    if km((r['lat'], r['lng']), (lat0, lng0)) > R + (6 if is_m or sid in extra else 0): continue
    plz = PCRE.search(r.get('address') or '')
    if is_m and plz and not any(a <= int(re.sub(r'[ -]', '', plz.group(1))) <= b for a, b in PLZ[city]):  # suburban Michelin pick: keep it in one city only
        p = int(re.sub(r'[ -]', '', plz.group(1)))
        if any(any(a <= p <= b for a, b in PLZ[c]) for c in SAME if c != city): continue  # it belongs to another city on the map
        if min(SAME, key=lambda c: km((r['lat'], r['lng']), CENTERS[c][:2])) != city: continue  # nearer to another city
    if not is_m and not plz and city in NOPLZ_OK and re.search(NOPLZ_OK[city], r.get('address') or ''): plz = re.match(r'(\d+)', str(PLZ[city][0][0]))  # small towns where Google often omits the postcode
    if not is_m and not (sid in extra and 'match' not in extra[sid]) and not (plz and any(a <= int(re.sub(r'[ -]', '', plz.group(1))) <= b for a, b in PLZ[city])): continue  # e.g. Herne/Mülheim shop in a neighbour's search
    level = m['level'] if m else None
    cat = category(r.get('kind'), level, r['name'] or '', picked[sid]['cat'] if sid in picked and not is_m else extra.get(sid, {}).get('cat', 'world'), r.get('topics', []))
    cat = CAT_FIX.get((city, unicodedata.normalize('NFC', re.split(r' \| | • ', r['name'] or '')[0].strip())), cat)  # hand fixes where Google gives no cuisine
    topics = [parse_topic(t) for t in r.get('topics', [])]
    food = [(TRANS[t.lower()], n, t) for t, n in topics if t.lower() in TRANS]
    for t, n in topics:
        if t.lower() not in TRANS and t.lower() not in WARN: untranslated[t.lower()] = untranslated.get(t.lower(), 0) + n
    seen = set(); dishes = []
    for zh, n, en in food:
        if zh in seen or zh is None: continue
        if cat not in ('bar', 'german', 'french', 'local') and zh in DRINK: continue
        seen.add(zh); dishes.append({'name': zh, 'nameEn': en[:1].upper() + en[1:], 'must': len(dishes) < 2 and n >= 8})
    dishes = dishes[:5]
    warns, warnsEn = [], []
    for t, n in topics:
        w = WARN.get(t.lower())
        if w and w not in warns and n >= 3: warns.append(w); warnsEn.append(WARN_EN[w])
    kind_en = {'한식당': 'Korean restaurant', '中菜館': 'Chinese restaurant', '中餐馆': 'Chinese restaurant'}.get(r.get('kind') or '', r.get('kind') or '')
    kind_zh = KIND.get(kind_en.lower(), kind_en)
    if m:
        mkind = (m['meta'] or '').split('·')[-1].strip()
        mk = mkind.split(' ')[0] if mkind.lower() not in KIND else mkind
        kind_zh = KIND.get(mkind.lower(), kind_zh or mkind)
        kind_en = KIND_EN.get(kind_zh, kind_en or mkind)
    if not dishes:
        dishes = [{'name': '品鉴套餐', 'nameEn': 'Tasting menu', 'must': True}] if cat == 'fine' else [{'name': '招牌菜（看谷歌评论高频词）', 'nameEn': 'House specialties (see Google review topics)', 'must': False}]
    top = '、'.join(d['name'] for d in dishes[:3]); topEn = ', '.join(d['nameEn'] for d in dishes[:3])
    note = (f"{level.replace(' 2026', '')}，" if level else '') + (f"谷歌评论常提到：{top}" if food else f"谷歌 {r['rating']} 分（{r['count']:,} 条评价）")
    noteEn = (f"{LEVEL_EN[level]}. " if level else '') + (f"Google reviewers often mention: {topEn}" if food else f"Google {r['rating']} ({r['count']:,} reviews)")
    addr = (r.get('address') or '').replace(', Germany', '').replace(', Deutschland', '').replace(', France', '').replace(', Monaco', '')
    nm = re.split(r' \| | • ', r['name'])[0].strip()
    zh = ''
    mz = re.search(r'[（(]?([\u4e00-\u9fff][\u4e00-\u9fff\w]*)[）)]?', nm)
    if mz:  # Google name carries a Chinese name: move it to nameZh
        zh = re.sub(r'(杜塞|科隆|波恩|埃森)?店$', '', mz.group(1)); zh = '' if zh in ('食堂', '餐厅', '中餐') else zh; nm = (nm[:mz.start()] + nm[mz.end():]).strip(' -–（()）')
    shops.append({
        'id': sid, 'name': nm, 'nameZh': zh, 'category': cat, 'cuisine': kind_zh or '餐厅', 'address': addr,
        'lat': r['lat'], 'lng': r['lng'], 'price': price(r.get('price'), m and m['meta']), 'dishes': dishes,
        'note': note, 'warn': '；'.join(warns) or None, 'tip': None, 'michelin': level,
        'en': {'cuisine': re.sub(r'\s+restaurant$', '', kind_en or '', flags=re.I) or 'Restaurant', 'note': noteEn, 'warn': '; '.join(warnsEn) or None, 'tip': None, 'michelin': LEVEL_EN.get(level)},
        'google': {'rating': r['rating'], 'count': r['count'], 'checked': '2026-12', 'topics': r.get('topics', []),
                   'url': 'https://www.google.com/maps/search/?api=1&query=' + urllib.parse.quote(f"{nm} {addr}")},
        'xhs': {'summary': None, 'mentions': [], 'checked': None,
                'searchUrl': 'https://www.xiaohongshu.com/search_result?keyword=' + urllib.parse.quote(f"{CITY_NAMES[city][0]} {nm}")},
    })

seen_keys, uniq = set(), []
for x in sorted(shops, key=lambda x: 0 if x['michelin'] else 1 if x['id'] in extra else 2):  # Michelin entry wins, then Xiaohongshu picks
    nk = norm(re.sub(r'^(restaurant|ristorante|gasthaus|gaststätte|café|cafe|bistro|bar)\s+', '', x['name'].lower()))[:10]  # 'Restaurant X' vs 'Restaurant Y' are different shops
    key = (nk, round(x['lat'], 3), round(x['lng'], 3))
    if key in seen_keys or nk in {k[0] for k in seen_keys if abs(k[1] - round(x['lat'], 3)) < 0.002}: continue
    seen_keys.add(key); uniq.append(x)
shops = uniq
# keep Michelin stars + Bib; at most 6 "recommended"; cap 40 overall
def sc(s): return (s['google']['rating'] * s['google']['count'] + 4.3 * 250) / (s['google']['count'] + 250)
must = [s for s in shops if s['id'] in extra]
shops = [s for s in shops if s['id'] not in extra]
star = [s for s in shops if s['michelin'] and '推荐' not in s['michelin']]
if len(star) > 40:  # Paris: keep every 2-3 star, the best 1-star and Bib so it isn't mostly fine dining
    one = sorted([s for s in star if '一星' in s['michelin']], key=sc, reverse=True)[:25]
    bib = sorted([s for s in star if '必比登' in s['michelin']], key=sc, reverse=True)[:10]
    star = [s for s in star if '二星' in s['michelin'] or '三星' in s['michelin']] + one + bib
rec = sorted([s for s in shops if s['michelin'] and '推荐' in s['michelin']], key=sc, reverse=True)[:6 if CAP[city] >= 100 else 4]
rest = sorted([s for s in shops if not s['michelin']], key=sc, reverse=True)
# fill remaining slots round-robin over categories so beer halls, Chinese etc. aren't crowded out
slots = CAP[city] - len(star) - len(rec)
bycat = {}
for x in rest: bycat.setdefault(x['category'], []).append(x)
order = (['french', 'cafe', 'world', 'japanese', 'chinese', 'bar', 'fine'] if FR else ['local', 'local', 'cafe', 'world', 'local', 'japanese', 'bar', 'chinese', 'fine'] if NEWC else ['german', 'japanese', 'world', 'chinese', 'cafe', 'bar', 'fine'])
chosen = []
while len(chosen) < slots and any(bycat.values()):
    for c in order:
        if bycat.get(c) and len(chosen) < slots: chosen.append(bycat[c].pop(0))
final = must + star + rec + chosen
for x in must:  # hand-written notes for user-requested shops
    e = extra[x['id']]
    if e.get('note'): x['note'] = e['note']; x['en']['note'] = e.get('noteEn', x['en']['note'])
    if e.get('warn'): x['warn'] = e['warn']; x['en']['warn'] = e.get('warnEn')
    if e.get('xhs'): x['xhs']['summary'] = e['xhs']; x['xhs']['checked'] = '2026-12'; x['en']['xhsSummary'] = 'Recommended in popular Xiaohongshu notes'
final.sort(key=lambda s: ['fine', 'local', 'french', 'german', 'chinese', 'japanese', 'world', 'cafe', 'bar'].index(s['category']))
data = {'id': city, 'name': CITY_NAMES[city][0], 'nameEn': CITY_NAMES[city][1], 'state': STATE[city], 'country': COUNTRY.get(city, 'DE'), 'updated': '2026-12-22', 'minRating': 4.0,
        'sources': ['Google Maps', 'MICHELIN Guide 2026'], 'shops': final}
if city == 'duesseldorf':
    cur = json.load(open(f'{ROOT}/src/data/cities/duesseldorf.json'))
    keep = set(json.load(open(f'{ROOT}/scripts/duesseldorf-base.json')))  # the 68 hand-curated shops
    base = [x for x in cur['shops'] if x['id'] in keep]
    have = {norm(x['name'])[:10] for x in base}
    cur['shops'] = base + [x for x in final if norm(x['name'])[:10] not in have]
    ids = set()
    for x in cur['shops']:
        while x['id'] in ids: x['id'] = 'g-' + x['id']
        ids.add(x['id'])
    data = cur; final = cur['shops']
json.dump(data, open(f'{ROOT}/src/data/cities/{city}.json', 'w'), ensure_ascii=False, indent=1)
from collections import Counter
print(city, len(final), dict(Counter(s['category'] for s in final)))
if report:
    for s in final: print(' ', s['category'], '|', s['name'], s['google']['rating'], '|', s['cuisine'], '|', ' · '.join(d['name'] for d in s['dishes']), '|', s['warn'] or '')
    print('UNTRANSLATED', sorted(untranslated.items(), key=lambda x: -x[1])[:80])
