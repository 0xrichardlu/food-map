"""Add English fields (shop.en + dish.nameEn) to duesseldorf.json. Run once; safe to re-run."""
import json
P = '/Users/richard/Projects/food-map/src/data/cities/duesseldorf.json'
# id: (cuisine, [dish names in order], note, warn, tip, xhs summary)
EN = {
 'takumi': ('Japanese ramen', ['Karaage Tan Tan Men', 'Deluxe Shoyu ramen', 'Tonkotsu ramen', 'Karaage'], 'The ramen shop with the longest queue in Little Tokyo; the original branch opened in 2007', 'No reservations, 15–25 min queue at mealtimes; many Chinese diners find it on the salty side', 'For chicken or veggie broth go to the branch Takumi 3rd Chicken & Veggie (Klosterstraße 72, Google 4.7)', 'Divided opinions: some say the noodles are salty, service is fast like pre-made and the queue is too long; others swear by the shoyu ramen and karaage tantanmen.'),
 'naniwa': ('Japanese noodle bar', ['Kimchi ramen (add soft egg)', 'Mapo tofu noodles', 'Gyoza · karaage · spinach', 'Okonomiyaki'], 'Institution since 1986, popular with local Japanese too', None, 'The Naniwa sushi shop next door is a different business with average reviews', 'Decades-old shop on Immermannstraße; none of the noodles disappoint, big portions; people queue before the 11:30 opening, tables turn fast.'),
 'takeichi': ('Japanese ramen', ['Rich chicken paitan ramen', 'Chicken mazesoba', 'Chicken gyoza'], 'Tokyo-style rich chicken paitan — first choice if you like thick broth', None, 'Second branch at Bismarckstraße 67', 'Rare chicken paitan in Germany: thick but not salty, counted among the top ramen in Germany; the noodles themselves are called ordinary.'),
 'sobaan': ('Handmade soba', ['Hot soba with tempura', 'Soba tofu', 'Kitsune soba', 'Brown-sugar pudding'], 'A rare handmade soba specialist in Germany — come here for something light', None, None, 'Kanto-style soba shop; a hot bowl is lovely in winter; tempura batter is a bit thick and one bowl may not fill you up.'),
 'bingo': ('Japanese sweets', ['Taiyaki Cup (taiyaki + ice cream + red bean)', 'Matcha & red bean taiyaki', 'Tea-flavoured soft serve'], 'Grab one while strolling Little Tokyo — the taiyaki can be stuffed with ice cream', None, None, 'Freshly made taiyaki, ~20 min queue; rich matcha filling and smooth red bean; the ice cream is milky, the matcha flavour mild.'),
 'wakaba': ('Matcha café', ['Matcha chestnut cake', 'Matcha latte / seasonal drinks', 'Tiramisu'], 'Very popular matcha shop among the Japanese community, also sells Japanese goods', 'The dango are said to be hard; crowded, not for long stays', 'A quieter Matcha Café Wakaba is at Hansaallee 113', 'Matcha fans love it: matcha from Kyoto and Kagoshima, the chestnut cake and Christmas drinks get praise; some find the matcha mild.'),
 'seoul': ('Korean', ['Bibimbap', 'Korean fried chicken'], 'Long-running Korean restaurant since 1987, reliable classics', None, 'Xiaohongshu users prefer Gogi (BBQ, pork trotters) and YoGi in "Little Seoul" on Bismarckstraße', None),
 'hanoipho': ('Vietnamese', ['Spring rolls', 'Bún noodle salad', 'Phở bò', 'Red curry'], 'Often named one of the best phở places in Düsseldorf', 'Reported cash only; occasional complaints about service', None, 'The sauces for the spring rolls and bún get praise; cheap and generous; the phở broth is on the light side.'),
 'xiaolongkan': ('Sichuan hot pot', ['Spicy beef-tallow broth', 'Yin-yang / three-section pot (best for first visit)', 'Dim sum with hot pot'], 'The most popular hot pot in Düsseldorf, Google 4.8', 'Book ahead at weekends; €50–100 per person', None, 'Widely seen as the most authentic Sichuan/Chongqing hot pot in town, tastes like back home but pricey; some find the broth salty — ask for more stock.'),
 'dongwu': ('Chongqing street food', ['Wanza noodles (pea & minced pork)', 'Garlic pork slices', 'Spicy / red-oil wontons', 'Twice-cooked pork', 'Savoury tofu pudding'], 'Small Chongqing noodle shop loved by Chinese locals, good for solo meals; second branch on Oststraße', None, None, 'Often called the best Chinese food in Düsseldorf: wanza noodles, garlic pork and wontons are musts; recent notes mention price rises and occasional misses.'),
 'chinahaus': ('Chinese', ['Xiaolongbao', 'Roast duck', 'Spicy beef'], 'A bit outside the centre, but the authentic menu is well regarded', 'There are two menus — ask for the "authentic Chinese menu"', None, None),
 'tao': ('Cantonese dim sum', ['Har gow (shrimp dumplings)', 'Cheung fun (fried dough / shrimp)', 'Roast duck & char siu', 'Char siu bao · steamed sponge cake'], 'Top pick for dim sum on many Düsseldorf lists', None, None, 'Hong Kong chefs make the har gow wrappers and rice rolls fresh each morning; loyal regulars, good for family meals.'),
 'hashi': ('Modern dim sum', ['Handmade dumplings / dim sum platter'], 'Fine-dining style, good for a date; reservations possible', 'Not the place for authentic Chinese food', None, 'Chinese-French fusion bistro: German diners rate it highly, Chinese reviewers less so — pricey and Western-leaning flavours.'),
 'littlelamb': ('Hot pot', ['Lamb / beef hot pot', 'Roast leg of lamb · skewers', 'Lamb spine hot pot', 'Tomato broth (non-spicy)'], 'For fans of Mongolian lamb hot pot; BBQ too', None, None, 'Xiaohongshu posts are mostly from the shop itself; diners mention the BBQ and roast lamb leg; loyalty card gives free meat after 3 visits.'),
 'vier': ('Specialty coffee', ['Nitro latte', 'Pour-over (choose your beans)', 'Almond chocolate croissant', 'Banana bread'], 'Called one of the best cafés in town — small and cosy', None, 'The Brew Bar in the Me And All Hotel in Little Tokyo is also VIER, cold brew is well liked', 'Popular old-town café with a queue at opening; nitro coffee and fresh croissants recommended; every coffee can be made decaf.'),
 'brew': ('Specialty coffee', ['Pour-over (choose your beans)', 'Grilled cheese sandwich', 'Sunday brunch (10:00–13:00)'], 'Roasts its own beans — a must for coffee lovers', None, None, 'A bit outside the centre but many people\'s favourite café: nice interior, pour-over focus, laptop-friendly.'),
 'coffe': ('Coffee', ['Flat white / latte', 'Pistachio croissant (by Pure Pastry)'], 'Long-standing coffee corner for a break in the old town', None, None, 'Small Japanese-style coffee shop next to Carlsplatz, popular with locals; croissants from the hyped Pure Pastry stall, open Sundays.'),
 'zicke': ('Brunch', ['Breakfast plates (Hinkel bread)'], 'Classic weekend brunch spot in the old town', None, None, None),
 'hinkel': ('Bakery', ['Feuriges (spicy bread)', 'Multigrain pretzel', 'Walnut wholemeal', 'Black Forest rye'], 'Düsseldorf\'s benchmark bakery, often with a long queue', None, None, 'Century-old family bakery with natural sourdough; locals queue for it; the spicy Feuriges is recommended again and again.'),
 'hueftgold': ('Cake café', ['Homemade cakes', 'Vegan cakes · toasted sandwiches'], 'Retro and cosy — first choice for afternoon cake', None, None, None),
 'kyto': ('Coffee', ['Coffee', 'Breakfast'], 'Small, highly rated coffee shop', None, None, None),
 'lavie': ('Modern cuisine', ['Dinner tasting menu (omnivore / vegan)', 'Seared cod with watercress & peas', 'Weekend lunch'], 'New restaurant by Thomas Bühner (formerly 3-star La Vie, Osnabrück), head chef Timo Fritsche', None, None, None),
 'zwanzig23': ('Creative', ['Chef\'s tasting menu'], 'Chef Lukas Jakobi\'s small starred restaurant, Google 4.9', None, None, None),
 'setzkasten': ('Modern cuisine', ['6-course dinner menu', 'Chef\'s Table (kitchen view)', '4-course lunch menu'], 'Starred restaurant inside one of Europe\'s largest supermarkets; chef Egor Hopp adds Kazakh flavours', None, 'You can buy wine in the supermarket and bring it in for corkage; park in the Crown car park', None),
 'jae': ('Korean-French', ['Tasting menu (doenjang beurre blanc etc.)', 'Vegetarian menu · non-alcoholic pairing'], 'Chef Jörg Wissmann is half Korean, ex-Vendôme and Nagaya', None, 'Book the counter to watch the open kitchen', None),
 'd1876': ('Creative', ['Cicchetti 1876', 'Smoked eel cannelloni with Capri foam'], 'Italian and French base with Japanese touches; intimate atmosphere', 'Allow plenty of time — extra courses often arrive', None, None),
 'agatas': ('Creative', ['6–9 course tasting menu (vegetarian option)', 'Riesling pairing'], 'Owner Agata Reul leads the service team herself; warm, refined interior', None, None, None),
 'nagaya': ('Japanese fusion', ['Wagyu', 'Sushi · sashimi', 'Sake pairing'], 'Chef Yoshizumi Nagaya combines Japanese tradition with Western technique; one of Germany\'s first starred Japanese restaurants', None, None, None),
 'yoshi': ('Japanese omakase', ['Omakase dinner', 'Friday & Saturday lunch menu'], 'Nagaya\'s second starred restaurant in Little Tokyo, ingredient-focused', 'Open Tue–Sat from 18:30', None, None),
 'uerige': ('Old-town brewhouse', ['Uerige Altbier', 'Roast pork knuckle (Schweinshaxe)', 'Roulade · goulash soup'], 'Düsseldorf\'s most famous Altbier brewpub; the pork knuckle is mentioned 144 times', 'Cash only; the waiters are famously gruff — part of the local charm', None, None),
 'fuechschen': ('Old-town brewhouse', ['Füchschen Altbier', 'Roast pork knuckle', 'Schnitzel · German home cooking'], 'Softer Altbier than Uerige; the pork knuckle is almost as praised as the beer', None, None, None),
 'schumacher': ('Historic brewhouse', ['Schumacher Altbier', 'Roast pork knuckle', 'Latzenbier (seasonal)'], 'Brewing since 1838 — Düsseldorf\'s oldest brewpub', None, None, None),
 'schluessel': ('Old-town brewhouse', ['Altbier', 'Roast pork knuckle', 'Rhenish Sauerbraten', 'Mustard roast beef · goulash soup'], 'The broadest German menu: pork knuckle and Sauerbraten are both often praised', None, None, None),
 'kuerzer': ('Young brewhouse', ['Kürzer Altbier'], 'Popular weekend hangout for young people in the old town, lively even standing', 'Cash only; mainly for drinking — eat elsewhere', None, None),
 'muenstermann': ('German bistro', ['Wiener Schnitzel', 'Fish soup', 'Currywurst · cucumber salad'], 'Bib Gourmand: great-value German home cooking, open kitchen', None, None, None),
 'rubens': ('Austrian', ['Kaiserschmarrn', 'Tafelspitz', 'Backhendl · spinach dumplings'], 'MICHELIN-selected Austrian restaurant; Kaiserschmarrn mentioned 50 times; big Austrian wine list', None, None, None),
 'fleherhof': ('French country cooking', ['Roast goose (seasonal)', 'Foie gras', 'Frog legs · cheese platter'], 'MICHELIN-selected traditional French-style house outside the centre, excellent wine list', None, None, None),
 'essbar': ('International', ['Foie gras', 'Baked goat cheese', 'Cordon bleu'], 'Bib Gourmand: creative cooking at friendly prices, good wine list', None, None, None),
 'celia': ('Mexican', ['Ceviche', 'Cochinita pibil', 'Chicken mole · wagyu tostada', 'Agua de jamaica'], 'MICHELIN-selected modern Mexican with a small, focused menu', None, None, None),
 'bistrofatal': ('French bistro', ['Steak frites', 'Crêpe Suzette', 'Chocolate soufflé · mille-feuille'], 'MICHELIN-selected classic French bistro', None, None, None),
 'stadthaus': ('French seafood brasserie', ['Oysters', 'Steak tartare', 'Lobster bisque · entrecôte'], 'MICHELIN-selected French brasserie in the old town with courtyard seating', None, None, None),
 'saittavini': ('Italian', ['Truffle pasta', 'Beef fillet in pistachio crust', 'Carpaccio'], 'MICHELIN-selected; the wine cellar is the highlight (mentioned 55 times)', None, None, None),
 'larte': ('Tuscan', ['Tuscan set menu', 'Lamb · vegetarian options'], 'MICHELIN-selected upscale Italian in Gerresheim', None, None, None),
 'restobar20': ('Spanish tapas', ['Tapas: croquetas · garlic prawns', 'Cocktails', 'Brownie · suckling pig'], 'MICHELIN-selected tapas + cocktails, good for groups of friends', 'Can be loud when busy', None, None),
 'wela': ('Thai fine dining', ['8-course Thai tasting menu'], 'MICHELIN-selected, perfect 5.0 on Google; chef from a Michelin restaurant in Bangkok', None, None, None),
 'schorn': ('Modern cuisine', ['Chef\'s menu + wine pairing'], 'MICHELIN-selected, Google 4.9; small and warm, omakase-style menu available', None, None, None),
 'staudis': ('Creative', ['5-course menu', 'Vegetarian menu', 'Wine pairing'], 'MICHELIN-selected; the sommelier explains everything in detail', None, None, None),
 'duchy': ('Hotel restaurant', ['Lobster bisque', 'Wiener Schnitzel', 'Raw bar · caviar carbonara'], 'MICHELIN-selected restaurant in a luxury hotel on Königsallee', None, None, None),
 'waytonapoli': ('Neapolitan pizza', ['Neapolitan pizza'], 'Very highly rated local pizzeria', None, None, None),
 'yabase': ('Japanese · sashimi', ['Unagi don / eel three ways', 'Tempura platter', 'Tuna sashimi', 'Nigiri · chirashi'], 'MICHELIN-selected old-school Japanese, frequented by Japanese locals; long lunch queues', 'Arrive at opening for lunch or wait a long time', None, None),
 'roku': ('Japanese fine dining', ['Omakase menu', 'Sake pairing'], 'MICHELIN-selected creative Japanese, paired with sake or wine', None, None, None),
 'cobeya': ('Japanese café', ['Kaisen don', 'Hojicha panna cotta', 'Matcha cheesecake · gyudon'], 'Highly praised on Xiaohongshu as "the perfect solo meal near the main station" — rice bowls and desserts both good', None, None, None),
 'nagomi': ('Izakaya · sushi', ['Nigiri', 'Kaisen don', 'Simmered whelk · oyakodon'], 'Packed with Japanese office workers at lunch — "instantly transported to Tokyo"', None, None, None),
 'takezo': ('Izakaya', ['Tonkatsu', 'Karaage', 'Salmon roe donabe rice · cha soba'], 'Izakaya style; tonkatsu and karaage are well reviewed', None, None, None),
 'takumi3': ('Chicken / vegan ramen', ['Chicken paitan ramen', 'Yuzu shio ramen', 'Vegan ramen · takoyaki · katsu curry'], 'Takumi\'s chicken & veggie branch, rated higher than the original (4.7)', None, None, None),
 'gogi': ('Korean BBQ', ['Korean BBQ platter', 'Bulgogi', 'Banchan refills'], 'Google 4.9; Korean BBQ in "Little Seoul" on Bismarckstraße — book for dinner', None, None, None),
 'yogi': ('Korean', ['Fish cake soup', 'Jjamppong', 'Spicy chicken feet · tteokbokki'], 'Korean spot Xiaohongshu calls "a big surprise", open until midnight', None, None, None),
 'greenlight': ('Yunnan/Guizhou/Sichuan bistro', ['Peking duck', 'Sour soup fish', 'Bobo chicken · grandma potatoes · braised chicken'], 'Highly liked (270+) on Xiaohongshu; southwest Chinese bistro with cocktails', None, None, None),
 'gourmethaus': ('Taiwanese', ['Taiwanese popcorn chicken', 'Three-cup chicken', 'Braised pork · salted egg yolk tofu'], 'Affordable Taiwanese home cooking — "no misses" on Xiaohongshu', None, None, None),
 'kojima': ('Hong Kong café', ['Pineapple bun with butter', 'Portuguese / classic egg tart', 'HK milk tea · coconut tart'], 'Authentic Hong Kong pastries and milk tea; small shop, may need to queue', None, None, None),
 'kochi': ('Yanbian skewers', ['Wagyu skewers', 'Beef tongue skewers'], 'Skewer bar run by a Yanbian owner; plain skewers beat the seasoned ones', None, None, None),
 'dritan': ('Specialty coffee · brunch', ['Cappuccino (latte art)', 'Eggs Benedict', 'Shakshuka · carrot cake'], 'The owner is a latte-art celebrity; one of the most-reviewed cafés in town', None, None, None),
 'purepastry': ('French pâtisserie', ['Pistachio croissant', 'Plain croissant', 'Macarons · cinnamon roll · lemon tart'], 'The stall with the longest queue at the Carlsplatz market', 'Closed Sundays', None, None),
 'hideaway': ('Cocktail bar', ['Signature cocktails (Japanese style)', 'Kiwi martini'], 'Japanese cocktail bar hidden behind an ordinary apartment door; award-winning bartenders, jazz', None, None, None),
 'squarebar': ('Cocktail bar', ['D-Town Mule (local grain spirit)', 'Negroni'], 'Google 4.8, creative cocktails, offers cocktail classes', 'Cash only', None, None),
 'beuys': ('Cocktail bar', ['Signature cocktails', 'Gin · whisky'], 'Small bar in the old town with a speakeasy feel', None, None, None),
 'parisclub': ('Rooftop bar · restaurant', ['Cocktails (Indochine Daiquiri)', 'Oysters · steak tartare'], 'Rooftop bar overlooking the Rheinturm — best for night views', None, 'Book a window seat', None),
 'cherie': ('Wine bar', ['Flammkuchen', 'Wine', 'Gin Basil Smash'], 'Old-town wine bar; Flammkuchen with wine is the classic order', None, None, None),
}
MI = {'米其林一星 2026': 'MICHELIN 1 Star 2026', '米其林必比登 2026': 'MICHELIN Bib Gourmand 2026', '米其林推荐 2026': 'MICHELIN Selected 2026', None: None}
d = json.load(open(P))
miss = []
for s in d['shops']:
    e = EN.get(s['id'])
    if not e: miss.append(s['id']); continue
    cuisine, dishes, note, warn, tip, xs = e
    if len(dishes) != len(s["dishes"]): print(s["id"], [x["name"] for x in s["dishes"]]); continue
    for dd, en in zip(s['dishes'], dishes): dd['nameEn'] = en
    s['en'] = {'cuisine': cuisine, 'note': note, 'warn': warn if s.get('warn') else None, 'tip': tip if s.get('tip') else None, 'michelin': MI[s.get('michelin')], 'xhsSummary': xs if (s.get('xhs') or {}).get('summary') else None}
d['nameEnFull'] = 'Düsseldorf'
json.dump(d, open(P, 'w'), ensure_ascii=False, indent=1)
print('missing', miss)
