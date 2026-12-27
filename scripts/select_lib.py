CENTERS = {  # lat, lng, radius km
 'koeln': (50.9384, 6.9583, 9), 'bonn': (50.7339, 7.0982, 7), 'essen': (51.4556, 7.0116, 9), 'dortmund': (51.5136, 7.4653, 8),
 'muenster': (51.9607, 7.6261, 7), 'aachen': (50.7753, 6.0839, 7), 'duisburg': (51.4344, 6.7623, 9), 'bochum': (51.4818, 7.2162, 7),
 'wuppertal': (51.2562, 7.1508, 9), 'bielefeld': (52.0302, 8.5325, 7), 'duesseldorf': (51.2255, 6.785, 9)}
CITY_NAMES = {'koeln': ('科隆', 'Köln'), 'bonn': ('波恩', 'Bonn'), 'essen': ('埃森', 'Essen'), 'dortmund': ('多特蒙德', 'Dortmund'),
 'muenster': ('明斯特', 'Münster'), 'aachen': ('亚琛', 'Aachen'), 'duisburg': ('杜伊斯堡', 'Duisburg'), 'bochum': ('波鸿', 'Bochum'),
 'wuppertal': ('乌珀塔尔', 'Wuppertal'), 'bielefeld': ('比勒费尔德', 'Bielefeld'), 'duesseldorf': ('杜塞尔多夫', 'Düsseldorf')}
# postcode ranges per city (inclusive), used to drop neighbours like Herne/Mülheim/Wülfrath
PLZ = {'koeln': [(50667, 51149)], 'bonn': [(53111, 53229)], 'essen': [(45127, 45359)], 'dortmund': [(44135, 44388)], 'muenster': [(48143, 48167)],
       'aachen': [(52062, 52080)], 'duisburg': [(47051, 47279)], 'bochum': [(44787, 44894)], 'wuppertal': [(42103, 42399)], 'bielefeld': [(33602, 33739)],
       'duesseldorf': [(40210, 40629)]}

