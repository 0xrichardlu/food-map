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
