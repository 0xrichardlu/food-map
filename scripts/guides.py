# City must-eat guides -> src/data/guides.json
# D: dish library  key: (zh, en, icon, desc_zh, desc_en, keywords matched against shop name/cuisine/dishes/review topics, lowercase; output stores matching shop ids)
# G: city -> (intro_zh, intro_en, [dish keys])     run: python3 scripts/guides.py  (prints hit counts per city)
import json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))

D = {
 # ---- Germany ----
 'altbier': ('老啤酒 Altbier', 'Altbier', '🍺', '杜塞尔多夫的深色上发酵啤酒，老城酿酒屋现打。', "Düsseldorf's dark top-fermented beer, poured fresh in Altstadt brewhouses.", ['altbier', 'alt beer', '老啤酒', 'uerige', 'füchschen', 'schumacher', 'schlüssel', 'brauhaus', 'brauerei']),
 'koelsch': ('科隆啤酒 Kölsch', 'Kölsch', '🍺', '200ml 细长杯装的淡色啤酒，服务员会一直续杯。', 'Pale beer in slim 0.2 l glasses, refilled until you cover your glass.', ['kölsch', 'koelsch', '科隆啤酒', 'brauhaus', 'früh', 'gaffel', 'päffgen']),
 'sauerbraten': ('醋焖牛肉 Sauerbraten', 'Rhenish Sauerbraten', '🥩', '腌制数日后慢炖，配紫甘蓝和土豆丸子，酸甜口。', 'Marinated for days, braised and served sweet-sour with red cabbage and dumplings.', ['sauerbraten', '醋焖', '醋烤牛肉', '酸烤牛肉']),
 'reibekuchen': ('土豆煎饼 Reibekuchen', 'Potato pancakes', '🥔', '擦丝土豆煎得酥脆，配苹果泥或黑麦面包。', 'Crisp grated-potato fritters with apple sauce.', ['reibekuchen', 'kartoffelpuffer', 'potato pancake', '土豆煎饼', '土豆饼']),
 'himmel': ('天与地 Himmel un Ääd', 'Himmel un Ääd', '🍎', '土豆泥配苹果泥和煎血肠，莱茵兰家常菜。', 'Mash with apple sauce and fried black pudding — Rhineland comfort food.', ['himmel', 'blutwurst', 'black pudding', '血肠']),
 'halvehahn': ('半只鸡 Halve Hahn', 'Halve Hahn', '🧀', '名叫"半只鸡"，其实是黑麦面包夹老奶酪配芥末。', 'Not chicken at all: rye roll, aged Gouda and mustard.', ['halve hahn', 'halver hahn', '半只鸡']),
 'printen': ('亚琛姜饼 Printen', 'Aachener Printen', '🍪', '亚琛特产香料硬饼干，Nobis 和 Klein 是老店。', "Aachen's spiced hard gingerbread.", ['printen', '姜饼', 'nobis', 'lebkuchen']),
 'currywurst': ('咖喱香肠 Currywurst', 'Currywurst', '🌭', '切段香肠淋番茄咖喱酱，配薯条，鲁尔区和柏林的灵魂。', 'Sliced sausage under curry ketchup with fries — soul food of Berlin and the Ruhr.', ['currywurst', 'curry wurst', '咖喱香肠', '咖喱肠']),
 'pils': ('多特蒙德皮尔森', 'Dortmund pils', '🍺', '工业城市的金色啤酒，配一份炸肉排正好。', 'The golden lager of the coal-and-steel cities.', ['pils', 'pilsner', '皮尔森', 'brauhaus', 'brauerei', 'hövels']),
 'schnitzel': ('炸肉排 Schnitzel', 'Schnitzel', '🍖', '拍薄裹粉炸到起泡，配柠檬和土豆沙拉。', 'Pounded thin, breaded and fried until it ripples; lemon and potato salad.', ['schnitzel', '炸肉排', '炸猪排', '维也纳炸', 'escalope']),
 'doener': ('土耳其烤肉 Döner', 'Döner kebab', '🥙', '德国最受欢迎的街头快餐，面包夹烤肉配酸奶酱。', "Germany's favourite street food.", ['döner', 'doner', 'kebab', 'kebap', '土耳其烤肉', '烤肉卷']),
 'schinken': ('威斯特法伦火腿', 'Westphalian ham', '🥓', '山毛榉烟熏生火腿，配黑麦粗面包 Pumpernickel。', 'Beech-smoked ham with dark Pumpernickel bread.', ['schinken', 'westfäl', 'westphal', '火腿', 'pumpernickel']),
 'pfefferpotthast': ('胡椒炖牛肉 Pfefferpotthast', 'Pfefferpotthast', '🍲', '威斯特法伦的胡椒洋葱炖牛肉，配酸黄瓜。', 'Peppery Westphalian beef-and-onion stew.', ['potthast', '胡椒炖', 'gulasch', 'goulash', '炖牛肉']),
 'eisbein': ('咸猪肘 Eisbein', 'Eisbein', '🍖', '盐水煮猪肘配酸菜和豌豆泥，柏林老派做法。', 'Cured boiled pork knuckle with sauerkraut and pea purée.', ['eisbein', 'haxe', 'knuckle', '猪肘', '猪蹄']),
 'buletten': ('肉饼 Buletten', 'Buletten', '🍔', '柏林式煎肉饼，小酒馆下酒必备。', "Berlin's pan-fried meat patties.", ['bulette', 'frikadell', 'meatball', '肉饼', '肉丸', 'klopse', '肉丸子']),
 'berlinerweisse': ('柏林白啤 Berliner Weisse', 'Berliner Weisse', '🍹', '酸味小麦啤酒，加红色覆盆子或绿色车叶草糖浆。', 'Sour wheat beer with raspberry or woodruff syrup.', ['weisse', 'weiße', 'craft beer', '精酿', 'sour beer']),
 'vietnam_berlin': ('越南菜', 'Vietnamese', '🍜', '柏林有大批越南移民，河粉和米粉卷水准很高。', "Berlin's big Vietnamese community makes excellent pho.", ['pho', 'phở', 'bún', '河粉', '越南', 'banh mi', 'bánh mì']),
 'fischbroetchen': ('鱼面包 Fischbrötchen', 'Fischbrötchen', '🐟', '面包夹腌鲱鱼、熏三文鱼或炸鱼，港口边站着吃。', 'Bread roll with pickled herring, smoked salmon or fried fish.', ['fischbrötchen', 'fischbroetchen', 'fish sandwich', 'fish roll', '鱼面包', '鲱鱼', 'herring', 'matjes', 'bismarck']),
 'labskaus': ('水手杂烩 Labskaus', 'Labskaus', '🍳', '咸牛肉土豆甜菜泥，上面卧煎蛋配鲱鱼，水手菜。', "Sailors' mash of corned beef, potato and beetroot with a fried egg.", ['labskaus', '水手']),
 'franzbroetchen': ('肉桂卷 Franzbrötchen', 'Franzbrötchen', '🥐', '汉堡特有的压扁肉桂可颂，早上配咖啡。', "Hamburg's squashed cinnamon croissant.", ['franzbrötchen', 'franzbroetchen', '肉桂卷', 'cinnamon']),
 'krabben': ('北海褐虾', 'North Sea shrimp', '🦐', '手剥小褐虾，夹面包或配炒蛋。', 'Tiny brown shrimp, on bread or with scrambled eggs.', ['krabben', 'shrimp', 'prawn', '虾']),
 'marzipan': ('吕贝克杏仁糖', 'Lübeck marzipan', '🍬', 'Niederegger 杏仁糖和杏仁糖蛋糕是吕贝克名片。', "Niederegger marzipan is Lübeck's calling card.", ['marzipan', '杏仁糖', 'niederegger']),
 'gruenkohl': ('羽衣甘蓝炖香肠 Grünkohl', 'Grünkohl with Pinkel', '🥬', '冬天的北德菜：慢炖羽衣甘蓝配熏肠和咸肉。', 'Slow-cooked kale with smoked sausage, a northern winter classic.', ['grünkohl', 'gruenkohl', 'kale', '羽衣甘蓝', 'pinkel']),
 'kieler_sprotten': ('基尔熏鲱 Kieler Sprotten', 'Kieler Sprotten', '🐟', '整条烟熏小鲱鱼，波罗的海边的老味道。', 'Whole smoked sprats from the Baltic.', ['sprotten', 'smoked fish', '熏鱼', 'räucher', '鲱鱼', 'herring', 'fish']),
 'weisswurst': ('白香肠 Weißwurst', 'Weißwurst', '🌭', '慕尼黑早餐：白肠配甜芥末、椒盐卷和小麦啤酒，中午前吃。', 'Munich breakfast with sweet mustard, pretzel and wheat beer — before noon.', ['weißwurst', 'weisswurst', 'white sausage', '白香肠', '白肠']),
 'haxe': ('烤猪肘 Schweinshaxe', 'Roast pork knuckle', '🍖', '外皮烤到爆脆，配土豆丸子和黑啤酱。', 'Crackling-skinned knuckle with dumplings and dark-beer gravy.', ['haxe', 'knuckle', '猪肘', 'schweinebraten', 'roast pork', '烤猪']),
 'brezn': ('椒盐卷饼 Brezn', 'Pretzel', '🥨', '碱水面包外脆里软，配啤酒或黄油。', 'Lye pretzel, crisp outside and soft inside.', ['brezn', 'breze', 'brezel', 'pretzel', '椒盐卷', '碱水']),
 'obatzda': ('奶酪酱 Obatzda', 'Obatzda', '🧀', '卡门贝尔混黄油和红椒粉，啤酒花园标配。', 'Camembert-butter spread with paprika, a beer-garden staple.', ['obatzda', 'obazda', '奶酪酱']),
 'weissbier': ('小麦啤酒', 'Wheat beer', '🍺', '巴伐利亚的浑浊小麦啤，啤酒花园里一升起。', 'Cloudy Bavarian wheat beer.', ['weißbier', 'weissbier', 'weizen', 'wheat beer', '小麦啤', 'biergarten', 'brauhaus', 'bräu']),
 'rostbratwurst': ('纽伦堡小香肠', 'Nürnberger Rostbratwurst', '🌭', '手指大小的炭烤香肠，一盘 6–12 根配酸菜。', 'Finger-sized grilled sausages, 6 to 12 at a time, with sauerkraut.', ['rostbratwurst', 'bratwurst', '烤肠', '香肠', 'bratwurst']),
 'lebkuchen': ('纽伦堡姜饼 Lebkuchen', 'Lebkuchen', '🍪', '坚果蜂蜜香料软饼，圣诞市场必买。', 'Soft spiced nut gingerbread.', ['lebkuchen', '姜饼', 'printen']),
 'rauchbier': ('烟熏啤酒 Rauchbier', 'Rauchbier', '🍺', '班贝格独有的烟熏麦芽啤酒，Schlenkerla 最出名。', "Bamberg's smoked-malt beer.", ['rauchbier', 'schlenkerla', 'smoked beer', '烟熏啤', 'brauerei', 'bräu', 'brauhaus']),
 'schaeufele': ('烤猪肩 Schäufele', 'Schäufele', '🍖', '法兰肯烤猪肩带皮，配土豆丸子。', 'Franconian roast pork shoulder with crackling.', ['schäufele', 'schaeufele', '猪肩', 'pork shoulder', 'schweinebraten']),
 'frankenwein': ('法兰肯葡萄酒', 'Franconian wine', '🍷', '扁圆瓶装的西万尼白葡萄酒，维尔茨堡老酒馆里喝。', 'Silvaner in squat Bocksbeutel bottles.', ['wein', 'wine', 'silvaner', '葡萄酒', 'weinstube', 'bürgerspital', 'juliusspital']),
 'maultaschen': ('施瓦本饺子 Maultaschen', 'Maultaschen', '🥟', '大号面皮包肉和菠菜，煮汤或煎着吃。', 'Big pasta parcels of meat and spinach, in broth or pan-fried.', ['maultasche', '施瓦本饺子', '德式饺子', '大饺子']),
 'spaetzle': ('奶酪面疙瘩 Käsespätzle', 'Käsespätzle', '🧀', '手刮鸡蛋面疙瘩拌奶酪和炸洋葱，施瓦本国民菜。', 'Hand-scraped egg noodles with cheese and fried onions.', ['spätzle', 'spaetzle', 'spatzle', '面疙瘩', '奶酪面']),
 'rostbraten': ('洋葱烤牛排 Zwiebelrostbraten', 'Zwiebelrostbraten', '🥩', '牛排盖满炸洋葱配面疙瘩。', 'Steak heaped with crisp onions and spätzle.', ['rostbraten', '洋葱牛排', 'onion steak']),
 'flammkuchen': ('火焰薄饼 Flammkuchen', 'Flammkuchen', '🍕', '薄脆饼底抹酸奶油、洋葱和培根，巴登和阿尔萨斯都爱。', 'Thin crust with crème fraîche, onion and bacon.', ['flammkuchen', 'flammekueche', 'tarte flambée', 'tarte flamb', '火焰薄饼', '火焰饼', '阿尔萨斯薄饼']),
 'blackforest': ('黑森林蛋糕', 'Black Forest gâteau', '🍰', '樱桃酒、樱桃和奶油的黑森林原产地。', 'Kirsch, cherries and cream — at its source.', ['schwarzwälder', 'black forest', '黑森林', 'kirschtorte', 'torte', '蛋糕']),
 'felchen': ('博登湖白鲑 Felchen', 'Lake Constance whitefish', '🐟', '湖里现捞的白鲑，煎黄油配土豆。', 'Freshly caught whitefish fried in butter.', ['felchen', 'whitefish', '白鲑', 'fish', '鱼']),
 'grueneSosse': ('法兰克福青酱', 'Grüne Soße', '🥗', '七种香草打成的冷酱，配水煮蛋和土豆。', 'Cold sauce of seven herbs with boiled eggs and potatoes.', ['grüne soße', 'grüne sosse', 'green sauce', '青酱', '香草酱']),
 'aeppler': ('苹果酒 Ebbelwoi', 'Apfelwein', '🍏', '法兰克福人用菱纹玻璃杯喝的酸苹果酒。', "Frankfurt's tart cider, drunk from diamond-cut glasses.", ['apfelwein', 'äppel', 'ebbelwoi', 'cider', '苹果酒']),
 'handkaes': ('音乐奶酪 Handkäs', 'Handkäs mit Musik', '🧀', '酸奶酪浸洋葱醋汁，配苹果酒。', 'Sour-milk cheese marinated with onions.', ['handkäs', 'handkaes', '手工奶酪']),
 'frankfurter': ('法兰克福香肠', 'Frankfurter Würstchen', '🌭', '细长熏猪肉肠，热狗的祖宗。', 'The original slim smoked frankfurter.', ['frankfurter', 'würstchen', 'sausage', '香肠']),
 'ahlewurst': ('北黑森风干肠 Ahle Wurst', 'Ahle Wurst', '🥓', '北黑森的长期风干猪肉肠。', 'Long-aged North Hessian salami.', ['ahle wurst', 'wurst', '香肠', '风干肠']),
 'eierschecke': ('三层蛋奶蛋糕 Eierschecke', 'Eierschecke', '🍰', '萨克森特色：底层酥饼、凝乳和蛋奶霜三层。', 'Saxon three-layer cake of crust, quark and custard.', ['eierschecke', '蛋奶蛋糕', 'quark', 'kuchen', 'cake', '蛋糕']),
 'stollen': ('德累斯顿圣诞果干面包', 'Dresdner Stollen', '🍞', '满是果干和杏仁糖、撒满糖粉的圣诞面包。', 'Fruit and marzipan Christmas loaf under a snowfall of sugar.', ['stollen', '圣诞面包', '果干面包']),
 'lerche': ('莱比锡云雀饼 Leipziger Lerche', 'Leipziger Lerche', '🥧', '杏仁糖馅小酥挞，中间藏一颗樱桃。', 'Marzipan tartlet hiding a cherry.', ['lerche', '云雀']),
 'soljanka': ('酸辣汤 Soljanka', 'Soljanka', '🍲', '东德遗留的酸辣肉汤，配酸奶油和柠檬。', 'Tangy, spicy East German meat soup.', ['soljanka', 'solyanka', '酸辣汤', '罗宋汤', 'borscht']),
 'thueringer': ('图林根烤肠', 'Thüringer Rostbratwurst', '🌭', '炭烤香肠夹小面包，配芥末，爱尔福特街头随处可见。', 'Charcoal-grilled sausage in a roll with mustard.', ['thüringer', 'rostbratwurst', 'bratwurst', '烤肠', '香肠']),
 'kloesse': ('图林根土豆丸子', 'Thuringian dumplings', '🥔', '生熟土豆混合做的大丸子，配烤肉和浓汁。', 'Big potato dumplings with roast and gravy.', ['klöße', 'kloesse', 'knödel', 'dumpling', '土豆丸子', '丸子']),
 'spargel': ('白芦笋 Spargel', 'White asparagus', '🌱', '4–6 月的季节限定，配荷兰酱和火腿。', 'April–June only, with hollandaise and ham.', ['spargel', 'asparagus', '芦笋']),
 'braunkohl': ('羽衣甘蓝 Braunkohl', 'Braunkohl', '🥬', '下萨克森冬季菜，配脑肠 Bregenwurst。', 'Lower Saxony kale with Bregenwurst.', ['braunkohl', 'grünkohl', 'kale', '羽衣甘蓝', 'bregenwurst']),
 'mumme': ('不伦瑞克黑麦汁 Mumme', 'Braunschweiger Mumme', '🍯', '浓稠的麦芽汁，老字号啤酒前身，也用来做甜点。', 'Thick malt extract, an old Brunswick speciality.', ['mumme', 'malt', '麦芽', 'brauhaus', 'beer']),
 'spundekaes': ('奶油奶酪酱 Spundekäs', 'Spundekäs', '🧀', '美因茨酒馆的红椒奶酪酱，配椒盐卷。', 'Paprika cream-cheese dip from Mainz wine taverns.', ['spundekäs', 'spundekaes', '奶酪酱', 'brezel', 'pretzel']),
 'riesling': ('莱茵/摩泽尔雷司令', 'Riesling', '🍷', '莱茵河和摩泽尔河谷的白葡萄酒，酒馆按杯卖。', 'White wine from the Rhine and Moselle, by the glass.', ['riesling', 'wein', 'wine', '雷司令', '葡萄酒', 'weinstube', 'weinhaus']),
 'saumagen': ('猪肚包 Saumagen', 'Saumagen', '🥓', '普法尔茨猪肚包肉和土豆，切片煎香。', 'Palatinate stuffed pig stomach, sliced and fried.', ['saumagen', '猪肚']),
 'spreewald': ('施普雷森林酸黄瓜', 'Spreewald gherkins', '🥒', '勃兰登堡的腌黄瓜，配土豆和亚麻籽油凝乳。', "Brandenburg's famous pickles.", ['gurke', 'gherkin', 'pickle', '酸黄瓜', '黄瓜']),
 'kuchen': ('下午茶蛋糕 Kaffee und Kuchen', 'Kaffee und Kuchen', '☕', '德国人的下午三点：一杯咖啡一块蛋糕。', 'The German 3 pm coffee-and-cake ritual.', ['kuchen', 'torte', 'cake', '蛋糕', 'konditorei', 'café', 'cafe']),
 'senf': ('杜塞尔多夫芥末', 'Düsseldorf mustard', '🟤', 'ABB 和 Löwensenf 浓芥末，配烤肠和炖牛肉。', 'Sharp brown mustard, served with almost everything.', ['senf', 'mustard', '芥末']),
 'ramen_dus': ('日本街拉面', 'Little Tokyo ramen', '🍜', '杜塞尔多夫有欧洲最大的日本社区，Immermannstraße 一带拉面排长队。', "Europe's largest Japanese community lines up for ramen on Immermannstraße.", ['ramen', '拉面', 'udon', '乌冬', 'naniwa', 'takumi']),
 # ---- France ----
 'croissant': ('可颂', 'Croissant', '🥐', '黄油层层起酥，好面包店早上现烤。', 'Buttery, flaky and best fresh from a good boulangerie.', ['croissant', '可颂', 'boulangerie', '面包', 'viennoiserie']),
 'baguette': ('法棍', 'Baguette', '🥖', '外壳脆裂、里面有大气孔，最好吃刚出炉的。', 'Crackling crust and open crumb, warm from the oven.', ['baguette', '法棍', 'boulangerie', 'bread', '面包']),
 'steakfrites': ('牛排薯条', 'Steak frites', '🥩', '小酒馆经典：煎牛排配手切薯条。', 'The bistro classic: seared steak and hand-cut fries.', ['steak frites', 'steak-frites', 'entrecôte', 'entrecote', '牛排', 'bavette', 'onglet']),
 'escargot': ('焗蜗牛', 'Escargots', '🐌', '大蒜香草黄油焗蜗牛，面包蘸黄油。', 'Snails baked in garlic-parsley butter.', ['escargot', 'snail', '蜗牛']),
 'onionsoup': ('洋葱汤', 'French onion soup', '🧅', '焦糖洋葱汤盖面包和融化奶酪。', 'Caramelised onion soup under a lid of melted cheese.', ['onion soup', 'soupe à l', "soupe a l'oignon", '洋葱汤', 'gratinée']),
 'macaron': ('马卡龙与法式甜点', 'Macarons & pâtisserie', '🧁', '巴黎甜品店的马卡龙、闪电泡芙和千层酥。', 'Macarons, éclairs and mille-feuilles from Paris pâtissiers.', ['macaron', '马卡龙', 'éclair', 'eclair', '闪电泡芙', 'pâtisserie', 'patisserie', 'mille-feuille', '千层']),
 'bouillon': ('平价老餐馆 Bouillon', 'Bouillon', '🍲', '19 世纪的工人食堂，现在排队吃十几欧的法国家常菜。', '19th-century canteens serving cheap French classics.', ['bouillon']),
 'falafel_paris': ('玛黑区炸鹰嘴豆饼', 'Marais falafel', '🧆', '蔷薇街一带的口袋饼，巴黎人的平价午餐。', 'Pita from Rue des Rosiers, a Paris lunch staple.', ['falafel', '鹰嘴豆', 'pita']),
 'crepe': ('可丽饼与荞麦饼', 'Crêpes & galettes', '🥞', '咸的荞麦饼 galette 配鸡蛋火腿，甜的可丽饼配黄油糖。', 'Savoury buckwheat galettes and sweet crêpes.', ['crêpe', 'crepe', 'galette', '可丽饼', '荞麦饼', 'crêperie', 'creperie']),
 'cider': ('布列塔尼苹果酒', 'Breton cider', '🍏', '配荞麦饼的标准饮料，用陶碗喝。', 'Drunk from ceramic bowls with your galette.', ['cidre', 'cider', '苹果酒']),
 'oysters': ('生蚝与海鲜盘', 'Oysters & seafood platter', '🦪', '海边现开生蚝配柠檬和黑麦面包。', 'Freshly shucked oysters with lemon and rye.', ['huître', 'huitre', 'oyster', '生蚝', 'fruits de mer', 'seafood', '海鲜', 'plateau']),
 'kouignamann': ('黄油焦糖酥 Kouign-amann', 'Kouign-amann', '🧈', '布列塔尼的黄油糖层酥，外层焦糖化。', 'Breton butter-sugar pastry, caramelised outside.', ['kouign', '黄油酥', 'caramel beurre salé', '咸黄油焦糖']),
 'galettesaucisse': ('香肠荞麦卷', 'Galette-saucisse', '🌭', '雷恩人的街头美食：荞麦饼裹烤香肠。', "Rennes' street food: grilled sausage wrapped in a galette.", ['galette saucisse', 'galette-saucisse', 'saucisse', '香肠']),
 'bouillabaisse': ('马赛鱼汤', 'Bouillabaisse', '🐟', '岩鱼熬汤配大蒜蛋黄酱面包，真正的要提前预订。', 'Rockfish stew with rouille-topped croutons.', ['bouillabaisse', '马赛鱼汤', '鱼汤', 'soupe de poisson', 'fish soup']),
 'panisse': ('鹰嘴豆炸条 Panisse', 'Panisse', '🍟', '鹰嘴豆粉炸条，马赛街头小吃。', 'Chickpea-flour fries from Marseille.', ['panisse', '鹰嘴豆']),
 'navettes': ('马赛船形饼干 Navette', 'Navettes', '🍪', '橙花水香味的船形硬饼干。', 'Boat-shaped orange-blossom biscuits.', ['navette', '橙花', 'biscuit']),
 'pastis': ('茴香酒 Pastis', 'Pastis', '🥃', '加水变白的茴香酒，南法人的开胃酒。', 'Anise aperitif that clouds with water.', ['pastis', '茴香酒', 'anis']),
 'socca': ('鹰嘴豆薄饼 Socca', 'Socca', '🫓', '尼斯老城的鹰嘴豆饼，撒黑胡椒趁热吃。', "Nice's peppery chickpea pancake, eaten hot.", ['socca', '鹰嘴豆饼', '鹰嘴豆薄饼']),
 'salade_nicoise': ('尼斯沙拉', 'Salade niçoise', '🥗', '金枪鱼、橄榄、鸡蛋和生蔬菜的地中海沙拉。', 'Tuna, olives, egg and raw vegetables.', ['niçoise', 'nicoise', '尼斯沙拉', '尼斯']),
 'pissaladiere': ('洋葱挞 Pissaladière', 'Pissaladière', '🧅', '焦糖洋葱、凤尾鱼和黑橄榄的薄饼。', 'Caramelised onion, anchovy and olive flatbread.', ['pissaladière', 'pissaladiere', '洋葱挞']),
 'ratatouille': ('普罗旺斯炖菜', 'Ratatouille', '🍆', '茄子、西葫芦、番茄、彩椒慢炖。', 'Slow-cooked aubergine, courgette, tomato and pepper.', ['ratatouille', '普罗旺斯炖菜', 'provençal', 'provencal', '普罗旺斯']),
 'calisson': ('艾克斯杏仁糖 Calisson', 'Calisson', '🍬', '艾克斯特产：杏仁蜜瓜糖覆糖霜。', "Aix's almond-and-melon sweet under royal icing.", ['calisson', '杏仁糖']),
 'rose': ('普罗旺斯桃红酒', 'Provence rosé', '🍷', '夏天露台上冰着喝的淡粉色葡萄酒。', 'Pale pink and served ice-cold on terraces.', ['rosé', 'rose wine', '桃红', 'wine', '葡萄酒']),
 'truffle': ('黑松露', 'Black truffle', '🍄', '普罗旺斯冬季黑松露，配炒蛋和意面。', 'Winter black truffle from Provence.', ['truffe', 'truffle', '松露']),
 'bouchon': ('里昂小馆 Bouchon', 'Lyon bouchon', '🍷', '红格子桌布的里昂家常馆子，猪肉制品和博若莱酒。', 'Checked-tablecloth taverns serving Lyon charcuterie and Beaujolais.', ['bouchon', 'lyonnais', '里昂']),
 'quenelle': ('梭鱼丸 Quenelle', 'Quenelle', '🐟', '梭鱼肉做的蓬松鱼糕，浇南蒂阿虾酱焗烤。', 'Pike dumpling baked in Nantua crayfish sauce.', ['quenelle', '梭鱼', '鱼丸', '鱼糕']),
 'andouillette': ('内脏肠 Andouillette', 'Andouillette', '🌭', '猪肠做的肠，味道浓烈，配芥末酱。', 'Pungent tripe sausage with mustard sauce.', ['andouillette', '内脏肠', 'tablier', 'sabodet']),
 'praline': ('粉红果仁糖挞', 'Tarte aux pralines', '🍰', '里昂特色玫红色糖衣杏仁挞和果仁糖布里欧修。', "Lyon's bright pink praline tart and brioche.", ['praline', 'pralinée', 'praluline', '果仁糖', '果仁']),
 'fondue': ('奶酪火锅 Fondue', 'Cheese fondue', '🫕', '萨瓦奶酪加白葡萄酒融化，面包蘸着吃。', 'Savoyard cheeses melted with white wine.', ['fondue', '奶酪火锅', 'savoyard', '萨瓦']),
 'raclette': ('烤奶酪 Raclette', 'Raclette', '🧀', '半轮奶酪烤化刮到土豆和腌肉上。', 'Melted cheese scraped over potatoes and cured meats.', ['raclette', '拉克莱特', '烤奶酪']),
 'tartiflette': ('焗土豆奶酪 Tartiflette', 'Tartiflette', '🥔', '瑞布罗申奶酪、土豆、培根和洋葱焗烤。', 'Reblochon, potato, bacon and onion bake.', ['tartiflette', 'reblochon', '瑞布罗申', '焗土豆']),
 'fishlake': ('湖鱼', 'Lake fish', '🐟', '安纳西湖的鲈鱼和白鲑，黄油煎。', 'Perch and féra from the lake, pan-fried in butter.', ['perche', 'féra', 'fera', 'perch', '鲈鱼', 'lake', '湖', 'omble']),
 'canele': ('可露丽 Canelé', 'Canelé', '🧁', '外壳焦脆、里面朗姆香草软心的波尔多小蛋糕。', 'Caramel-crusted rum-vanilla cake from Bordeaux.', ['canelé', 'canele', 'cannelé', '可露丽']),
 'bordeauxwine': ('波尔多红酒', 'Bordeaux wine', '🍷', '酒吧按杯尝不同产区，配奶酪和熟食。', 'Taste the appellations by the glass.', ['bordeaux', 'bar à vin', 'wine bar', 'wine', '葡萄酒', 'cave à vin']),
 'entrecote_bordelaise': ('波尔多式牛排', 'Entrecôte bordelaise', '🥩', '红葱红酒酱的肋眼牛排，常用葡萄藤炭烤。', 'Rib-eye with shallot-red-wine sauce.', ['bordelaise', 'entrecôte', 'entrecote', '牛排']),
 'oysters_arcachon': ('阿卡雄生蚝', 'Arcachon oysters', '🦪', '附近阿卡雄湾的生蚝配小香肠，波尔多吃法。', 'Arcachon Bay oysters with little sausages.', ['huître', 'huitre', 'oyster', '生蚝', 'arcachon']),
 'cassoulet': ('卡酥来砂锅 Cassoulet', 'Cassoulet', '🫘', '白豆、油封鸭、图卢兹香肠在陶锅里慢炖。', 'White beans, duck confit and Toulouse sausage, slow-baked.', ['cassoulet', '卡酥来', '砂锅']),
 'saucisse_toulouse': ('图卢兹香肠', 'Toulouse sausage', '🌭', '粗绞猪肉肠，烤或放进砂锅。', 'Coarse pork sausage, grilled or in cassoulet.', ['saucisse de toulouse', 'toulouse sausage', 'saucisse', '香肠']),
 'confit': ('油封鸭', 'Duck confit', '🦆', '西南法鸭腿油封后煎脆皮，配大蒜土豆。', 'Southwest duck leg, confit and crisped, with garlic potatoes.', ['confit', '油封鸭', 'magret', '鸭胸', 'canard', 'duck', '鸭']),
 'foiegras': ('鹅肝', 'Foie gras', '🦆', '西南法传统，冷的肝酱或煎鹅肝。', 'Southwest tradition, as terrine or seared.', ['foie gras', '鹅肝', '鸭肝']),
 'violette': ('紫罗兰糖', 'Violet sweets', '💜', '图卢兹的紫罗兰糖果和紫罗兰甜点。', "Toulouse's candied violets.", ['violette', 'violet', '紫罗兰']),
 'choucroute': ('阿尔萨斯酸菜拼盘', 'Choucroute garnie', '🥬', '酸菜配各种香肠、咸肉和猪肘，配雷司令。', 'Sauerkraut piled with sausages and pork.', ['choucroute', 'sauerkraut', '酸菜']),
 'baeckeoffe': ('三肉焖锅 Baeckeoffe', 'Baeckeoffe', '🍲', '牛羊猪肉和土豆用白葡萄酒在陶锅里焖。', 'Three meats and potatoes baked in white wine.', ['baeckeoffe', 'bäckeoffe', '焖锅']),
 'kougelhopf': ('咕咕霍夫 Kougelhopf', 'Kougelhopf', '🍰', '葡萄干杏仁的环形发酵蛋糕。', 'Ring-shaped raisin-almond yeast cake.', ['kougelhopf', 'kouglof', 'gugelhupf', '咕咕霍夫']),
 'winstub': ('阿尔萨斯酒馆 Winstub', 'Winstub', '🍷', '木头装潢的阿尔萨斯小酒馆，配当地白葡萄酒。', 'Wood-panelled Alsatian wine taverns.', ['winstub', 'alsac', '阿尔萨斯']),
 'champagne': ('香槟', 'Champagne', '🥂', '在香槟首府按杯尝小酒农的香槟。', 'Taste grower champagnes by the glass.', ['champagne', '香槟']),
 'biscuitrose': ('兰斯粉红饼干', 'Biscuit rose de Reims', '🍪', '粉红色的手指饼干，蘸香槟吃。', 'Pink finger biscuit dipped in champagne.', ['biscuit rose', 'rose de reims', '粉红饼干', 'fossier']),
 'welsh': ('威尔士焗奶酪 Welsh', 'Welsh', '🧀', '面包浸啤酒加切达奶酪焗，配薯条，里尔酒馆名菜。', 'Cheddar and beer baked over bread, with fries.', ['welsh', '威尔士', 'cheddar']),
 'carbonnade': ('啤酒炖牛肉 Carbonnade', 'Carbonnade flamande', '🍲', '佛兰德啤酒和香料面包炖牛肉。', 'Beef stewed in Flemish beer with gingerbread.', ['carbonnade', 'carbonade', '啤酒炖牛肉', 'flamande', '佛兰德']),
 'potjevleesch': ('冷肉冻 Potjevleesch', "Potjevleesch", '🥘', '三种白肉做的冷肉冻，配薯条。', 'Cold terrine of white meats, with fries.', ['potjevleesch', '肉冻']),
 'gaufre_lille': ('里尔夹心华夫 Gaufre Méert', 'Méert waffle', '🧇', '薄华夫夹马达加斯加香草奶油，Méert 老店出名。', 'Thin waffle filled with vanilla cream.', ['gaufre', 'waffle', '华夫', 'méert', 'meert']),
 'moulesfrites': ('青口薯条', 'Moules-frites', '🦪', '一锅白酒青口配薯条。', 'A pot of mussels with fries.', ['moules', 'mussel', '青口', '贻贝']),
 'boeufbourguignon': ('红酒炖牛肉', 'Bœuf bourguignon', '🍷', '勃艮第红酒慢炖牛肉，配蘑菇和小洋葱。', 'Beef braised in Burgundy red with mushrooms and pearl onions.', ['bourguignon', '红酒炖牛肉', '勃艮第']),
 'escargot_bourgogne': ('勃艮第蜗牛', 'Burgundy snails', '🐌', '勃艮第是蜗牛菜的故乡，一打蒜香黄油焗蜗牛。', 'A dozen snails in garlic butter, Burgundy-style.', ['escargot', 'snail', '蜗牛']),
 'oeufmeurette': ('红酒酱水波蛋', 'Œufs en meurette', '🍳', '红酒酱汁里煮荷包蛋，配培根和面包丁。', 'Eggs poached in red-wine sauce.', ['meurette', '红酒酱', '水波蛋']),
 'moutarde': ('第戎芥末', 'Dijon mustard', '🟡', '第戎芥末和芥末酱汁菜。', 'Dijon mustard and mustard-sauce dishes.', ['moutarde', 'mustard', '芥末', 'dijon']),
 'jambonpersille': ('欧芹火腿冻', 'Jambon persillé', '🥓', '火腿和欧芹做的冷肉冻，勃艮第复活节菜。', 'Ham-and-parsley terrine from Burgundy.', ['persillé', 'persille', '火腿冻']),
 'pintxos': ('巴斯克小吃 Pintxos', 'Pintxos', '🍢', '面包片上的巴斯克小吃，一口一个配本地酒。', 'Basque bites on bread, one or two at a time.', ['pintxo', 'pinxto', 'tapas', '小吃', 'basque', '巴斯克']),
 'jambonbayonne': ('巴约讷火腿', 'Bayonne ham', '🥓', '风干生火腿，切薄片配面包。', 'Air-dried ham, thinly sliced.', ['bayonne', 'jambon', 'serrano', '火腿']),
 'gateaubasque': ('巴斯克蛋糕', 'Gâteau basque', '🍰', '杏仁酥皮包奶油或黑樱桃酱。', 'Almond pastry filled with custard or black cherry.', ['gâteau basque', 'gateau basque', '巴斯克蛋糕']),
 'chocolat_bayonne': ('热巧克力', 'Hot chocolate', '☕', '巴约讷是法国巧克力之都，浓稠热巧克力配吉事果。', 'Thick hot chocolate from France\'s chocolate capital.', ['chocolat', 'chocolate', '巧克力', 'churro', '吉事果']),
 'tielle': ('塞特章鱼派 Tielle', 'Tielle sétoise', '🐙', '番茄章鱼馅小派，来自蒙彼利埃旁的塞特港。', 'Spicy octopus pie from nearby Sète.', ['tielle', '章鱼', 'octopus', 'poulpe']),
 'brandade': ('鳕鱼泥 Brandade', 'Brandade', '🐟', '咸鳕鱼、橄榄油和土豆打成泥，尼姆和蒙彼利埃特色。', 'Salt cod whipped with olive oil and potato.', ['brandade', '鳕鱼泥', 'morue', 'cod', '鳕鱼']),
 'rillettes': ('图尔熟肉酱 Rillettes', 'Rillettes de Tours', '🥓', '慢煮猪肉撕成肉酱，抹面包。', 'Slow-cooked shredded pork spread.', ['rillette', 'rillon', '肉酱', 'charcuterie', '冷肉']),
 'loirewine': ('卢瓦尔河谷葡萄酒', 'Loire wine', '🍷', '武弗雷白、希农红，图尔周边的城堡酒区。', 'Vouvray whites and Chinon reds.', ['vouvray', 'chinon', 'loire', 'wine', '葡萄酒', 'cave à vin']),
 'tartetatin': ('翻转苹果挞 Tarte Tatin', 'Tarte Tatin', '🍎', '诞生于卢瓦尔河谷的焦糖翻转苹果挞。', 'Caramelised upside-down apple tart, born in the Loire.', ['tatin', '苹果挞', 'apple tart']),
 'beurreblanc': ('白黄油酱鱼', 'Beurre blanc fish', '🐟', '南特发明的白黄油酱，配卢瓦尔河鱼。', 'Nantes-born butter sauce over river fish.', ['beurre blanc', '白黄油', 'sandre', 'pike', '鱼']),
 'muscadet': ('密斯卡岱白葡萄酒', 'Muscadet', '🍷', '南特周边的清爽白葡萄酒，配生蚝。', 'Crisp local white, perfect with oysters.', ['muscadet', 'wine', '葡萄酒']),
 'lu': ('LU 黄油饼干', 'Petit-Beurre', '🍪', '南特的 LU 饼干厂诞生了法国国民黄油饼干。', "Nantes' LU factory gave France the Petit-Beurre.", ['petit beurre', 'biscuit', '饼干', 'gâteau nantais', 'gateau nantais', '南特蛋糕']),
 'barbajuan': ('摩纳哥炸饺 Barbajuan', 'Barbajuan', '🥟', '摩纳哥国菜：瑞士甜菜和乳清奶酪炸饺子。', "Monaco's fried chard-and-ricotta pastries.", ['barbajuan', '炸饺']),
 'riviera_fish': ('地中海鲜鱼', 'Mediterranean fish', '🐟', '当天捕的鲈鱼、鲷鱼炭烤，淋橄榄油。', 'Catch of the day, grilled with olive oil.', ['loup', 'daurade', 'sea bass', 'bream', 'poisson', 'fish', '鱼', 'seafood', '海鲜']),
 'mountain_charcut': ('山区腌肉与奶酪', 'Alpine charcuterie & cheese', '🧀', '博福尔奶酪、萨瓦风干肠和山区火腿拼盘。', 'Beaufort cheese, Savoy sausages and mountain ham.', ['beaufort', 'tomme', 'diot', 'charcuterie', '奶酪', 'cheese', 'fromage']),
}
G = {}

