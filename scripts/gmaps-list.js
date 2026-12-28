// Run via scripts/list.sh <cityId> "<City name for search>". Collects Google Maps search-result lists per category.
// Writes scripts/out/<city>-list.json  { cat: [{name, rating, count, href, lat, lng, text}] }
const ROOT = "/Users/richard/Projects/food-map/scripts";
const CITY = "__CITY__", CNAME = "__CNAME__", COUNTRY = "__COUNTRY__";
const fs = await import("node:fs/promises");
const OUT = `${ROOT}/out/${CITY}-list.json`;
let out = {}; try { out = JSON.parse(await fs.readFile(OUT, "utf8")); } catch {}
const CATS = {
  german: ["Brauhaus", "traditionelles deutsches Restaurant"],
  chinese: ["chinesisches Restaurant", "Hot Pot", "Dim Sum"],
  japanese: ["japanisches Restaurant Ramen Sushi", "koreanisches Restaurant", "vietnamesisches Restaurant", "thailändisches Restaurant"],
  world: ["italienisches Restaurant Pizza", "Burger", "libanesisch syrisch Restaurant", "indisches Restaurant", "spanisch Tapas"],
  cafe: ["Specialty Coffee Café", "Bäckerei Konditorei", "Brunch Frühstück", "Eiscafé"],
  bar: ["Cocktailbar", "Weinbar", "Craft Beer Bar"],
  // round 2
  german2: ["Biergarten", "Schnitzel Restaurant", "regionale Küche Gasthaus"],
  chinese2: ["Sichuan Restaurant", "Nudeln chinesisch", "Taiwanesisch Bubble Tea"],
  japanese2: ["Izakaya", "Udon Donburi", "Korean BBQ", "Indonesisch Malaysisch"],
  world2: ["türkisches Restaurant", "griechisches Restaurant", "persisches afghanisches Restaurant", "mexikanisches Restaurant", "Steakhouse", "Fischrestaurant Meeresfrüchte", "veganes Restaurant", "Döner", "französisches Bistro", "portugiesisch", "äthiopisch afrikanisch"],
  cafe2: ["Frühstückscafé", "Patisserie Torten", "Rösterei Kaffee"],
  bar2: ["Rooftop Bar", "Speakeasy", "Gin Bar Whisky Bar"],
};
if (COUNTRY === "FR") {  // France: French/English terms, local cuisine first
  for (const k of Object.keys(CATS)) delete CATS[k];
  Object.assign(CATS, {
    french: ["bistrot", "brasserie", "traditional French restaurant"],
    chinese: ["Chinese restaurant", "Hot Pot", "Dim Sum"],
    japanese: ["Japanese restaurant ramen sushi", "Korean restaurant", "Vietnamese restaurant", "Thai restaurant"],
    world: ["Italian restaurant pizza", "burger", "Lebanese restaurant", "Indian restaurant", "seafood restaurant"],
    cafe: ["boulangerie", "pâtisserie", "specialty coffee", "brunch", "glacier"],
    bar: ["cave à vin wine bar", "cocktail bar"],
    french2: ["bouillon", "crêperie", ({ nice: "socca cuisine niçoise", lyon: "bouchon lyonnais", rouen: "cuisine normande", grenoble: "gratin dauphinois cuisine dauphinoise", nancy: "quiche lorraine cuisine lorraine", nimes: "brandade cuisine provençale", strasbourg: "winstub alsacienne", colmar: "winstub alsacienne", bordeaux: "bar à vin bordelais", lille: "estaminet", toulouse: "cassoulet", annecy: "fondue savoyarde", dijon: "cuisine bourguignonne", reims: "bar à champagne", biarritz: "pintxos", nantes: "crêperie bretonne galette", rennes: "galette saucisse crêperie", saintmalo: "fruits de mer huîtres", montpellier: "cuisine languedocienne", carcassonne: "cassoulet", tours: "cuisine tourangelle", chamonix: "fondue savoyarde", antibes: "cuisine niçoise" })[CITY] || "cuisine provençale", "néo-bistrot"],
    chinese2: ["Sichuan restaurant", "Chinese noodles", "bubble tea"],
    japanese2: ["izakaya", "udon", "Korean BBQ", "Cambodian Laotian restaurant"],
    world2: ["Moroccan couscous", "Greek restaurant", "Mexican restaurant", "steakhouse", "vegan restaurant", "Spanish tapas", "Italian trattoria", "Middle Eastern restaurant", "Peruvian restaurant", "African restaurant"],
    cafe2: ["chocolatier", "salon de thé", "coffee roaster"],
    bar2: ["rooftop bar", "speakeasy", "craft beer bar"],
  });
}
// other countries: one 'local' category (local cuisine first), English queries with local words
const SHARED = {
  chinese: ["Chinese restaurant", "Hot Pot", "Dim Sum"],
  japanese: ["Japanese restaurant ramen sushi", "Korean restaurant", "Vietnamese restaurant", "Thai restaurant"],
  chinese2: ["Sichuan restaurant", "Chinese noodles", "bubble tea"],
  japanese2: ["izakaya", "udon", "Korean BBQ", "Indonesian Malaysian restaurant"],
  bar2: ["rooftop bar", "speakeasy", "craft beer bar"],
};
const MORE = {
  IT: { local: ["trattoria", "osteria", "pizzeria", "traditional Italian restaurant"], local2: ["enoteca wine bar", "pasta fresca", "street food", "aperitivo"],
        world: ["burger", "Japanese fusion", "Middle Eastern restaurant", "Indian restaurant", "seafood restaurant"], world2: ["steakhouse", "vegan restaurant", "Mexican restaurant", "Greek restaurant", "Peruvian restaurant", "African restaurant"],
        cafe: ["bar caffè espresso", "pasticceria", "gelateria", "specialty coffee", "brunch"], cafe2: ["cornetto colazione", "cioccolateria", "panificio forno"], bar: ["cocktail bar", "wine bar"] },
  ES: { local: ["tapas bar", "traditional Spanish restaurant", "taberna", "paella restaurant"], local2: ["marisquería seafood", "vermut bar", "asador grill", "churrería"],
        world: ["Italian restaurant pizza", "burger", "Lebanese restaurant", "Indian restaurant", "Japanese fusion"], world2: ["Mexican restaurant", "Peruvian restaurant", "vegan restaurant", "Argentinian steakhouse", "Greek restaurant", "Moroccan restaurant"],
        cafe: ["specialty coffee", "pastelería", "brunch", "heladería"], cafe2: ["panadería", "chocolatería churros", "breakfast café"], bar: ["cocktail bar", "wine bar"] },
  NL: { local: ["Dutch restaurant", "eetcafé", "brown café", "pancake restaurant"], local2: ["herring stand", "proeflokaal", "Indonesian rijsttafel", "bistro"],
        world: ["Italian restaurant pizza", "burger", "Middle Eastern restaurant", "Indian restaurant", "Surinamese restaurant"], world2: ["steakhouse", "vegan restaurant", "Mexican restaurant", "Turkish restaurant", "Ethiopian restaurant", "French restaurant"],
        cafe: ["specialty coffee", "bakery", "brunch", "apple pie café"], cafe2: ["ice cream", "stroopwafel", "patisserie"], bar: ["cocktail bar", "wine bar", "craft beer bar"] },
  BE: { local: ["Belgian restaurant", "brasserie", "friterie frituur", "estaminet"], local2: ["moules frites", "waffles", "Belgian beer café", "chocolatier"],
        world: ["Italian restaurant pizza", "burger", "Lebanese restaurant", "Indian restaurant", "Congolese African restaurant"], world2: ["steakhouse", "vegan restaurant", "Turkish restaurant", "Greek restaurant", "Moroccan restaurant", "seafood restaurant"],
        cafe: ["specialty coffee", "bakery", "brunch", "patisserie"], cafe2: ["ice cream", "tea room", "speculoos"], bar: ["cocktail bar", "wine bar"] },
  CH: { local: ["Swiss restaurant", "fondue restaurant", "traditional restaurant", "brasserie"], local2: ["raclette", "Zunfthaus Beiz", "rösti", "bistro"],
        world: ["Italian restaurant pizza", "burger", "Lebanese restaurant", "Indian restaurant", "seafood restaurant"], world2: ["steakhouse", "vegetarian restaurant", "Turkish restaurant", "Mexican restaurant", "Greek restaurant", "Spanish tapas"],
        cafe: ["specialty coffee", "bakery confiserie", "brunch", "chocolate shop"], cafe2: ["ice cream", "tea room", "patisserie"], bar: ["cocktail bar", "wine bar"] },
  AT: { local: ["Austrian restaurant", "Beisl Gasthaus", "Wiener Schnitzel", "traditional coffee house"], local2: ["Heuriger wine tavern", "Tafelspitz", "Würstelstand", "Konditorei"],
        world: ["Italian restaurant pizza", "burger", "Middle Eastern restaurant", "Indian restaurant", "Balkan restaurant"], world2: ["steakhouse", "vegan restaurant", "Turkish restaurant", "Mexican restaurant", "Greek restaurant", "seafood restaurant"],
        cafe: ["specialty coffee", "bakery", "brunch", "ice cream"], cafe2: ["patisserie", "breakfast café", "chocolate"], bar: ["cocktail bar", "wine bar", "craft beer bar"] },
  PT: { local: ["traditional Portuguese restaurant", "tasca", "marisqueira seafood", "churrasqueira grill"], local2: ["pastelaria pastel de nata", "petiscos", "bifana prego", "wine bar vinho"],
        world: ["Italian restaurant pizza", "burger", "Indian restaurant", "Brazilian restaurant", "Japanese fusion"], world2: ["steakhouse", "vegan restaurant", "Mexican restaurant", "Mozambican Cape Verdean restaurant", "Middle Eastern restaurant", "Goan restaurant"],
        cafe: ["specialty coffee", "pastelaria", "brunch", "gelataria"], cafe2: ["padaria bakery", "breakfast café", "tea house"], bar: ["cocktail bar", "wine bar", "ginjinha bar"] },
  CZ: { local: ["traditional Czech restaurant", "pivnice beer hall", "Czech pub", "brewery restaurant"], local2: ["svíčková", "kavárna coffee house", "bistro", "wine bar vinárna"],
        world: ["Italian restaurant pizza", "burger", "Indian restaurant", "Vietnamese restaurant", "Middle Eastern restaurant"], world2: ["steakhouse", "vegan restaurant", "Mexican restaurant", "Georgian restaurant", "Ukrainian restaurant", "seafood restaurant"],
        cafe: ["specialty coffee", "bakery", "brunch", "cukrárna patisserie"], cafe2: ["ice cream", "breakfast café", "tea room"], bar: ["cocktail bar", "craft beer bar", "wine bar"] },
  HU: { local: ["traditional Hungarian restaurant", "csárda", "bisztró", "kifőzde"], local2: ["lángos", "cukrászda kávéház", "wine bar borbár", "ruin bar food"],
        world: ["Italian restaurant pizza", "burger", "Indian restaurant", "Middle Eastern restaurant", "Japanese fusion"], world2: ["steakhouse", "vegan restaurant", "Mexican restaurant", "Georgian restaurant", "Greek restaurant", "seafood restaurant"],
        cafe: ["specialty coffee", "bakery", "brunch", "ice cream"], cafe2: ["patisserie", "breakfast café", "chimney cake"], bar: ["cocktail bar", "ruin bar", "wine bar"] },
  DK: { local: ["Danish restaurant", "smørrebrød", "new Nordic restaurant", "bodega"], local2: ["bakery kanelsnegl", "pølsevogn hot dog", "wine bar natural wine", "seafood restaurant"],
        world: ["Italian restaurant pizza", "burger", "Indian restaurant", "Middle Eastern restaurant", "Japanese fusion"], world2: ["steakhouse", "vegan restaurant", "Mexican restaurant", "Thai restaurant", "Korean restaurant", "Lebanese restaurant"],
        cafe: ["specialty coffee", "bakery", "brunch", "ice cream"], cafe2: ["patisserie", "breakfast café", "tea room"], bar: ["cocktail bar", "wine bar", "craft beer bar"] },
  SE: { local: ["Swedish restaurant", "husmanskost", "new Nordic restaurant", "seafood restaurant"], local2: ["köttbullar meatballs", "fika bakery kanelbulle", "smörgås", "wine bar"],
        world: ["Italian restaurant pizza", "burger", "Indian restaurant", "Middle Eastern restaurant", "Japanese fusion"], world2: ["steakhouse", "vegan restaurant", "Mexican restaurant", "Thai restaurant", "Korean restaurant", "Georgian restaurant"],
        cafe: ["specialty coffee", "bakery", "brunch", "ice cream"], cafe2: ["fika café", "patisserie konditori", "breakfast café"], bar: ["cocktail bar", "wine bar", "craft beer bar"] },
  NO: { local: ["Norwegian restaurant", "seafood restaurant", "new Nordic restaurant", "traditional restaurant"], local2: ["fish soup", "bakery kanelbolle", "food hall", "wine bar"],
        world: ["Italian restaurant pizza", "burger", "Indian restaurant", "Middle Eastern restaurant", "Japanese fusion"], world2: ["steakhouse", "vegan restaurant", "Mexican restaurant", "Thai restaurant", "Korean restaurant", "Georgian restaurant"],
        cafe: ["specialty coffee", "bakery", "brunch", "ice cream"], cafe2: ["patisserie", "breakfast café", "tea room"], bar: ["cocktail bar", "wine bar", "craft beer bar"] },
  PL: { local: ["Polish restaurant", "pierogarnia pierogi", "bar mleczny milk bar", "traditional Polish cuisine"], local2: ["zapiekanka", "cukiernia pastry", "vodka bar", "bistro"],
        world: ["Italian restaurant pizza", "burger", "Indian restaurant", "Middle Eastern restaurant", "Japanese fusion"], world2: ["steakhouse", "vegan restaurant", "Mexican restaurant", "Thai restaurant", "Korean restaurant", "Georgian restaurant"],
        cafe: ["specialty coffee", "bakery", "brunch", "ice cream"], cafe2: ["cukiernia", "breakfast café", "tea room"], bar: ["cocktail bar", "wine bar", "craft beer bar"] },
  GR: { local: ["Greek taverna", "souvlaki gyros", "ouzeri meze", "fish taverna"], local2: ["bougatsa", "kafeneio", "Cretan restaurant", "wine bar"],
        world: ["Italian restaurant pizza", "burger", "Indian restaurant", "Middle Eastern restaurant", "Japanese fusion"], world2: ["steakhouse", "vegan restaurant", "Mexican restaurant", "Thai restaurant", "Korean restaurant", "Georgian restaurant"],
        cafe: ["specialty coffee freddo", "bakery", "brunch", "loukoumades"], cafe2: ["patisserie", "ice cream", "breakfast café"], bar: ["cocktail bar", "rooftop bar", "wine bar"] },
  HR: { local: ["Croatian restaurant", "konoba", "seafood restaurant", "traditional Dalmatian cuisine"], local2: ["peka", "burek pekara", "ćevapi", "wine bar"],
        world: ["Italian restaurant pizza", "burger", "Indian restaurant", "Middle Eastern restaurant", "Japanese fusion"], world2: ["steakhouse", "vegan restaurant", "Mexican restaurant", "Thai restaurant", "Korean restaurant"],
        cafe: ["specialty coffee", "bakery", "brunch", "ice cream"], cafe2: ["slastičarna pastry", "breakfast café"], bar: ["cocktail bar", "wine bar", "craft beer bar"] },
  FI: { local: ["Finnish restaurant", "new Nordic restaurant", "seafood restaurant", "traditional Finnish food"], local2: ["salmon soup", "market hall", "bakery korvapuusti", "wine bar"],
        world: ["Italian restaurant pizza", "burger", "Indian restaurant", "Middle Eastern restaurant", "Japanese fusion"], world2: ["steakhouse", "vegan restaurant", "Mexican restaurant", "Thai restaurant", "Korean restaurant", "Nepalese restaurant"],
        cafe: ["specialty coffee", "bakery", "brunch", "ice cream"], cafe2: ["patisserie", "breakfast café"], bar: ["cocktail bar", "wine bar", "craft beer bar"] },
  TR: { local: ["Turkish restaurant", "kebab ocakbaşı", "meyhane meze", "lokanta esnaf"], local2: ["baklava künefe", "Turkish breakfast kahvaltı", "balık ekmek fish", "pide lahmacun", "simit börek", "Turkish coffee"],
        world: ["Italian restaurant pizza", "burger", "Middle Eastern restaurant", "Japanese fusion", "Georgian restaurant"], world2: ["steakhouse", "vegan restaurant", "Mexican restaurant", "Thai restaurant", "Korean restaurant"],
        cafe: ["specialty coffee", "bakery", "brunch", "ice cream"], cafe2: ["patisserie", "tea garden çay bahçesi"], bar: ["cocktail bar", "rooftop bar", "wine bar"] },
  EE: { local: ["Estonian restaurant", "traditional Estonian cuisine", "New Nordic restaurant", "medieval tavern"], local2: ["black bread sprat sandwich", "Estonian bakery kringel"],
        world: ["Italian restaurant pizza", "burger", "Indian restaurant", "Georgian restaurant", "Japanese fusion"], world2: ["steakhouse", "vegan restaurant", "Mexican restaurant", "Thai restaurant"],
        cafe: ["specialty coffee", "bakery", "brunch", "ice cream"], cafe2: ["pastry café", "breakfast café"], bar: ["cocktail bar", "wine bar", "craft beer bar"] },
  LU: { local: ["Luxembourgish restaurant", "French brasserie", "traditional cuisine", "bistro"], local2: ["judd mat gaardebounen", "crémant wine bar"],
        world: ["Italian restaurant pizza", "burger", "Indian restaurant", "Portuguese restaurant", "Japanese fusion"], world2: ["steakhouse", "vegan restaurant", "Lebanese restaurant", "Thai restaurant"],
        cafe: ["specialty coffee", "bakery", "brunch", "ice cream"], cafe2: ["pâtisserie", "breakfast café"], bar: ["cocktail bar", "wine bar", "craft beer bar"] },
  IS: { local: ["Icelandic restaurant", "seafood restaurant", "fish restaurant", "New Nordic restaurant"], local2: ["lamb soup", "hot dog stand", "fish stew plokkfiskur"],
        world: ["Italian restaurant pizza", "burger", "Indian restaurant", "Middle Eastern restaurant", "Japanese fusion"], world2: ["steakhouse", "vegan restaurant", "Mexican restaurant", "Thai restaurant"],
        cafe: ["specialty coffee", "bakery", "brunch", "ice cream"], cafe2: ["cinnamon bun bakery", "breakfast café"], bar: ["cocktail bar", "wine bar", "craft beer bar"] },
  MT: { local: ["Maltese restaurant", "traditional Maltese food", "rabbit stew restaurant", "seafood restaurant"], local2: ["pastizzi", "ftira bakery", "Maltese platter"],
        world: ["Italian restaurant pizza", "burger", "Indian restaurant", "Middle Eastern restaurant", "Japanese sushi"], world2: ["steakhouse", "vegan restaurant", "Thai restaurant", "Asian fusion"],
        cafe: ["specialty coffee", "bakery", "brunch", "ice cream gelato"], cafe2: ["pastry shop", "breakfast café"], bar: ["cocktail bar", "wine bar", "craft beer bar"] },
  RS: { local: ["Serbian restaurant", "kafana", "traditional Serbian cuisine", "grill restaurant roštilj"], local2: ["ćevapi pljeskavica", "burek bakery", "karađorđeva šnicla"],
        world: ["Italian restaurant pizza", "burger", "Indian restaurant", "Middle Eastern restaurant", "Japanese fusion"], world2: ["steakhouse", "vegan restaurant", "Mexican restaurant", "Thai restaurant"],
        cafe: ["specialty coffee", "bakery", "brunch", "ice cream"], cafe2: ["poslastičarnica pastry shop", "breakfast café"], bar: ["cocktail bar", "wine bar", "craft beer bar"] },
  SK: { local: ["Slovak restaurant", "traditional Slovak cuisine", "pivnica beer hall", "wine bar"], local2: ["bryndzové halušky", "kapustnica", "Bratislava rožok bakery"],
        world: ["Italian restaurant pizza", "burger", "Indian restaurant", "Middle Eastern restaurant", "Japanese fusion"], world2: ["steakhouse", "vegan restaurant", "Mexican restaurant", "Thai restaurant"],
        cafe: ["specialty coffee", "bakery", "brunch", "ice cream"], cafe2: ["cukráreň pastry shop", "breakfast café"], bar: ["cocktail bar", "wine bar", "craft beer bar"] },
  LV: { local: ["Latvian restaurant", "traditional Latvian cuisine", "New Nordic restaurant", "beer restaurant"], local2: ["grey peas bacon", "Riga Central Market food", "Riga Black Balsam bar"],
        world: ["Italian restaurant pizza", "burger", "Indian restaurant", "Georgian restaurant", "Japanese fusion"], world2: ["steakhouse", "vegan restaurant", "Mexican restaurant", "Thai restaurant"],
        cafe: ["specialty coffee", "bakery", "brunch", "ice cream"], cafe2: ["pastry café", "breakfast café"], bar: ["cocktail bar", "wine bar", "craft beer bar"] },
  LT: { local: ["Lithuanian restaurant", "traditional Lithuanian cuisine", "modern Lithuanian restaurant", "beer restaurant"], local2: ["cepelinai", "šaltibarščiai cold beetroot soup", "kibinai"],
        world: ["Italian restaurant pizza", "burger", "Indian restaurant", "Georgian restaurant", "Japanese fusion"], world2: ["steakhouse", "vegan restaurant", "Mexican restaurant", "Thai restaurant"],
        cafe: ["specialty coffee", "bakery", "brunch", "ice cream"], cafe2: ["pastry café", "breakfast café"], bar: ["cocktail bar", "wine bar", "craft beer bar"] },
  BG: { local: ["Bulgarian restaurant", "mehana traditional", "traditional Bulgarian cuisine", "wine bar"], local2: ["banitsa", "shopska salad kebapche", "Bulgarian grill"],
        world: ["Italian restaurant pizza", "burger", "Indian restaurant", "Middle Eastern restaurant", "Japanese fusion"], world2: ["steakhouse", "vegan restaurant", "Mexican restaurant", "Thai restaurant"],
        cafe: ["specialty coffee", "bakery", "brunch", "ice cream"], cafe2: ["pastry shop sladkarnitsa", "breakfast café"], bar: ["cocktail bar", "wine bar", "craft beer bar"] },
  RO: { local: ["Romanian restaurant", "traditional Romanian cuisine", "berărie beer hall", "wine bar"], local2: ["sarmale mici", "papanași", "covrigi bakery"],
        world: ["Italian restaurant pizza", "burger", "Indian restaurant", "Middle Eastern restaurant", "Japanese fusion"], world2: ["steakhouse", "vegan restaurant", "Mexican restaurant", "Thai restaurant"],
        cafe: ["specialty coffee", "bakery", "brunch", "ice cream"], cafe2: ["cofetărie pastry shop", "breakfast café"], bar: ["cocktail bar", "wine bar", "craft beer bar"] },
  BA: { local: ["Bosnian restaurant", "ćevabdžinica", "traditional Bosnian cuisine", "aščinica"], local2: ["burek pita", "Bosnian coffee", "baklava tufahija"],
        world: ["Italian restaurant pizza", "burger", "Indian restaurant", "Middle Eastern restaurant", "Japanese fusion"], world2: ["steakhouse", "vegan restaurant", "Mexican restaurant", "Thai restaurant"],
        cafe: ["specialty coffee", "bakery", "brunch", "ice cream"], cafe2: ["pastry shop", "breakfast café"], bar: ["cocktail bar", "wine bar", "craft beer bar"] },
  ME: { local: ["Montenegrin restaurant", "konoba seafood", "traditional Montenegrin cuisine", "wine bar"], local2: ["Njeguški pršut", "black risotto", "grilled fish"],
        world: ["Italian restaurant pizza", "burger", "Indian restaurant", "Middle Eastern restaurant", "Japanese fusion"], world2: ["steakhouse", "vegan restaurant", "Mexican restaurant", "Thai restaurant"],
        cafe: ["specialty coffee", "bakery", "brunch", "ice cream"], cafe2: ["pastry shop", "breakfast café"], bar: ["cocktail bar", "wine bar", "craft beer bar"] },
  AL: { local: ["Albanian restaurant", "traditional Albanian cuisine", "zgara grill", "wine bar"], local2: ["byrek", "tavë kosi fërgesë", "raki bar"],
        world: ["Italian restaurant pizza", "burger", "Indian restaurant", "Middle Eastern restaurant", "Japanese fusion"], world2: ["steakhouse", "vegan restaurant", "Mexican restaurant", "Thai restaurant"],
        cafe: ["specialty coffee", "bakery", "brunch", "ice cream"], cafe2: ["pastry shop", "breakfast café"], bar: ["cocktail bar", "wine bar", "craft beer bar"] },
  CY: { local: ["Cypriot restaurant", "taverna meze", "traditional Cypriot cuisine", "seafood restaurant"], local2: ["halloumi souvla", "sheftalia kleftiko", "loukoumades"],
        world: ["Italian restaurant pizza", "burger", "Indian restaurant", "Middle Eastern restaurant", "Japanese fusion"], world2: ["steakhouse", "vegan restaurant", "Mexican restaurant", "Thai restaurant"],
        cafe: ["specialty coffee", "bakery", "brunch", "ice cream"], cafe2: ["pastry shop", "breakfast café"], bar: ["cocktail bar", "wine bar", "craft beer bar"] },
  MK: { local: ["Macedonian restaurant", "traditional Macedonian cuisine", "kafana", "wine bar"], local2: ["tavče gravče", "kebapi grill", "Ohrid trout"],
        world: ["Italian restaurant pizza", "burger", "Indian restaurant", "Middle Eastern restaurant", "Japanese fusion"], world2: ["steakhouse", "vegan restaurant", "Mexican restaurant", "Thai restaurant"],
        cafe: ["specialty coffee", "bakery", "brunch", "ice cream"], cafe2: ["pastry shop", "breakfast café"], bar: ["cocktail bar", "wine bar", "craft beer bar"] },
  GE: { local: ["Georgian restaurant", "khinkali", "khachapuri", "Georgian wine bar"], local2: ["traditional Georgian cuisine", "mtsvadi grill", "Georgian bakery"],
        world: ["Italian restaurant pizza", "burger", "Indian restaurant", "Middle Eastern restaurant", "Japanese fusion"], world2: ["steakhouse", "vegan restaurant", "Mexican restaurant", "Thai restaurant"],
        cafe: ["specialty coffee", "bakery", "brunch", "ice cream"], cafe2: ["pastry shop", "breakfast café"], bar: ["cocktail bar", "wine bar", "craft beer bar"] },
  AM: { local: ["Armenian restaurant", "khorovats barbecue", "traditional Armenian cuisine", "wine bar"], local2: ["lavash dolma", "Armenian brandy bar", "gata bakery"],
        world: ["Italian restaurant pizza", "burger", "Indian restaurant", "Middle Eastern restaurant", "Japanese fusion"], world2: ["steakhouse", "vegan restaurant", "Mexican restaurant", "Thai restaurant"],
        cafe: ["specialty coffee", "bakery", "brunch", "ice cream"], cafe2: ["pastry shop", "breakfast café"], bar: ["cocktail bar", "wine bar", "craft beer bar"] },
  MD: { local: ["Moldovan restaurant", "traditional Moldovan cuisine", "placinte", "wine bar"], local2: ["mamaliga", "Moldovan wine", "zeama soup"],
        world: ["Italian restaurant pizza", "burger", "Indian restaurant", "Middle Eastern restaurant", "Japanese fusion"], world2: ["steakhouse", "vegan restaurant", "Mexican restaurant", "Thai restaurant"],
        cafe: ["specialty coffee", "bakery", "brunch", "ice cream"], cafe2: ["pastry shop", "breakfast café"], bar: ["cocktail bar", "wine bar", "craft beer bar"] },
  XK: { local: ["Albanian restaurant", "traditional Kosovar cuisine", "qebaptore grill", "wine bar"], local2: ["flija", "byrek pite", "Kosovo wine"],
        world: ["Italian restaurant pizza", "burger", "Indian restaurant", "Middle Eastern restaurant", "Japanese fusion"], world2: ["steakhouse", "vegan restaurant", "Mexican restaurant", "Thai restaurant"],
        cafe: ["specialty coffee", "bakery", "brunch", "ice cream"], cafe2: ["pastry shop", "breakfast café"], bar: ["cocktail bar", "wine bar", "craft beer bar"] },
  SI: { local: ["Slovenian restaurant", "gostilna", "traditional Slovenian cuisine", "wine bar"], local2: ["štruklji", "burek", "kranjska klobasa"],
        world: ["Italian restaurant pizza", "burger", "Indian restaurant", "Middle Eastern restaurant", "Japanese fusion"], world2: ["steakhouse", "vegan restaurant", "Mexican restaurant", "Thai restaurant"],
        cafe: ["specialty coffee", "bakery", "brunch", "ice cream"], cafe2: ["slaščičarna pastry", "breakfast café"], bar: ["cocktail bar", "wine bar", "craft beer bar"] },
  GB: { local: ["gastropub", "traditional British restaurant", "fish and chips", "pub food"], local2: ["Sunday roast", "afternoon tea", "pie and mash", "full English breakfast", "bakery sausage roll"],
        world: ["Italian restaurant pizza", "burger", "Indian restaurant curry", "Middle Eastern restaurant", "Japanese fusion"], world2: ["steakhouse", "vegan restaurant", "Mexican restaurant", "Thai restaurant", "Korean restaurant", "Turkish restaurant", "Caribbean restaurant"],
        cafe: ["specialty coffee", "bakery", "brunch", "ice cream"], cafe2: ["patisserie", "breakfast café", "tea room"], bar: ["cocktail bar", "wine bar", "craft beer pub"] },
  IE: { local: ["Irish pub food", "traditional Irish restaurant", "seafood restaurant", "gastropub"], local2: ["fish and chips chipper", "full Irish breakfast", "Irish stew", "oysters Guinness"],
        world: ["Italian restaurant pizza", "burger", "Indian restaurant", "Middle Eastern restaurant", "Japanese fusion"], world2: ["steakhouse", "vegan restaurant", "Mexican restaurant", "Thai restaurant", "Korean restaurant"],
        cafe: ["specialty coffee", "bakery", "brunch", "ice cream"], cafe2: ["patisserie", "breakfast café"], bar: ["cocktail bar", "wine bar", "traditional pub"] },
}[COUNTRY];
const LOCAL2 = {  // one city-specific local dish search, like french2
  novisad: "Vojvodina čarda fish paprikash", maribor: "Štajerska gostilna wine", kosice: "Slovak koliba halušky", mostar: "Herzegovina ćevapi Old Bridge", budva: "konoba seafood Old Town", nicosia: "meze taverna old town",
  chania: "Cretan taverna dakos", heraklion: "Cretan taverna raki", rhodes: "Old Town taverna", santorini: "taverna fava sunset", corfu: "pastitsada sofrito taverna", bodrum: "meyhane seafood meze", rovinj: "konoba truffle fuži",
  funchal: "espetada bolo do caco poncha", pontadelgada: "cozido das furnas lapas", ibiza: "bullit de peix sofrit pagès", laspalmas: "papas arrugadas mojo guachinche", tenerife: "guachinche papas arrugadas", siracusa: "Ortigia trattoria ricci", matera: "cucina lucana crapiata",
  pristina: "flija qebapa", prizren: "qebapa trileçe", paphos: "meze taverna kleftiko", pula: "konoba istarska tartufi", taormina: "granita arancini pesce", marbella: "chiringuito espetos",
  trieste: "buffet triestino jota", bolzano: "Knödel Speck Gasthaus", cardiff: "Welsh cawl rarebit", leeds: "Yorkshire pudding pub", lodz: "pierogi bar mleczny", aveiro: "ovos moles enguias",
  mykonos: "taverna kopanisti louza", nafplio: "taverna Peloponnese", leiden: "eetcafé bitterballen", delft: "eetcafé haring", rimini: "piadina romagnola osteria",
  gijon: "sidrería cachopo", logrono: "Calle Laurel pinchos", murcia: "tapas zarangollo marinera", jerez: "tabanco sherry", evora: "cozinha alentejana migas",
  burgos: "morcilla de Burgos lechazo", leon: "tapas gratis Barrio Húmedo", ferrara: "cappellacci di zucca salama da sugo", ravenna: "piadina cappelletti", guimaraes: "rojões cozinha minhota",
  caceres: "torta del casar migas extremeñas", almeria: "tapas gratis Almería", mantova: "tortelli di zucca sbrisolona", salerno: "pizza alici di Cetara", lagos: "cataplana sardinhas",
  brasov: "sarmale ciorba restaurant", sibiu: "bucătărie săsească ciorbă", olomouc: "olomoucké tvarůžky hospoda", pecs: "halászlé magyar étterem", varna: "морски ресторант риба",
  torun: "pierogi pierniki restauracja", lublin: "cebularz pierogi", klaipeda: "cepelinai rūkyta žuvis", nis: "pljeskavica roštilj", shkoder: "tavë krapi tradicional",
  sheffield: "Henderson's relish pub Sunday roast", nottingham: "Sunday roast pub", norwich: "Sunday roast pub", swansea: "cockles laverbread Welsh", aberdeen: "butteries Cullen skink",
  exeter: "cream tea Devon pub", plymouth: "Cornish pasty fish and chips", southampton: "Sunday roast pub", leicester: "Indian restaurant Golden Mile", inverness: "Scottish restaurant haggis seafood",
  canterbury: "pub Sunday roast", portsmouth: "fish and chips pub", chester: "pub Sunday roast", durham: "pub Sunday roast", dundee: "Scottish restaurant bridie",
  roma: "carbonara cacio e pepe", milano: "risotto alla milanese cotoletta", firenze: "bistecca fiorentina lampredotto", venezia: "bacaro cicchetti", napoli: "pizza napoletana",
  bologna: "tortellini tagliatelle ragù", torino: "agnolotti vitello tonnato", verona: "risotto amarone", padova: "osteria bacaro spritz", como: "lake fish missoltini", palermo: "arancine street food", genova: "focaccia pesto", cagliari: "malloreddus culurgiones", bergamo: "casoncelli polenta", lucca: "tordelli buccellato", parma: "anolini culatello torta fritta", modena: "tortellini gnocco fritto balsamico", siena: "pici ribollita", pisa: "cecina pisa", sorrento: "gnocchi alla sorrentina delizia al limone", cadiz: "tortillitas de camarones pescaíto", zaragoza: "ternasco tapas", santiago: "pulpo a feira marisquería", catania: "arancini pasta alla norma", bari: "orecchiette focaccia barese", lecce: "pasticciotto rustico leccese", trento: "canederli cucina trentina", perugia: "cucina umbra torta al testo", cordoba: "salmorejo flamenquín", palma: "ensaïmada tapas",
  madrid: "cocido bocadillo calamares", barcelona: "vermut bodega", sevilla: "tapas sevillanas", valencia: "paella valenciana", salamanca: "hornazo tapas salamanca", toledo: "carcamusas cocina manchega", alicante: "arroz alicantino", sansebastian: "pintxos", bilbao: "pintxos", oviedo: "sidrería fabada cachopo", pamplona: "pintxos Navarra", malaga: "espetos pescaíto frito", granada: "free tapas",
  amsterdam: "bitterballen", maastricht: "vlaai zuurvlees", rotterdam: "Markthal food", eindhoven: "Brabantse worstenbrood eetcafé", haarlem: "Dutch cafe Grote Markt", groningen: "Dutch eetcafé", utrecht: "Dutch pancakes", denhaag: "herring Scheveningen",
  bruxelles: "stoemp carbonnade", antwerpen: "frituur bolleke", leuven: "Belgian brasserie Oude Markt", gent: "waterzooi", liege: "boulets à la liégeoise", brugge: "Flemish stew",
  zuerich: "Zürcher Geschnetzeltes", stgallen: "St. Galler Bratwurst", geneve: "filets de perche", basel: "Basler Mehlsuppe", luzern: "Chügelipastete", lugano: "grotto ticinese", bern: "Berner Platte",
  lisboa: "bacalhau sardinhas", porto: "francesinha", braga: "bacalhau à Braga", coimbra: "leitão chanfana", faro: "cataplana marisqueira", praha: "svíčková pork knuckle", budapest: "goulash lángos", debrecen: "debreceni kolbász étterem", kobenhavn: "smørrebrød",
  stockholm: "köttbullar", goteborg: "räksmörgås seafood Feskekôrka", uppsala: "husmanskost", malmo: "falafel", aarhus: "smørrebrød", odense: "smørrebrød frokost", bergen: "fish market fiskesuppe", stavanger: "fish soup seafood", trondheim: "sodd Bakklandet", lausanne: "filets de perche fondue", oslo: "fiskesuppe seafood", warszawa: "pierogi", krakow: "obwarzanek pierogi", poznan: "rogal świętomarciński", gdansk: "pierogi fish restaurant", wroclaw: "pierogi polish restaurant", brno: "czech pub svíčková", athina: "souvlaki", thessaloniki: "bougatsa gyros",
  zagreb: "štrukli", split: "peka", zadar: "konoba dalmatian", dubrovnik: "Ston oysters black risotto", helsinki: "salmon soup reindeer", turku: "Finnish restaurant", tampere: "mustamakkara", istanbul: "iskender döner", izmir: "boyoz kumru", antalya: "piyaz şiş köfte", ljubljana: "štruklji", tallinn: "Old Town medieval", tartu: "Estonian restaurant", luxembourg: "Grund", reykjavik: "lobster soup", beograd: "Skadarlija", valletta: "rabbit stew Valletta Sliema",
  london: "pie and mash", edinburgh: "haggis", belfast: "Ulster fry", manchester: "Northern Quarter", bristol: "cider pub", brighton: "fish and chips seafront", york: "tea room", newcastle: "stottie pub", dublin: "Guinness pub",
  glasgow: "Scottish restaurant haggis", birmingham: "Balti curry", liverpool: "scouse", bath: "Sally Lunn bun", oxford: "traditional pub", cambridge: "traditional pub", cork: "English Market", limerick: "Irish pub food", galway: "oysters seafood",
  wien: "Tafelspitz Schnitzel", salzburg: "Salzburger Nockerl", innsbruck: "Tiroler Gröstl Knödel", graz: "Backhendl Kürbiskernöl", klagenfurt: "Kärntner Kasnudeln", linz: "Linzer Torte Wirtshaus",
};
if (MORE) {
  for (const k of Object.keys(CATS)) delete CATS[k];
  Object.assign(CATS, SHARED, MORE);
  if (LOCAL2[CITY]) CATS.local2.push(LOCAL2[CITY]);
}
// big cities: extra district-scoped searches so results aren't all from the centre
const DISTRICTS = {
  berlin: ["Kreuzberg", "Neukölln", "Prenzlauer Berg", "Friedrichshain", "Mitte", "Charlottenburg", "Schöneberg", "Wedding"],
  hamburg: ["Schanzenviertel", "St. Pauli", "Ottensen", "Eimsbüttel", "St. Georg", "HafenCity", "Winterhude"],
  paris: ["Le Marais", "Saint-Germain-des-Prés", "Montmartre", "Belleville", "Bastille", "Canal Saint-Martin", "Batignolles", "Quartier Latin", "Chinatown 13e", "SoPi Pigalle", "Oberkampf"],
  lyon: ["Vieux Lyon", "Croix-Rousse", "Presqu'île", "Part-Dieu"],
  roma: ["Trastevere", "Monti", "Testaccio", "Prati", "Centro Storico"], milano: ["Brera", "Navigli", "Isola", "Porta Venezia"],
  madrid: ["Malasaña", "La Latina", "Chueca", "Salamanca", "Lavapiés"], barcelona: ["El Born", "Gràcia", "Eixample", "Poble Sec", "Barceloneta"],
  lisboa: ["Alfama", "Bairro Alto", "Príncipe Real", "Cais do Sodré"], praha: ["Vinohrady", "Malá Strana", "Žižkov"], budapest: ["District VII", "District V", "District VIII"], kobenhavn: ["Vesterbro", "Nørrebro", "Christianshavn"],
  stockholm: ["Södermalm", "Östermalm", "Vasastan"], athina: ["Plaka", "Psyrri", "Koukaki", "Exarchia"], warszawa: ["Śródmieście", "Praga"],
  london: ["Soho", "Shoreditch", "Covent Garden", "Marylebone", "Borough", "Brixton", "Notting Hill", "Chinatown London", "Islington", "Camden"],
  istanbul: ["Beyoğlu", "Kadıköy", "Sultanahmet", "Karaköy", "Beşiktaş", "Nişantaşı"],
  amsterdam: ["Jordaan", "De Pijp", "Oost", "Centrum"], wien: ["Innere Stadt", "Neubau", "Leopoldstadt", "Wieden"],
  muenchen: ["Maxvorstadt", "Glockenbachviertel", "Schwabing", "Haidhausen", "Westend", "Altstadt", "Neuhausen"],
}[CITY] || [];
for (const d of DISTRICTS) { if (CATS.french2) CATS.french2.push(`bistrot ${d}`); if (CATS.local2) CATS.local2.push(`restaurant ${d}`); CATS.world2.push(`Restaurant ${d}`); CATS.cafe2.push(`Café ${d}`); CATS.bar2.push(`Bar ${d}`); }
const NAME = "food map __WORKER__";
const entry = (await listTaskSpaces()).find((s) => s.name === NAME);
const task = entry ? (entry.ownership === "user" ? await claimTaskSpace(NAME) : await useTaskSpace(NAME)) : await createTaskSpace(NAME);
const page = task.page("p1");
for (const [cat, qs] of Object.entries(CATS)) for (const q of qs) {
  const key = `${cat}|${q}`; if (out[key]?.length) continue;
  try {
  await page.goto("https://www.google.com/maps/search/" + encodeURIComponent(`${q} ${CNAME}`) + "?hl=en", { timeout: 30000 }).catch(() => {});
  await page.waitForFunction(() => document.querySelector('[role=feed] a.hfpxzc'), undefined, { timeout: 15000 }).catch(() => {});
  for (let i = 0; i < 4; i++) {
    await page.evaluate(() => { const f = document.querySelector('[role=feed]'); if (f) f.scrollTop = f.scrollHeight; });
    await page.waitForFunction((n) => document.querySelectorAll('[role=feed] a.hfpxzc').length > n, (i + 1) * 7, { timeout: 4000 }).catch(() => {});
  }
  const items = await page.evaluate(() => [...document.querySelectorAll('[role=feed] a.hfpxzc')].map((a) => {
    const t = a.parentElement.innerText.replace(/\s+/g, ' ');
    const r = t.match(/(\d\.\d)\(([\d,]+)\)/) || t.match(/(\d\.\d) ?\(([\d,]+)\)/);
    const m = a.href.match(/!3d(-?[\d.]+)!4d(-?[\d.]+)/);
    return { name: a.getAttribute('aria-label'), rating: r ? +r[1] : null, count: r ? +r[2].replace(/,/g, '') : null, href: a.href.split('?')[0], lat: m ? +m[1] : null, lng: m ? +m[2] : null, sponsored: /Sponsored/.test(t), closed: /Permanently closed|Temporarily closed/.test(t), text: t.slice(0, 200) };
  }));
  out[key] = items;
  await fs.writeFile(OUT, JSON.stringify(out, null, 1));
  console.log(key, items.length);
  } catch (e) { console.log("skip", key, String(e).slice(0, 80)); if (/user/i.test(String(e))) throw e; continue; }
}