# ---- Germany-wide expansion (cities over 200k people) ----
_NEW = {  # id: (zh, en, lat, lng, radius km, [(plz from, plz to)], state, cap, michelin slug candidates)
 'berlin': ('柏林', 'Berlin', 52.5170, 13.3889, 13, [(10115, 14199)], 'BE', 100, ['berlin-region/berlin']),
 'hamburg': ('汉堡', 'Hamburg', 53.5511, 9.9937, 11, [(20095, 22769)], 'HH', 100, ['hamburg-region/hamburg']),
 'muenchen': ('慕尼黑', 'München', 48.1374, 11.5755, 10, [(80331, 81929)], 'BY', 100, ['bayern/mnchen', 'bayern/munchen']),
 'frankfurt': ('法兰克福', 'Frankfurt am Main', 50.1109, 8.6821, 8, [(60306, 60599), (65929, 65936)], 'HE', 70, ['hessen/frankfurt-am-main']),
 'stuttgart': ('斯图加特', 'Stuttgart', 48.7758, 9.1829, 8, [(70173, 70629)], 'BW', 70, ['baden-wurttemberg/stuttgart', 'baden-wrttemberg/stuttgart']),
 'leipzig': ('莱比锡', 'Leipzig', 51.3397, 12.3731, 8, [(4103, 4357)], 'SN', 70, ['sachsen/leipzig']),
 'dresden': ('德累斯顿', 'Dresden', 51.0504, 13.7373, 8, [(1067, 1328)], 'SN', 70, ['sachsen/dresden']),
 'hannover': ('汉诺威', 'Hannover', 52.3759, 9.7320, 8, [(30159, 30659)], 'NI', 70, ['niedersachsen/hannover']),
 'nuernberg': ('纽伦堡', 'Nürnberg', 49.4521, 11.0767, 8, [(90402, 90491)], 'BY', 70, ['bayern/nurnberg', 'bayern/nrnberg']),
 'bremen': ('不来梅', 'Bremen', 53.0793, 8.8017, 9, [(28195, 28779)], 'HB', 70, ['bremen-region/bremen']),
 'mannheim': ('曼海姆', 'Mannheim', 49.4875, 8.4660, 7, [(68159, 68309)], 'BW', 60, ['baden-wurttemberg/mannheim']),
 'karlsruhe': ('卡尔斯鲁厄', 'Karlsruhe', 49.0069, 8.4037, 7, [(76131, 76229)], 'BW', 60, ['baden-wurttemberg/karlsruhe']),
 'freiburg': ('弗赖堡', 'Freiburg im Breisgau', 47.9990, 7.8421, 6, [(79098, 79117)], 'BW', 60, ['baden-wurttemberg/freiburg-im-breisgau', 'baden-wurttemberg/freiburg']),
 'augsburg': ('奥格斯堡', 'Augsburg', 48.3705, 10.8978, 7, [(86150, 86199)], 'BY', 60, ['bayern/augsburg']),
 'wiesbaden': ('威斯巴登', 'Wiesbaden', 50.0782, 8.2398, 7, [(65183, 65207)], 'HE', 60, ['hessen/wiesbaden']),
 'kassel': ('卡塞尔', 'Kassel', 51.3127, 9.4797, 6, [(34117, 34134)], 'HE', 60, ['hessen/kassel']),
 'mainz': ('美因茨', 'Mainz', 49.9929, 8.2473, 6, [(55116, 55131)], 'RP', 60, ['rheinland-pfalz/mainz']),
 'koblenz': ('科布伦茨', 'Koblenz', 50.3569, 7.5890, 6, [(56068, 56077)], 'RP', 60, ['rheinland-pfalz/koblenz']),
 'chemnitz': ('开姆尼茨', 'Chemnitz', 50.8278, 12.9214, 7, [(9111, 9247)], 'SN', 60, ['sachsen/chemnitz']),
 'halle': ('哈雷', 'Halle (Saale)', 51.4825, 11.9697, 7, [(6108, 6132)], 'ST', 60, ['sachsen-anhalt/halle-saale']),
 'magdeburg': ('马格德堡', 'Magdeburg', 52.1205, 11.6276, 7, [(39104, 39130)], 'ST', 60, ['sachsen-anhalt/magdeburg']),
 'erfurt': ('爱尔福特', 'Erfurt', 50.9848, 11.0299, 6, [(99084, 99099)], 'TH', 60, ['thuringen/erfurt']),
 'braunschweig': ('不伦瑞克', 'Braunschweig', 52.2689, 10.5268, 7, [(38100, 38126)], 'NI', 60, ['niedersachsen/braunschweig']),
 'kiel': ('基尔', 'Kiel', 54.3233, 10.1228, 7, [(24103, 24159)], 'SH', 60, ['schleswig-holstein/kiel']),
 'luebeck': ('吕贝克', 'Lübeck', 53.8655, 10.6866, 8, [(23552, 23570)], 'SH', 60, ['schleswig-holstein/lubeck', 'schleswig-holstein/lbeck']),
 'rostock': ('罗斯托克', 'Rostock', 54.0924, 12.0991, 9, [(18055, 18147)], 'MV', 60, ['mecklenburg-vorpommern/rostock']),
 'moenchengladbach': ('门兴格拉德巴赫', 'Mönchengladbach', 51.1805, 6.4428, 7, [(41061, 41239)], 'NW', 60, ['nordrhein-westfalen/monchengladbach']),
 'gelsenkirchen': ('盖尔森基兴', 'Gelsenkirchen', 51.5177, 7.0857, 6, [(45879, 45899)], 'NW', 60, ['nordrhein-westfalen/gelsenkirchen']),
 'krefeld': ('克雷费尔德', 'Krefeld', 51.3388, 6.5853, 6, [(47798, 47839)], 'NW', 60, ['nordrhein-westfalen/krefeld']),
 'oberhausen': ('奥伯豪森', 'Oberhausen', 51.4963, 6.8638, 6, [(46045, 46149)], 'NW', 60, ['nordrhein-westfalen/oberhausen']),
 'heidelberg': ('海德堡', 'Heidelberg', 49.4093, 8.6937, 5, [(69115, 69126)], 'BW', 50, ['baden-wurttemberg/heidelberg']),
 'regensburg': ('雷根斯堡', 'Regensburg', 49.0195, 12.0974, 5, [(93047, 93059)], 'BY', 50, ['bayern/regensburg']),
 'wuerzburg': ('维尔茨堡', 'Würzburg', 49.7925, 9.9320, 5, [(97070, 97084)], 'BY', 50, ['bayern/wurzburg', 'bayern/wrzburg']),
 'potsdam': ('波茨坦', 'Potsdam', 52.3989, 13.0657, 6, [(14467, 14482)], 'BB', 50, ['brandenburg/potsdam']),
 'bamberg': ('班贝格', 'Bamberg', 49.8916, 10.8868, 4, [(96047, 96052)], 'BY', 40, ['bayern/bamberg']),
 'ulm': ('乌尔姆', 'Ulm', 48.3984, 9.9916, 5, [(89073, 89081)], 'BW', 40, ['baden-wurttemberg/ulm']),
 'goettingen': ('哥廷根', 'Göttingen', 51.5413, 9.9158, 5, [(37073, 37085)], 'NI', 40, ['niedersachsen/gottingen', 'niedersachsen/gttingen']),
 'konstanz': ('康斯坦茨', 'Konstanz', 47.6633, 9.1753, 4, [(78462, 78467)], 'BW', 40, ['baden-wurttemberg/konstanz']),
}
# ---- France: Paris + Riviera + Provence ----
_NEW_FR = {
 'paris': ('巴黎', 'Paris', 48.8566, 2.3450, 7, [(75001, 75020), (75116, 75116)], 'IDF', 200, ['ile-de-france/paris']),
 'marseille': ('马赛', 'Marseille', 43.2965, 5.3698, 7, [(13001, 13016)], 'PACA', 70, ['provence-alpes-cote-dazur/marseille']),
 'nice': ('尼斯', 'Nice', 43.7020, 7.2620, 5, [(6000, 6300)], 'PACA', 70, ['provence-alpes-cote-dazur/nice']),
 'aix': ('艾克斯', 'Aix-en-Provence', 43.5283, 5.4497, 5, [(13080, 13100), (13290, 13290), (13540, 13540)], 'PACA', 50, ['provence-alpes-cote-dazur/aix-en-provence']),
 'cannes': ('戛纳', 'Cannes', 43.5528, 7.0174, 4, [(6150, 6150), (6400, 6400)], 'PACA', 40, ['provence-alpes-cote-dazur/cannes']),
 'avignon': ('阿维尼翁', 'Avignon', 43.9493, 4.8055, 4, [(84000, 84000), (84140, 84140)], 'PACA', 40, ['provence-alpes-cote-dazur/avignon']),
 'monaco': ('摩纳哥', 'Monaco', 43.7384, 7.4246, 2, [(98000, 98000)], 'MC', 40, ['monaco-region/monaco']),
 'lyon': ('里昂', 'Lyon', 45.7640, 4.8357, 5, [(69001, 69009)], 'ARA', 100, ['auvergne-rhone-alpes/lyon']),
 'bordeaux': ('波尔多', 'Bordeaux', 44.8378, -0.5792, 5, [(33000, 33000), (33100, 33100), (33200, 33200), (33300, 33300), (33800, 33800)], 'NAQ', 60, ['nouvelle-aquitaine/bordeaux']),
 'toulouse': ('图卢兹', 'Toulouse', 43.6047, 1.4442, 5, [(31000, 31500)], 'OCC', 60, ['occitanie/toulouse']),
 'strasbourg': ('斯特拉斯堡', 'Strasbourg', 48.5734, 7.7521, 5, [(67000, 67000), (67100, 67100), (67200, 67200)], 'GES', 60, ['grand-est/strasbourg']),
 'lille': ('里尔', 'Lille', 50.6292, 3.0573, 4, [(59000, 59000), (59160, 59160), (59260, 59260), (59777, 59777), (59800, 59800)], 'HDF', 60, ['hauts-de-france/lille']),
 'colmar': ('科尔马', 'Colmar', 48.0794, 7.3585, 3, [(68000, 68000)], 'GES', 40, ['grand-est/colmar']),
 'annecy': ('安纳西', 'Annecy', 45.8992, 6.1294, 3, [(74000, 74000), (74370, 74370), (74600, 74600), (74940, 74940), (74960, 74960)], 'ARA', 40, ['auvergne-rhone-alpes/annecy']),
 'dijon': ('第戎', 'Dijon', 47.3220, 5.0415, 3, [(21000, 21000)], 'BFC', 40, ['bourgogne-franche-comte/dijon']),
 'reims': ('兰斯', 'Reims', 49.2583, 4.0317, 3, [(51100, 51100)], 'GES', 40, ['grand-est/reims']),
 'biarritz': ('比亚里茨', 'Biarritz', 43.4832, -1.5586, 3, [(64200, 64200)], 'NAQ', 40, ['nouvelle-aquitaine/biarritz']),
 'nantes': ('南特', 'Nantes', 47.2184, -1.5536, 5, [(44000, 44000), (44100, 44100), (44200, 44200), (44300, 44300)], 'PDL', 60, ['pays-de-la-loire/nantes']),
 'montpellier': ('蒙彼利埃', 'Montpellier', 43.6108, 3.8767, 5, [(34000, 34000), (34070, 34070), (34080, 34080), (34090, 34090)], 'OCC', 60, ['occitanie/montpellier']),
 'rennes': ('雷恩', 'Rennes', 48.1173, -1.6778, 5, [(35000, 35000), (35200, 35200), (35700, 35700)], 'BRE', 60, ['bretagne/rennes']),
 'saintmalo': ('圣马洛', 'Saint-Malo', 48.6493, -2.0257, 4, [(35400, 35400)], 'BRE', 40, ['bretagne/saint-malo']),
 'rouen': ('鲁昂', 'Rouen', 49.4432, 1.0999, 4, [(76000, 76000), (76100, 76100)], 'NMD', 40, ['normandie/rouen']),
 'grenoble': ('格勒诺布尔', 'Grenoble', 45.1885, 5.7245, 4, [(38000, 38000), (38100, 38100)], 'ARA', 40, ['auvergne-rhone-alpes/grenoble']),
 'nancy': ('南锡', 'Nancy', 48.6921, 6.1844, 4, [(54000, 54000), (54100, 54100)], 'GES', 40, ['grand-est/nancy']),
 'nimes': ('尼姆', 'Nîmes', 43.8367, 4.3601, 4, [(30000, 30000), (30900, 30900)], 'OCC', 40, ['occitanie/nimes']),
 'tours': ('图尔', 'Tours', 47.3941, 0.6848, 4, [(37000, 37000), (37100, 37100), (37200, 37200)], 'CVL', 40, ['centre-val-de-loire/tours']),
 'carcassonne': ('卡尔卡松', 'Carcassonne', 43.2130, 2.3491, 4, [(11000, 11000)], 'OCC', 40, ['occitanie/carcassonne']),
 'chamonix': ('霞慕尼', 'Chamonix', 45.9237, 6.8694, 4, [(74400, 74400)], 'ARA', 40, ['auvergne-rhone-alpes/chamonix-mont-blanc']),
 'antibes': ('昂蒂布', 'Antibes', 43.5808, 7.1251, 4, [(6160, 6160), (6600, 6600)], 'PACA', 40, ['provence-alpes-cote-dazur/antibes']),
}
STATES = {'NW': ('北莱茵-威斯特法伦州', 'North Rhine-Westphalia'), 'BE': ('柏林', 'Berlin'), 'HH': ('汉堡', 'Hamburg'), 'HB': ('不来梅', 'Bremen'),
          'BY': ('巴伐利亚州', 'Bavaria'), 'BW': ('巴登-符腾堡州', 'Baden-Württemberg'), 'HE': ('黑森州', 'Hesse'), 'RP': ('莱茵兰-普法尔茨州', 'Rhineland-Palatinate'),
          'SN': ('萨克森州', 'Saxony'), 'ST': ('萨克森-安哈尔特州', 'Saxony-Anhalt'), 'TH': ('图林根州', 'Thuringia'), 'NI': ('下萨克森州', 'Lower Saxony'),
          'SH': ('石勒苏益格-荷尔斯泰因州', 'Schleswig-Holstein'), 'MV': ('梅克伦堡-前波莫瑞州', 'Mecklenburg-Western Pomerania'), 'BB': ('勃兰登堡州', 'Brandenburg'),
          'IDF': ('法兰西岛', 'Île-de-France'), 'PACA': ('普罗旺斯-阿尔卑斯-蓝色海岸', "Provence-Alpes-Côte d'Azur"), 'MC': ('摩纳哥', 'Monaco'),
          'ARA': ('奥弗涅-罗讷-阿尔卑斯', 'Auvergne-Rhône-Alpes'), 'NAQ': ('新阿基坦', 'Nouvelle-Aquitaine'), 'OCC': ('奥克西塔尼', 'Occitanie'),
          'GES': ('大东部', 'Grand Est'), 'NMD': ('诺曼底', 'Normandy'), 'HDF': ('上法兰西', 'Hauts-de-France'), 'BFC': ('勃艮第-弗朗什-孔泰', 'Bourgogne-Franche-Comté'),
          'PDL': ('卢瓦尔河地区', 'Pays de la Loire'), 'BRE': ('布列塔尼', 'Brittany'), 'CVL': ('中央-卢瓦尔河谷', 'Centre-Val de Loire')}