def city(ids, intro_zh, intro_en, keys):
    for i in ids.split(): G[i] = (intro_zh, intro_en, keys)

city('duesseldorf', '莱茵河畔的老啤酒之都，还有欧洲最大的日本街。', 'Altbier capital on the Rhine, with Europe\'s biggest Little Tokyo.', ['altbier', 'ramen_dus', 'sauerbraten', 'halvehahn', 'senf', 'reibekuchen'])
city('koeln', '大教堂脚下喝科隆啤酒、吃莱茵兰家常菜。', 'Kölsch and Rhineland comfort food in the shadow of the cathedral.', ['koelsch', 'halvehahn', 'himmel', 'sauerbraten', 'reibekuchen', 'schnitzel'])
city('bonn', '莱茵兰的老首都，啤酒屋里吃醋焖牛肉和土豆煎饼。', 'The old capital: Rhineland brewhouse food.', ['koelsch', 'sauerbraten', 'reibekuchen', 'himmel', 'schnitzel'])
city('aachen', '查理曼的城市，姜饼和莱茵兰菜。', "Charlemagne's city of Printen and Rhineland cooking.", ['printen', 'sauerbraten', 'reibekuchen', 'himmel', 'schnitzel'])
city('moenchengladbach krefeld', '下莱茵地区，吃莱茵兰家常菜配老啤酒。', 'Lower Rhine home cooking with Altbier.', ['altbier', 'sauerbraten', 'reibekuchen', 'schnitzel', 'doener'])
city('essen dortmund duisburg bochum gelsenkirchen oberhausen wuppertal', '煤矿钢铁之乡，咖喱香肠、炸肉排和多元移民美食。', 'Coal-and-steel country: currywurst, schnitzel and immigrant kitchens.', ['currywurst', 'pils', 'schnitzel', 'doener', 'reibekuchen'])
city('muenster bielefeld', '威斯特法伦：火腿、粗面包和胡椒炖牛肉。', 'Westphalia: ham, pumpernickel and peppery stews.', ['schinken', 'pfefferpotthast', 'schnitzel', 'altbier', 'kuchen'])
city('berlin', '首都的平民美食：咖喱香肠、土耳其烤肉和越南河粉。', 'Currywurst, döner and pho — Berlin eats cheap and global.', ['currywurst', 'doener', 'vietnam_berlin', 'eisbein', 'buletten', 'berlinerweisse'])
city('potsdam', '勃兰登堡的宫殿城市，吃柏林风味和施普雷森林特产。', 'Palace city with Brandenburg flavours.', ['spreewald', 'currywurst', 'eisbein', 'buletten', 'kuchen'])
city('hamburg', '港口城市：鱼面包、水手杂烩和肉桂卷。', 'Port city of fish rolls, Labskaus and Franzbrötchen.', ['fischbroetchen', 'labskaus', 'franzbroetchen', 'krabben', 'currywurst'])
city('bremen', '汉萨老城：羽衣甘蓝炖香肠和北海鱼。', 'Hanseatic town of kale stews and North Sea fish.', ['gruenkohl', 'fischbroetchen', 'labskaus', 'krabben', 'kuchen'])
city('kiel rostock', '波罗的海港口：熏鱼、鱼面包和北德家常菜。', 'Baltic port: smoked fish and northern home cooking.', ['kieler_sprotten', 'fischbroetchen', 'labskaus', 'gruenkohl', 'krabben'])
city('luebeck', '杏仁糖之城，也是吃北德鱼和水手菜的好地方。', 'Marzipan town with great northern fish.', ['marzipan', 'fischbroetchen', 'labskaus', 'krabben', 'kuchen'])
city('muenchen', '啤酒花园和巴伐利亚早餐：白香肠、椒盐卷、小麦啤。', 'Beer gardens and the Bavarian breakfast.', ['weisswurst', 'haxe', 'brezn', 'obatzda', 'weissbier', 'schnitzel'])
city('augsburg regensburg', '巴伐利亚老城：烤猪肘、香肠和啤酒屋。', 'Old Bavarian towns of roast pork and sausages.', ['haxe', 'rostbratwurst', 'weissbier', 'brezn', 'obatzda'])
city('nuernberg', '纽伦堡小香肠和姜饼的故乡。', 'Home of the little Rostbratwurst and Lebkuchen.', ['rostbratwurst', 'lebkuchen', 'schaeufele', 'haxe', 'weissbier'])
city('bamberg', '啤酒之城：烟熏啤酒和法兰肯烤猪肩。', 'Beer town: smoked Rauchbier and roast Schäufele.', ['rauchbier', 'schaeufele', 'rostbratwurst', 'haxe', 'kuchen'])
city('wuerzburg', '法兰肯葡萄酒之都，扁瓶西万尼配烤肉。', 'Franconian wine capital.', ['frankenwein', 'schaeufele', 'rostbratwurst', 'haxe', 'kuchen'])
city('stuttgart ulm', '施瓦本：大饺子、奶酪面疙瘩和洋葱牛排。', 'Swabia: Maultaschen, Käsespätzle and onion steak.', ['maultaschen', 'spaetzle', 'rostbraten', 'schnitzel', 'kuchen'])
city('freiburg', '黑森林门户：黑森林蛋糕、火焰薄饼和巴登葡萄酒。', 'Gateway to the Black Forest.', ['blackforest', 'flammkuchen', 'spaetzle', 'schnitzel', 'riesling'])
city('karlsruhe mannheim heidelberg', '巴登地区：火焰薄饼、面疙瘩和葡萄酒。', 'Baden: Flammkuchen, Spätzle and wine.', ['flammkuchen', 'spaetzle', 'maultaschen', 'schnitzel', 'saumagen', 'kuchen'])
city('konstanz', '博登湖边：湖鱼、火焰薄饼和施瓦本菜。', 'Lake Constance fish and Swabian classics.', ['felchen', 'flammkuchen', 'spaetzle', 'maultaschen', 'kuchen'])
city('frankfurt', '苹果酒酒馆里吃青酱、音乐奶酪和法兰克福香肠。', 'Cider taverns, green sauce and the original frankfurter.', ['grueneSosse', 'aeppler', 'handkaes', 'frankfurter', 'schnitzel'])
city('wiesbaden', '温泉城，莱茵高雷司令配黑森菜。', 'Spa town with Rheingau Riesling and Hessian dishes.', ['riesling', 'grueneSosse', 'aeppler', 'schnitzel', 'kuchen'])
city('kassel', '北黑森：风干肠、青酱和苹果酒。', 'North Hesse: Ahle Wurst and green sauce.', ['ahlewurst', 'grueneSosse', 'aeppler', 'schnitzel', 'kuchen'])
city('dresden', '易北河上的巴洛克城，圣诞果干面包和三层蛋糕。', 'Baroque Dresden of Stollen and Eierschecke.', ['stollen', 'eierschecke', 'soljanka', 'schnitzel', 'kuchen'])
city('leipzig', '巴赫和咖啡馆之城：云雀饼、蔬菜杂烩和老咖啡馆。', 'Bach and coffee houses; Lerche pastries.', ['lerche', 'eierschecke', 'soljanka', 'schnitzel', 'kuchen'])
city('chemnitz halle magdeburg', '东德城市：酸辣汤、炸肉排和蛋糕。', 'East German cities: soljanka, schnitzel and cake.', ['soljanka', 'schnitzel', 'eierschecke', 'thueringer', 'kuchen'])
city('erfurt', '图林根首府：炭烤香肠和土豆丸子。', 'Thuringian sausages and dumplings.', ['thueringer', 'kloesse', 'soljanka', 'schnitzel', 'kuchen'])
city('hannover', '下萨克森首府：羽衣甘蓝、白芦笋和炸肉排。', 'Lower Saxony: kale, asparagus and schnitzel.', ['braunkohl', 'spargel', 'schnitzel', 'currywurst', 'kuchen'])
city('braunschweig', '狮子城：黑麦汁、白芦笋和羽衣甘蓝。', 'Lion city of Mumme, asparagus and kale.', ['mumme', 'spargel', 'braunkohl', 'schnitzel', 'kuchen'])
city('goettingen', '大学城：学生小馆、白芦笋和蛋糕。', 'University town of student pubs and cake.', ['spargel', 'braunkohl', 'schnitzel', 'doener', 'kuchen'])
city('mainz', '莱茵黑森葡萄酒城：雷司令、奶酪酱和香肠。', 'Wine town of Riesling and Spundekäs.', ['riesling', 'spundekaes', 'saumagen', 'schnitzel', 'flammkuchen'])
city('koblenz', '莱茵与摩泽尔交汇处：雷司令和葡萄酒馆。', 'Where Rhine meets Moselle: Riesling taverns.', ['riesling', 'sauerbraten', 'reibekuchen', 'schnitzel', 'flammkuchen'])
# France
city('paris', '从街角面包店到米其林三星，巴黎什么都有。', 'From corner boulangeries to three stars.', ['croissant', 'baguette', 'steakfrites', 'onionsoup', 'escargot', 'macaron', 'bouillon', 'falafel_paris'])
city('marseille', '地中海港口：马赛鱼汤、鹰嘴豆炸条和茴香酒。', 'Mediterranean port of bouillabaisse and pastis.', ['bouillabaisse', 'panisse', 'navettes', 'pastis', 'riviera_fish'])
city('nice', '尼斯老城的街头小吃：鹰嘴豆饼、洋葱挞和尼斯沙拉。', 'Old Nice street food.', ['socca', 'salade_nicoise', 'pissaladiere', 'ratatouille', 'riviera_fish'])
city('antibes cannes', '蓝色海岸：地中海鲜鱼、尼斯风味和桃红酒。', 'Riviera fish, Niçoise flavours and rosé.', ['riviera_fish', 'socca', 'salade_nicoise', 'ratatouille', 'rose'])
city('monaco', '摩纳哥：炸饺、地中海海鲜和顶级餐厅。', 'Barbajuans, seafood and grand dining rooms.', ['barbajuan', 'riviera_fish', 'socca', 'truffle'])
city('aix avignon', '普罗旺斯：炖菜、松露、杏仁糖和桃红酒。', 'Provence: ratatouille, truffles, calissons and rosé.', ['ratatouille', 'truffle', 'calisson', 'rose', 'pastis'])
city('lyon', '法国美食之都：里昂小馆、梭鱼丸和粉红果仁糖挞。', "France's food capital: bouchons, quenelles and pink praline tart.", ['bouchon', 'quenelle', 'andouillette', 'praline', 'steakfrites'])
city('annecy chamonix', '阿尔卑斯山：奶酪火锅、烤奶酪、焗土豆奶酪和湖鱼。', 'Alpine fondue, raclette, tartiflette and lake fish.', ['fondue', 'raclette', 'tartiflette', 'fishlake', 'mountain_charcut'])
city('bordeaux', '葡萄酒之都：红酒、可露丽和阿卡雄生蚝。', 'Wine capital of canelés and Arcachon oysters.', ['bordeauxwine', 'canele', 'entrecote_bordelaise', 'oysters_arcachon', 'confit'])
city('biarritz', '巴斯克海岸：小吃、火腿、巴斯克蛋糕和热巧克力。', 'Basque coast pintxos, ham and gâteau basque.', ['pintxos', 'jambonbayonne', 'gateaubasque', 'chocolat_bayonne', 'riviera_fish'])
city('toulouse', '粉红之城：卡酥来砂锅、图卢兹香肠和紫罗兰糖。', 'The pink city of cassoulet and violets.', ['cassoulet', 'saucisse_toulouse', 'confit', 'foiegras', 'violette'])
city('carcassonne', '中世纪城堡里吃卡酥来砂锅和油封鸭。', 'Cassoulet inside the medieval walls.', ['cassoulet', 'confit', 'foiegras', 'saucisse_toulouse'])
city('montpellier', '朗格多克：章鱼派、鳕鱼泥、生蚝和地中海海鲜。', 'Languedoc: tielle, brandade and Mediterranean seafood.', ['tielle', 'brandade', 'oysters', 'riviera_fish', 'rose'])
city('strasbourg colmar', '阿尔萨斯：酸菜拼盘、火焰薄饼、焖锅和咕咕霍夫。', 'Alsace: choucroute, tarte flambée and kougelhopf.', ['choucroute', 'flammkuchen', 'baeckeoffe', 'kougelhopf', 'winstub'])
city('reims', '香槟首府：香槟、粉红饼干和法式小酒馆。', 'Champagne capital.', ['champagne', 'biscuitrose', 'steakfrites', 'foiegras'])
city('lille', '佛兰德风情：威尔士焗奶酪、啤酒炖牛肉和夹心华夫。', 'Flemish flavours: Welsh, carbonnade and Méert waffles.', ['welsh', 'carbonnade', 'potjevleesch', 'gaufre_lille', 'moulesfrites'])
city('dijon', '勃艮第：红酒炖牛肉、蜗牛、红酒酱蛋和芥末。', 'Burgundy: bœuf bourguignon, snails and mustard.', ['boeufbourguignon', 'escargot_bourgogne', 'oeufmeurette', 'moutarde', 'jambonpersille'])
city('nantes', '卢瓦尔河口：荞麦饼、白黄油酱鱼、密斯卡岱和黄油饼干。', 'Loire estuary: galettes, beurre blanc and Muscadet.', ['crepe', 'beurreblanc', 'muscadet', 'lu', 'oysters'])
city('rennes', '布列塔尼首府：荞麦饼、苹果酒和香肠荞麦卷。', 'Brittany: galettes, cider and galette-saucisse.', ['crepe', 'galettesaucisse', 'cider', 'kouignamann', 'oysters'])
city('saintmalo', '海盗城：生蚝海鲜、荞麦饼和黄油焦糖酥。', 'Corsair city of oysters, galettes and kouign-amann.', ['oysters', 'crepe', 'cider', 'kouignamann', 'moulesfrites'])
city('tours', '卢瓦尔河谷城堡区：熟肉酱、葡萄酒和翻转苹果挞。', 'Château country: rillettes, Loire wine and tarte Tatin.', ['rillettes', 'loirewine', 'tartetatin', 'crepe', 'steakfrites'])


def hay(s):
    g = s.get('google') or {}
    return ' '.join(str(x or '') for x in [s.get('name'), s.get('nameZh'), s.get('cuisine'), (s.get('en') or {}).get('cuisine'), s.get('note'), (s.get('en') or {}).get('note'), (s.get('xhs') or {}).get('summary')]
                    + [v for d in s.get('dishes', []) + s.get('dishesTopic', []) for v in (d.get('name'), d.get('nameEn'), d.get('orig'))]
                    + [re.sub(r'\s*\(\d+\)$', '', t) for t in g.get('topics', [])]).lower()

if __name__ == '__main__':
    root = os.path.join(HERE, '..', 'src', 'data')
    out, zero = {}, []
    for cid in [c['id'] for c in json.load(open(os.path.join(root, 'cities', 'index.json')))]:
        if cid not in G: print('NO GUIDE', cid); continue
        iz, ie, keys = G[cid]
        shops = json.load(open(os.path.join(root, 'cities', cid + '.json')))['shops']
        hs = [(x['id'], hay(x)) for x in shops if (x.get('google') or {}).get('rating', 0) > 4.0]
        eat = []
        for k in keys:
            zh, en, icon, dz, de, kw = D[k]
            ids = [i for i, h in hs if any(w in h for w in kw)]
            if not ids: zero.append(f'{cid}:{k}')
            eat.append({'zh': zh, 'en': en, 'icon': icon, 'desc': [dz, de], 'ids': ids})
        out[cid] = {'intro': [iz, ie], 'eat': eat}
    json.dump(out, open(os.path.join(root, 'guides.json'), 'w'), ensure_ascii=False, separators=(',', ':'))
    print(len(out), 'cities;', len(zero), 'dishes with no shop yet:', ' '.join(zero))