STATE = {c: 'NW' for c in CENTERS}
CAP = {c: 60 for c in CENTERS}
MICHELIN_SLUGS = {}
for _id, (_zh, _en, _lat, _lng, _r, _plz, _st, _cap, _slugs) in _NEW.items():
    CENTERS[_id] = (_lat, _lng, _r); CITY_NAMES[_id] = (_zh, _en); PLZ[_id] = _plz
    STATE[_id] = _st; CAP[_id] = _cap; MICHELIN_SLUGS[_id] = _slugs
COUNTRY = {c: 'DE' for c in CENTERS}
for _id, (_zh, _en, _lat, _lng, _r, _plz, _st, _cap, _slugs) in _NEW_FR.items():
    CENTERS[_id] = (_lat, _lng, _r); CITY_NAMES[_id] = (_zh, _en); PLZ[_id] = _plz
    STATE[_id] = _st; CAP[_id] = _cap; MICHELIN_SLUGS[_id] = _slugs; COUNTRY[_id] = 'FR'

# ---- more countries (same tuple format; postcode ranges use that country's digit count, see POSTCODE_DIGITS) ----
_NEW_MORE = {
 'IT': {
  'padova': ('帕多瓦', 'Padua', 45.4064, 11.8768, 4, [(35121, 35143)], 'VEN', 40, ['veneto/padova']),
  'como': ('科莫', 'Como', 45.8081, 9.0852, 4, [(22100, 22100)], 'LOM', 40, ['lombardia/como']),
  'roma': ('罗马', 'Rome', 41.8986, 12.4769, 7, [(118, 199)], 'LAZ', 150, ['lazio/roma']),
  'milano': ('米兰', 'Milan', 45.4642, 9.1900, 6, [(20121, 20162)], 'LOM', 100, ['lombardia/milano']),
  'firenze': ('佛罗伦萨', 'Florence', 43.7696, 11.2558, 5, [(50121, 50145)], 'TOS', 80, ['toscana/firenze']),
  'venezia': ('威尼斯', 'Venice', 45.4380, 12.3358, 5, [(30121, 30176)], 'VEN', 60, ['veneto/venezia']),
  'napoli': ('那不勒斯', 'Naples', 40.8518, 14.2681, 5, [(80121, 80147)], 'CAM', 60, ['campania/napoli']),
  'bologna': ('博洛尼亚', 'Bologna', 44.4949, 11.3426, 5, [(40121, 40141)], 'EMR', 60, ['emilia-romagna/bologna']),
  'torino': ('都灵', 'Turin', 45.0703, 7.6869, 5, [(10121, 10156)], 'PIE', 50, ['piemonte/torino']),
  'verona': ('维罗纳', 'Verona', 45.4384, 10.9916, 4, [(37121, 37142)], 'VEN', 40, ['veneto/verona']),
  'palermo': ('巴勒莫', 'Palermo', 38.1157, 13.3615, 5, [(90121, 90151)], 'SIC', 40, ['sicilia/palermo']),
  'cagliari': ('卡利亚里', 'Cagliari', 39.2238, 9.1217, 4, [(9121, 9134)], 'SAR', 50, ['sardegna/cagliari']),
  'bergamo': ('贝加莫', 'Bergamo', 45.6983, 9.6773, 4, [(24121, 24129)], 'LOM', 40, ['lombardia/bergamo']),
  'lucca': ('卢卡', 'Lucca', 43.8429, 10.5027, 4, [(55100, 55100)], 'TOS', 40, ['toscana/lucca']),
  'parma': ('帕尔马', 'Parma', 44.8015, 10.3279, 4, [(43121, 43126)], 'EMR', 50, ['emilia-romagna/parma']),
  'modena': ('摩德纳', 'Modena', 44.6471, 10.9252, 4, [(41121, 41126)], 'EMR', 50, ['emilia-romagna/modena']),
  'siena': ('锡耶纳', 'Siena', 43.3188, 11.3308, 4, [(53100, 53100)], 'TOS', 40, ['toscana/siena']),
  'pisa': ('比萨', 'Pisa', 43.7228, 10.4017, 4, [(56121, 56128)], 'TOS', 40, ['toscana/pisa']),
  'sorrento': ('索伦托', 'Sorrento', 40.6263, 14.3758, 4, [(80061, 80067)], 'CAM', 40, ['campania/sorrento']),
  'genova': ('热那亚', 'Genoa', 44.4073, 8.9339, 4, [(16121, 16167)], 'LIG', 60, ['liguria/genova']),
  'catania': ('卡塔尼亚', 'Catania', 37.5023, 15.0873, 4, [(95121, 95131)], 'SIC', 50, ['sicilia/catania']),
  'lecce': ('莱切', 'Lecce', 40.3515, 18.1750, 4, [(73100, 73100)], 'PUG', 40, ['puglia/lecce']),
  'trento': ('特伦托', 'Trento', 46.0748, 11.1217, 4, [(38121, 38123)], 'TAA', 40, ['trentino-alto-adige/trento']),
  'perugia': ('佩鲁贾', 'Perugia', 43.1107, 12.3908, 4, [(6121, 6135)], 'UMB', 40, ['umbria/perugia']),
  'bari': ('巴里', 'Bari', 41.1253, 16.8667, 4, [(70121, 70132)], 'PUG', 50, ['puglia/bari']),
 },
 'ES': {
  'oviedo': ('奥维耶多', 'Oviedo', 43.3614, -5.8494, 4, [(33001, 33013)], 'AST', 40, ['principado-de-asturias/oviedo']),
  'pamplona': ('潘普洛纳', 'Pamplona', 42.8125, -1.6458, 4, [(31001, 31016)], 'NAV', 40, ['comunidad-foral-de-navarra/pamplona']),
  'madrid': ('马德里', 'Madrid', 40.4168, -3.7038, 7, [(28001, 28055)], 'MAD', 150, ['comunidad-de-madrid/madrid']),
  'barcelona': ('巴塞罗那', 'Barcelona', 41.3874, 2.1686, 6, [(8001, 8042)], 'CAT', 150, ['catalunya/barcelona']),
  'sevilla': ('塞维利亚', 'Seville', 37.3891, -5.9845, 5, [(41001, 41020)], 'AND', 60, ['andalucia/sevilla']),
  'santiago': ('圣地亚哥-德孔波斯特拉', 'Santiago de Compostela', 42.8782, -8.5448, 4, [(15701, 15707)], 'GLC', 50, ['galicia/santiago-de-compostela']),
  'cordoba': ('科尔多瓦', 'Córdoba', 37.8845, -4.7796, 4, [(14001, 14014)], 'AND', 50, ['andalucia/cordoba']),
  'cadiz': ('加的斯', 'Cádiz', 36.5271, -6.2886, 4, [(11001, 11012)], 'AND', 40, ['andalucia/cadiz']),
  'zaragoza': ('萨拉戈萨', 'Zaragoza', 41.6488, -0.8891, 5, [(50001, 50021)], 'ARG', 50, ['aragon/zaragoza']),
  'palma': ('帕尔马', 'Palma', 39.5696, 2.6502, 4, [(7001, 7015)], 'BAL', 50, ['islas-baleares/palma']),
  'salamanca': ('萨拉曼卡', 'Salamanca', 40.9701, -5.6635, 4, [(37001, 37008)], 'CYL', 40, ['castilla-y-leon/salamanca']),
  'toledo': ('托莱多', 'Toledo', 39.8628, -4.0273, 4, [(45001, 45008)], 'CLM', 40, []),
  'alicante': ('阿利坎特', 'Alicante', 38.3452, -0.4810, 4, [(3001, 3016)], 'VAL', 40, []),
  'valencia': ('瓦伦西亚', 'Valencia', 39.4699, -0.3763, 5, [(46001, 46026)], 'VAL', 60, ['comunidad-valenciana/valencia']),
  'sansebastian': ('圣塞巴斯蒂安', 'San Sebastián', 43.3183, -1.9812, 4, [(20001, 20018)], 'PV', 60, ['pais-vasco/es-donostia-san-sebastian']),
  'bilbao': ('毕尔巴鄂', 'Bilbao', 43.2630, -2.9350, 4, [(48001, 48015)], 'PV', 40, ['pais-vasco/bilbao']),
  'malaga': ('马拉加', 'Málaga', 36.7213, -4.4214, 5, [(29001, 29018)], 'AND', 40, ['andalucia/malaga']),
  'granada': ('格拉纳达', 'Granada', 37.1773, -3.5986, 4, [(18001, 18015)], 'AND', 40, ['andalucia/granada']),
 },
 'NL': {
  'eindhoven': ('埃因霍温', 'Eindhoven', 51.4416, 5.4697, 4, [(5611, 5658)], 'NBR', 40, ['noord-brabant/eindhoven']),
  'haarlem': ('哈勒姆', 'Haarlem', 52.3874, 4.6462, 3, [(2011, 2037)], 'NHO', 40, ['noord-holland/haarlem']),
  'groningen': ('格罗宁根', 'Groningen', 53.2194, 6.5665, 4, [(9711, 9747)], 'GRO', 40, ['groningen/groningen']),
  'maastricht': ('马斯特里赫特', 'Maastricht', 50.8514, 5.6910, 4, [(6211, 6229)], 'LIM', 40, ['limburg/maastricht']),
  'amsterdam': ('阿姆斯特丹', 'Amsterdam', 52.3676, 4.9041, 6, [(1011, 1109)], 'NHO', 100, ['noord-holland/amsterdam']),
  'rotterdam': ('鹿特丹', 'Rotterdam', 51.9244, 4.4777, 6, [(3011, 3089)], 'ZHO', 50, ['zuid-holland/rotterdam']),
  'utrecht': ('乌得勒支', 'Utrecht', 52.0907, 5.1214, 4, [(3511, 3585)], 'UTR', 40, ['utrecht/utrecht']),
  'denhaag': ('海牙', 'The Hague', 52.0705, 4.3007, 5, [(2491, 2599)], 'ZHO', 40, ['zuid-holland/den-haag']),
 },
 'BE': {
  'leuven': ('鲁汶', 'Leuven', 50.8798, 4.7005, 3, [(3000, 3012)], 'VBR', 40, ['vlaams-brabant/leuven']),
  'liege': ('列日', 'Liège', 50.6326, 5.5797, 4, [(4000, 4032)], 'WAL', 40, ['liege/liege']),
  'bruxelles': ('布鲁塞尔', 'Brussels', 50.8503, 4.3517, 5, [(1000, 1210)], 'BRU', 80, ['bruxelles-capitale/bruxelles']),
  'antwerpen': ('安特卫普', 'Antwerp', 51.2194, 4.4025, 5, [(2000, 2060), (2140, 2140), (2600, 2600)], 'VLG', 50, ['antwerpen/be-antwerpen']),
  'gent': ('根特', 'Ghent', 51.0543, 3.7174, 4, [(9000, 9052)], 'VLG', 40, ['oost-vlaanderen/gent']),
  'brugge': ('布鲁日', 'Bruges', 51.2093, 3.2247, 4, [(8000, 8200)], 'VLG', 40, ['west-vlaanderen/brugge']),
 },
 'CH': {
  'stgallen': ('圣加仑', 'St. Gallen', 47.4245, 9.3767, 3, [(9000, 9016)], 'SG', 40, ['sankt-gallen-region/sankt-gallen']),
  'lugano': ('卢加诺', 'Lugano', 46.0037, 8.9511, 4, [(6900, 6912)], 'TI', 40, ['ticino/lugano']),
  'zuerich': ('苏黎世', 'Zürich', 47.3769, 8.5417, 5, [(8001, 8064)], 'ZRH', 60, ['zurich-region/zurich']),
  'geneve': ('日内瓦', 'Geneva', 46.2044, 6.1432, 4, [(1201, 1209)], 'GE', 50, ['geneve-region/geneve']),
  'lausanne': ('洛桑', 'Lausanne', 46.5197, 6.6323, 4, [(1000, 1018)], 'VD', 40, ['vaud/lausanne']),
  'basel': ('巴塞尔', 'Basel', 47.5596, 7.5886, 4, [(4001, 4059)], 'BS', 40, ['basel-stadt/basel']),
  'luzern': ('卢塞恩', 'Lucerne', 47.0502, 8.3093, 4, [(6002, 6015)], 'LU', 40, ['luzern-region/luzern']),
  'bern': ('伯尔尼', 'Bern', 46.9480, 7.4474, 4, [(3001, 3027)], 'BRN', 40, ['bern-region/bern']),
 },
 'PT': {
  'braga': ('布拉加', 'Braga', 41.5454, -8.4265, 4, [(4700, 4719)], 'BRG', 40, ['braga-region/braga']),
  'lisboa': ('里斯本', 'Lisbon', 38.7223, -9.1393, 6, [(1000, 1998)], 'LIS', 100, ['lisboa-region/lisboa']),
  'porto': ('波尔图', 'Porto', 41.1579, -8.6291, 5, [(4000, 4369)], 'NOR', 60, ['porto-region/porto']),
  'coimbra': ('科英布拉', 'Coimbra', 40.2033, -8.4103, 4, [(3000, 3049)], 'CEN', 40, ['coimbra/coimbra']),
  'faro': ('法鲁', 'Faro', 37.0194, -7.9304, 4, [(8000, 8009)], 'ALG', 40, ['faro-region/faro']),
 },
 'CZ': {
  'brno': ('布尔诺', 'Brno', 49.1951, 16.6068, 5, [(60200, 64400)], 'JMK', 40, []),
  'praha': ('布拉格', 'Prague', 50.0755, 14.4378, 6, [(10000, 19999)], 'PRG', 80, ['prague/prague']),
 },
 'HU': {
  'debrecen': ('德布勒森', 'Debrecen', 47.5316, 21.6273, 4, [(4000, 4032)], 'HAJ', 40, ['hajdu-bihar/debrecen']),
  'budapest': ('布达佩斯', 'Budapest', 47.4979, 19.0402, 6, [(1011, 1239)], 'BUD', 80, ['central-hungary/budapest']),
 },
 'DK': {
  'odense': ('欧登塞', 'Odense', 55.4038, 10.4024, 4, [(5000, 5270)], 'SDK', 40, ['southern-denmark/odense']),
  'kobenhavn': ('哥本哈根', 'Copenhagen', 55.6761, 12.5683, 5, [(1050, 2500)], 'HOV', 80, ['capital-region/copenhagen']),
  'aarhus': ('奥胡斯', 'Aarhus', 56.1629, 10.2039, 4, [(8000, 8270)], 'MJY', 40, ['central-denmark/aarhus']),
 },
 'SE': {
  'uppsala': ('乌普萨拉', 'Uppsala', 59.8586, 17.6389, 4, [(75000, 75759)], 'UPP', 40, []),
  'stockholm': ('斯德哥尔摩', 'Stockholm', 59.3293, 18.0686, 6, [(10000, 19999)], 'STO', 80, ['stockholm-region/stockholm']),
  'goteborg': ('哥德堡', 'Gothenburg', 57.7089, 11.9746, 5, [(40000, 41999)], 'VGO', 50, ['vastra-gotaland/gothenburg']),
  'malmo': ('马尔默', 'Malmö', 55.6050, 13.0038, 4, [(21100, 21799)], 'SKA', 40, ['skane/malmo']),
 },
 'NO': {
  'oslo': ('奥斯陆', 'Oslo', 59.9139, 10.7522, 5, [(1, 1299)], 'OSL', 60, ['oslo-region/oslo']),
  'bergen': ('卑尔根', 'Bergen', 60.3913, 5.3221, 4, [(5003, 5099)], 'VLD', 40, ['hordaland/bergen']),
  'stavanger': ('斯塔万格', 'Stavanger', 58.9700, 5.7331, 4, [(4001, 4099)], 'ROG', 40, ['rogaland/stavanger']),
  'trondheim': ('特隆赫姆', 'Trondheim', 63.4305, 10.3951, 4, [(7010, 7099)], 'TRL', 40, ['trondelag/trondheim']),
 },
 'PL': {
  'poznan': ('波兹南', 'Poznań', 52.4064, 16.9252, 5, [(60001, 61999)], 'WLK', 40, []),
  'warszawa': ('华沙', 'Warsaw', 52.2297, 21.0122, 6, [(1, 4999)], 'MAZ', 60, ['masovia/warsaw']),
  'gdansk': ('格但斯克', 'Gdańsk', 54.3520, 18.6466, 5, [(80001, 80999)], 'POM', 40, []),
  'wroclaw': ('弗罗茨瓦夫', 'Wrocław', 51.1079, 17.0385, 5, [(50001, 54999)], 'DSL', 40, []),
  'krakow': ('克拉科夫', 'Kraków', 50.0647, 19.9450, 5, [(30001, 31999)], 'MPL', 60, ['lesser-poland/krakow']),
 },
 'GR': {
  'athina': ('雅典', 'Athens', 37.9838, 23.7275, 6, [(10000, 11899)], 'ATT', 80, ['attica/athens']),
  'chania': ('哈尼亚', 'Chania', 35.5138, 24.0180, 4, [(73100, 73136)], 'CRT', 40, []),
  'heraklion': ('伊拉克利翁', 'Heraklion', 35.3387, 25.1442, 5, [(71201, 71601)], 'CRT', 40, []),
  'rhodes': ('罗得岛', 'Rhodes', 36.4349, 28.2176, 4, [(85100, 85133)], 'SAE', 40, []),
  'santorini': ('圣托里尼', 'Santorini', 36.4167, 25.4317, 9, [(84700, 84703)], 'SAE', 40, []),
  'corfu': ('科孚', 'Corfu', 39.6243, 19.9217, 4, [(49100, 49132)], 'CFU', 35, []),
  'thessaloniki': ('塞萨洛尼基', 'Thessaloniki', 40.6401, 22.9444, 5, [(54000, 56799)], 'CMA', 50, []),
 },
 'HR': {
  'zadar': ('扎达尔', 'Zadar', 44.1194, 15.2314, 4, [(23000, 23000)], 'ZAD', 40, ['zadar-region/zadar']),
  'rovinj': ('罗维尼', 'Rovinj', 45.0812, 13.6387, 3, [(52210, 52210)], 'ISR', 35, []),
  'zagreb': ('萨格勒布', 'Zagreb', 45.8150, 15.9819, 5, [(10000, 10999)], 'ZAG', 60, ['zagreb-region/zagreb']),
  'split': ('斯普利特', 'Split', 43.5081, 16.4402, 4, [(21000, 21999)], 'SPL', 40, ['split-dalmatia/split']),
  'dubrovnik': ('杜布罗夫尼克', 'Dubrovnik', 42.6507, 18.0944, 4, [(20000, 20999)], 'DBK', 40, ['dubrovnik-neretva/dubrovnik']),
 },
 'FI': {
  'turku': ('图尔库', 'Turku', 60.4518, 22.2666, 4, [(20100, 20900)], 'VSU', 40, ['southwest-finland/turku']),
  'tampere': ('坦佩雷', 'Tampere', 61.4978, 23.7610, 4, [(33100, 33900)], 'PIR', 40, []),
  'helsinki': ('赫尔辛基', 'Helsinki', 60.1699, 24.9384, 5, [(100, 990)], 'UUS', 60, ['uusimaa/helsinki']),
 },
 'TR': {
  'bodrum': ('博德鲁姆', 'Bodrum', 37.0344, 27.4305, 5, [(48400, 48483)], 'MUG', 40, []),
  'antalya': ('安塔利亚', 'Antalya', 36.8869, 30.7040, 6, [(7000, 7999)], 'ANT', 40, []),
  'izmir': ('伊兹密尔', 'İzmir', 38.4237, 27.1428, 6, [(35000, 35999)], 'IZM', 50, []),
  'istanbul': ('伊斯坦布尔', 'Istanbul', 41.0310, 28.9784, 8, [(34000, 34999)], 'IST', 100, ['istanbul-province/istanbul']),
 },
 'EE': {
  'tartu': ('塔尔图', 'Tartu', 58.3780, 26.7290, 4, [(50050, 51014)], 'TAR', 40, []),
  'tallinn': ('塔林', 'Tallinn', 59.4370, 24.7536, 4, [(10000, 13999)], 'HAR', 50, ['harju/tallinn']),
 },
 'LU': {
  'luxembourg': ('卢森堡', 'Luxembourg', 49.6116, 6.1319, 3, [(1009, 2999)], 'LUX', 40, ['luxembourg/luxembourg']),
 },
 'IS': {
  'reykjavik': ('雷克雅未克', 'Reykjavík', 64.1466, -21.9426, 4, [(101, 116)], 'REY', 40, ['capital-region-iceland/reykjavik']),
 },
 'RS': {
  'novisad': ('诺维萨德', 'Novi Sad', 45.2551, 19.8452, 4, [(21000, 21138)], 'VOJ', 40, []),
  'beograd': ('贝尔格莱德', 'Belgrade', 44.8176, 20.4633, 5, [(11000, 11999)], 'BEG', 50, ['belgrade-region/belgrade']),
 },
 'MT': {
  'valletta': ('瓦莱塔', 'Valletta', 35.9050, 14.4970, 6, [(16382, 16382), (4874, 4874), (14188, 14188), (14401, 14401), (5823, 5823), (9994, 9994), (12205, 12205), (14489, 14489), (1951, 1951), (7086, 7086), (1821, 1821), (8332, 8332)], 'MLT', 50, ['malta-south-eastern-region/valletta', 'malta-central-region/st-julian-s', 'malta-central-region/sliema']),
 },
 'SI': {
  'maribor': ('马里博尔', 'Maribor', 46.5547, 15.6459, 4, [(2000, 2000)], 'MBX', 35, []),
  'ljubljana': ('卢布尔雅那', 'Ljubljana', 46.0511, 14.5051, 4, [(1000, 1261)], 'LJU', 40, ['central-slovenia/ljubljana']),
 },
 'SK': {
  'kosice': ('科希策', 'Košice', 48.7164, 21.2611, 4, [(4001, 4199)], 'KSC', 40, []),
  'bratislava': ('布拉迪斯拉发', 'Bratislava', 48.1486, 17.1077, 4, [(81101, 85199)], 'BRA', 50, []),
 },
 'LV': {
  'riga': ('里加', 'Riga', 56.9496, 24.1052, 4, [(1001, 1084)], 'RIX', 50, []),
 },
 'LT': {
  'kaunas': ('考纳斯', 'Kaunas', 54.8985, 23.9036, 4, [(44000, 52999)], 'KUN', 40, []),
  'vilnius': ('维尔纽斯', 'Vilnius', 54.6872, 25.2797, 4, [(1001, 14999)], 'VNO', 50, []),
 },
 'BG': {
  'plovdiv': ('普罗夫迪夫', 'Plovdiv', 42.1354, 24.7453, 4, [(4000, 4030)], 'PDV', 40, []),
  'sofia': ('索非亚', 'Sofia', 42.6977, 23.3219, 5, [(1000, 1799)], 'SOF', 50, []),
 },
 'RO': {
  'cluj': ('克卢日-纳波卡', 'Cluj-Napoca', 46.7712, 23.6236, 4, [(400001, 400999)], 'CLJ', 40, []),
  'bucuresti': ('布加勒斯特', 'Bucharest', 44.4268, 26.1025, 6, [(10000, 79999)], 'BUC', 60, []),
 },
 'BA': {
  'mostar': ('莫斯塔尔', 'Mostar', 43.3438, 17.8078, 4, [(88000, 88208)], 'HNK', 35, []),
  'sarajevo': ('萨拉热窝', 'Sarajevo', 43.8563, 18.4131, 4, [(71000, 71999)], 'SJJ', 50, []),
 },
 'ME': {
  'budva': ('布德瓦', 'Budva', 42.2864, 18.8400, 4, [(85310, 85315)], 'BDV', 35, []),
  'kotor': ('科托尔', 'Kotor', 42.4247, 18.7712, 5, [(85330, 85339), (85320, 85320)], 'KOT', 40, []),
 },
 'AL': {
  'tirana': ('地拉那', 'Tirana', 41.3275, 19.8187, 4, [(1001, 1099)], 'TIA', 50, []),
 },
 'CY': {
  'nicosia': ('尼科西亚', 'Nicosia', 35.1729, 33.3617, 5, [(1010, 2999)], 'NIC', 50, []),
  'limassol': ('利马索尔', 'Limassol', 34.6786, 33.0413, 5, [(3010, 4199)], 'LMS', 50, []),
 },
 'MK': {
  'skopje': ('斯科普里', 'Skopje', 41.9965, 21.4314, 5, [(1000, 1060)], 'SKP', 50, []),
  'ohrid': ('奥赫里德', 'Ohrid', 41.1172, 20.8016, 4, [(6000, 6000)], 'OHD', 35, []),
 },
 'GE': {
  'tbilisi': ('第比利斯', 'Tbilisi', 41.6938, 44.8015, 5, [(100, 194)], 'TBS', 60, []),
  'batumi': ('巴统', 'Batumi', 41.6461, 41.6405, 4, [(6000, 6099)], 'BUS', 40, []),
 },
 'AM': {
  'yerevan': ('埃里温', 'Yerevan', 40.1811, 44.5136, 5, [(1, 99)], 'EVN', 50, []),
 },
 'MD': {
  'chisinau': ('基希讷乌', 'Chișinău', 47.0105, 28.8638, 5, [(2001, 2075)], 'KIV', 45, []),
 },
 'GB': {
  'belfast': ('贝尔法斯特', 'Belfast', 54.5973, -5.9301, 4, [(74, 74)], 'NIR', 50, ['belfast-region/belfast']),
  'bristol': ('布里斯托', 'Bristol', 51.4545, -2.5879, 4, [(73, 73)], 'BRS', 50, []),
  'brighton': ('布莱顿', 'Brighton', 50.8225, -0.1372, 4, [(68, 68)], 'ESX', 40, ['east-sussex/brighton-and-hove']),
  'york': ('约克', 'York', 53.9590, -1.0815, 3, [(690, 690)], 'NYK', 40, ['york-region/york']),
  'newcastle': ('纽卡斯尔', 'Newcastle', 54.9783, -1.6178, 4, [(383, 383)], 'TWR', 40, ['tyne-and-wear/newcastle-upon-tyne']),
  'london': ('伦敦', 'London', 51.5115, -0.1160, 9, [(5, 5), (138, 138), (14, 14), (401, 401), (518, 518), (536, 536), (23, 23), (624, 624)], 'LDN', 200, ['greater-london/london']),
  'edinburgh': ('爱丁堡', 'Edinburgh', 55.9533, -3.1883, 4, [(143, 143)], 'EDH', 60, ['city-of-edinburgh/edinburgh']),
  'manchester': ('曼彻斯特', 'Manchester', 53.4808, -2.2426, 5, [(13, 13)], 'MAN', 50, ['greater-manchester/manchester']),
  'glasgow': ('格拉斯哥', 'Glasgow', 55.8609, -4.2514, 5, [(7, 7)], 'EDH', 60, ['glasgow-city/glasgow']),
  'birmingham': ('伯明翰', 'Birmingham', 52.4797, -1.9027, 5, [(2, 2)], 'WMD', 60, ['west-midlands/birmingham']),
  'liverpool': ('利物浦', 'Liverpool', 53.4058, -2.9800, 4, [(12, 12)], 'MSY', 50, ['merseyside/liverpool']),
  'bath': ('巴斯', 'Bath', 51.3811, -2.3590, 3, [(55, 55)], 'SOM', 40, ['bath-and-north-east-somerset/bath']),
  'oxford': ('牛津', 'Oxford', 51.7534, -1.2540, 3, [(429, 429)], 'OXF', 40, ['oxfordshire/oxford']),
  'cambridge': ('剑桥', 'Cambridge', 52.2053, 0.1218, 3, [(83, 83)], 'CAM', 40, ['cambridgeshire/cambridge']),
 },
 'IE': {
  'limerick': ('利默里克', 'Limerick', 52.6638, -8.6267, 4, [(8694, 8694)], 'LMK', 40, ['limerick/limerick']),
  'dublin': ('都柏林', 'Dublin', 53.3438, -6.2588, 5, [(1, 24), (99, 99)], 'DUB', 80, ['dublin/dublin']),
  'cork': ('科克', 'Cork', 51.8985, -8.4756, 4, [(8412, 8412), (8423, 8423)], 'COR', 50, ['cork/cork']),
  'galway': ('戈尔韦', 'Galway', 53.2719, -9.0490, 3, [(7291, 7291)], 'GAL', 40, ['galway/galway']),
 },
 'AT': {
  'klagenfurt': ('克拉根福', 'Klagenfurt', 46.6249, 14.3050, 4, [(9020, 9073)], 'KTN', 40, []),
  'linz': ('林茨', 'Linz', 48.3069, 14.2858, 4, [(4020, 4040)], 'OOE', 40, []),
  'wien': ('维也纳', 'Vienna', 48.2082, 16.3738, 7, [(1010, 1230)], 'WIE', 100, ['vienna/wien']),
  'salzburg': ('萨尔茨堡', 'Salzburg', 47.8095, 13.0550, 4, [(5020, 5026)], 'SBG', 50, ['salzburg-region/salzburg']),
  'innsbruck': ('因斯布鲁克', 'Innsbruck', 47.2692, 11.4041, 4, [(6020, 6080)], 'TIR', 40, []),
  'graz': ('格拉茨', 'Graz', 47.0707, 15.4395, 4, [(8010, 8055)], 'STM', 40, []),
 },
}
STATES.update({
 'LAZ': ('拉齐奥', 'Lazio'), 'LOM': ('伦巴第', 'Lombardy'), 'ARG': ('阿拉贡', 'Aragon'), 'TOS': ('托斯卡纳', 'Tuscany'), 'VEN': ('威尼托', 'Veneto'), 'CAM': ('坎帕尼亚', 'Campania'),
 'EMR': ('艾米利亚-罗马涅', 'Emilia-Romagna'), 'PIE': ('皮埃蒙特', 'Piedmont'), 'SIC': ('西西里', 'Sicily'), 'SAR': ('撒丁岛', 'Sardinia'), 'LIG': ('利古里亚', 'Liguria'), 'PUG': ('普利亚', 'Apulia'),
 'MAD': ('马德里自治区', 'Community of Madrid'), 'CAT': ('加泰罗尼亚', 'Catalonia'), 'AND': ('安达卢西亚', 'Andalusia'), 'VAL': ('瓦伦西亚自治区', 'Valencian Community'), 'BAL': ('巴利阿里群岛', 'Balearic Islands'), 'GLC': ('加利西亚', 'Galicia'), 'PV': ('巴斯克', 'Basque Country'),
 'NHO': ('北荷兰省', 'North Holland'), 'ZHO': ('南荷兰省', 'South Holland'), 'UTR': ('乌得勒支省', 'Utrecht'),
 'BRU': ('布鲁塞尔首都大区', 'Brussels-Capital'), 'VLG': ('佛兰德', 'Flanders'),
 'ZRH': ('苏黎世州', 'Canton of Zürich'), 'GE': ('日内瓦州', 'Canton of Geneva'), 'BS': ('巴塞尔城市州', 'Basel-Stadt'), 'LU': ('卢塞恩州', 'Canton of Lucerne'), 'BRN': ('伯尔尼州', 'Canton of Bern'),
 'LIS': ('里斯本大区', 'Lisbon'), 'CRT': ('克里特', 'Crete'), 'SAE': ('南爱琴', 'South Aegean'), 'CFU': ('爱奥尼亚群岛', 'Ionian Islands'), 'MUG': ('穆拉省', 'Muğla'), 'ISR': ('伊斯特拉', 'Istria'), 'SKP': ('斯科普里', 'Skopje'), 'OHD': ('奥赫里德', 'Ohrid'), 'TBS': ('第比利斯', 'Tbilisi'), 'BUS': ('阿扎尔', 'Adjara'), 'EVN': ('埃里温', 'Yerevan'), 'KIV': ('基希讷乌', 'Chișinău'), 'VOJ': ('伏伊伏丁那', 'Vojvodina'), 'MBX': ('德拉瓦地区', 'Drava'), 'KSC': ('科希策州', 'Košice Region'), 'HNK': ('黑塞哥维那-内雷特瓦州', 'Herzegovina-Neretva'), 'BDV': ('布德瓦', 'Budva'), 'NIC': ('尼科西亚区', 'Nicosia District'), 'SJJ': ('萨拉热窝州', 'Sarajevo Canton'), 'KOT': ('科托尔', 'Kotor'), 'TIA': ('地拉那州', 'Tirana County'), 'LMS': ('利马索尔区', 'Limassol District'), 'CLJ': ('克卢日县', 'Cluj County'), 'PDV': ('普罗夫迪夫州', 'Plovdiv Province'), 'KUN': ('考纳斯县', 'Kaunas County'), 'BRA': ('布拉迪斯拉发州', 'Bratislava Region'), 'RIX': ('里加', 'Riga'), 'VNO': ('维尔纽斯县', 'Vilnius County'), 'SOF': ('索非亚市', 'Sofia City'), 'BUC': ('布加勒斯特', 'Bucharest'), 'AST': ('阿斯图里亚斯', 'Asturias'), 'NAV': ('纳瓦拉', 'Navarre'), 'NBR': ('北布拉班特省', 'North Brabant'), 'SG': ('圣加仑州', 'St. Gallen'), 'KTN': ('克恩顿州', 'Carinthia'), 'ANT': ('安塔利亚省', 'Antalya'), 'HAJ': ('豪伊杜-比豪尔州', 'Hajdú-Bihar'), 'UPP': ('乌普萨拉省', 'Uppsala County'), 'SDK': ('南丹麦大区', 'Southern Denmark'), 'NIR': ('北爱尔兰', 'Northern Ireland'), 'WLK': ('大波兰省', 'Greater Poland'), 'BRG': ('布拉加区', 'Braga'), 'TI': ('提契诺州', 'Ticino'), 'OOE': ('上奥地利州', 'Upper Austria'), 'GRO': ('格罗宁根省', 'Groningen'), 'VBR': ('弗拉芒布拉班特', 'Flemish Brabant'), 'ZAD': ('扎达尔县', 'Zadar County'), 'LMK': ('利默里克郡', 'County Limerick'), 'BRS': ('布里斯托', 'Bristol'), 'ESX': ('东萨塞克斯', 'East Sussex'), 'NYK': ('北约克郡', 'North Yorkshire'), 'TWR': ('泰恩-威尔', 'Tyne and Wear'), 'VSU': ('西南芬兰', 'Southwest Finland'), 'PIR': ('皮尔卡区', 'Pirkanmaa'), 'TAR': ('塔尔图县', 'Tartu County'), 'TAA': ('特伦蒂诺-上阿迪杰', 'Trentino-Alto Adige'), 'UMB': ('翁布里亚', 'Umbria'), 'CYL': ('卡斯蒂利亚-莱昂', 'Castile and León'), 'CLM': ('卡斯蒂利亚-拉曼恰', 'Castilla-La Mancha'), 'IZM': ('伊兹密尔省', 'İzmir'), 'LIM': ('林堡省', 'Limburg'), 'WAL': ('瓦隆', 'Wallonia'), 'JMK': ('南摩拉维亚州', 'South Moravia'), 'POM': ('波美拉尼亚省', 'Pomerania'), 'DSL': ('下西里西亚省', 'Lower Silesia'), 'CMA': ('中马其顿', 'Central Macedonia'), 'NOR': ('北部大区', 'Norte'), 'CEN': ('中部大区', 'Centro'), 'ALG': ('阿尔加维', 'Algarve'), 'PRG': ('布拉格', 'Prague'), 'BUD': ('布达佩斯', 'Budapest'), 'HOV': ('首都大区', 'Capital Region'),
 'STO': ('斯德哥尔摩省', 'Stockholm County'), 'VGO': ('西约塔兰省', 'Västra Götaland'), 'SKA': ('斯科讷省', 'Skåne'), 'MJY': ('中日德兰大区', 'Central Denmark'), 'VLD': ('韦斯特兰郡', 'Vestland'), 'ROG': ('罗加兰郡', 'Rogaland'), 'TRL': ('特伦德拉格郡', 'Trøndelag'), 'VD': ('沃州', 'Vaud'), 'OSL': ('奥斯陆', 'Oslo'), 'MAZ': ('马佐夫舍省', 'Masovia'), 'MPL': ('小波兰省', 'Lesser Poland'), 'ATT': ('阿提卡', 'Attica'),
 'ZAG': ('萨格勒布', 'City of Zagreb'), 'MLT': ('马耳他', 'Malta'), 'SPL': ('斯普利特-达尔马提亚', 'Split-Dalmatia'), 'DBK': ('杜布罗夫尼克-内雷特瓦', 'Dubrovnik-Neretva'), 'UUS': ('新地区', 'Uusimaa'), 'IST': ('伊斯坦布尔省', 'Istanbul'), 'LJU': ('中斯洛文尼亚', 'Central Slovenia'), 'HAR': ('哈尔尤县', 'Harju'), 'LUX': ('卢森堡区', 'Luxembourg'), 'REY': ('首都地区', 'Capital Region'), 'BEG': ('贝尔格莱德市', 'City of Belgrade'),
 'LDN': ('大伦敦', 'Greater London'), 'EDH': ('苏格兰', 'Scotland'), 'MAN': ('大曼彻斯特', 'Greater Manchester'), 'DUB': ('都柏林郡', 'County Dublin'), 'WMD': ('西米德兰兹', 'West Midlands'), 'MSY': ('默西赛德', 'Merseyside'), 'SOM': ('萨默塞特', 'Somerset'), 'OXF': ('牛津郡', 'Oxfordshire'), 'CAM': ('剑桥郡', 'Cambridgeshire'), 'COR': ('科克郡', 'County Cork'), 'GAL': ('戈尔韦郡', 'County Galway'),
 'WIE': ('维也纳', 'Vienna'), 'SBG': ('萨尔茨堡州', 'Salzburg'), 'TIR': ('蒂罗尔州', 'Tyrol'), 'STM': ('施蒂利亚州', 'Styria'),
})
for _c, _blk in _NEW_MORE.items():
    for _id, (_zh, _en, _lat, _lng, _r, _plz, _st, _cap, _slugs) in _blk.items():
        CENTERS[_id] = (_lat, _lng, _r); CITY_NAMES[_id] = (_zh, _en); PLZ[_id] = _plz
        STATE[_id] = _st; CAP[_id] = _cap; COUNTRY[_id] = _c
        if _slugs: MICHELIN_SLUGS[_id] = _slugs
POSTCODE_DIGITS = {'DE': 5, 'FR': 5, 'IT': 5, 'ES': 5, 'NL': 4, 'BE': 4, 'CH': 4, 'AT': 4, 'PT': 4, 'CZ': 5, 'HU': 4, 'DK': 4, 'SE': 5, 'NO': 4, 'PL': 5, 'GR': 5, 'HR': 5, 'FI': 5, 'TR': 5, 'SI': 4, 'EE': 5, 'LU': 4, 'IS': 3, 'RS': 5, 'SK': 5, 'LV': 4, 'LT': 5, 'BG': 4, 'RO': 6, 'BA': 5, 'ME': 5, 'AL': 4, 'CY': 4, 'MK': 4, 'GE': 4, 'AM': 4, 'MD': 4, 'MT': 0, 'GB': 0, 'IE': 0}
