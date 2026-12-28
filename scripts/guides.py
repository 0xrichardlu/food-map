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
 # ---- Italy ----
 'carbonara': ('罗马四大意面', 'Roman pastas', '🍝', '培根蛋黄 carbonara、黑胡椒奶酪 cacio e pepe、番茄培根 amatriciana 和 gricia。', 'Carbonara, cacio e pepe, amatriciana and gricia.', ['carbonara', 'cacio e pepe', 'amatriciana', 'gricia', '培根蛋', '黑胡椒奶酪']),
 'suppli': ('炸饭团 Supplì', 'Supplì', '🍙', '罗马的番茄饭团裹马苏里拉炸，拉丝。', 'Fried tomato-rice balls with molten mozzarella.', ['supplì', 'suppli', '炸饭团']),
 'carciofi': ('罗马洋蓟', 'Roman artichokes', '🌼', '犹太区油炸洋蓟或香草焖洋蓟，春季最好。', 'Fried Jewish-style or braised Roman-style.', ['carciof', 'artichoke', '洋蓟']),
 'pizzaromana': ('罗马薄底披萨与方块披萨', 'Roman pizza', '🍕', '薄脆罗马披萨和按重量卖的方块披萨 pizza al taglio。', 'Crisp thin pizza and pizza al taglio by weight.', ['pizza', '披萨', 'pizzeria']),
 'gelato': ('意式冰淇淋 Gelato', 'Gelato', '🍨', '找颜色自然、装在金属桶里的手工店。', 'Look for natural colours in covered metal tubs.', ['gelato', 'gelateria', '冰淇淋', 'ice cream']),
 'espresso': ('站着喝的意式浓缩', 'Espresso at the bar', '☕', '意大利人在吧台站着一口喝完，配可颂 cornetto。', 'Drunk standing at the bar with a cornetto.', ['espresso', 'cornetto', 'cappuccino', '浓缩咖啡', 'caffè', 'bar caffè']),
 'tiramisu': ('提拉米苏', 'Tiramisù', '🍰', '咖啡浸手指饼和马斯卡彭，起源于威尼托。', 'Coffee-soaked savoiardi and mascarpone.', ['tiramis', '提拉米苏']),
 'risottomilanese': ('米兰藏红花烩饭', 'Risotto alla milanese', '🍚', '藏红花金黄烩饭，常配炖牛膝 ossobuco。', 'Saffron risotto, often with ossobuco.', ['risotto', '烩饭', 'ossobuco', '牛膝']),
 'cotoletta': ('米兰炸小牛排 Cotoletta', 'Cotoletta', '🍖', '带骨小牛排裹面包屑黄油煎，"象耳朵"。', 'Bone-in breaded veal fried in butter.', ['cotoletta', 'milanese', '炸小牛排', '米兰式']),
 'aperitivo': ('开胃酒时光 Aperitivo', 'Aperitivo', '🍹', '傍晚一杯 Spritz 或 Negroni，附带小食。', 'An evening Spritz or Negroni with snacks.', ['spritz', 'negroni', 'aperitivo', 'aperol', 'campari', '开胃酒']),
 'panettone': ('潘娜托尼', 'Panettone', '🍞', '米兰圣诞果干面包，好的甜点店全年都做。', "Milan's tall fruit bread.", ['panettone', '潘娜托尼']),
 'bistecca': ('佛罗伦萨大牛排', 'Bistecca alla fiorentina', '🥩', '厚切 T 骨牛排炭烤，按公斤计价，三分熟。', 'Thick T-bone grilled rare, priced by the kilo.', ['bistecca', 'fiorentina', 't-bone', 'florentine steak', '佛罗伦萨牛排', '大牛排']),
 'lampredotto': ('牛肚包 Lampredotto', 'Lampredotto', '🥪', '佛罗伦萨街头小吃：炖牛肚夹面包配青酱。', 'Florentine tripe sandwich with green sauce.', ['lampredotto', 'trippa', 'tripe', '牛肚']),
 'ribollita': ('托斯卡纳面包汤', 'Ribollita', '🥣', '黑甘蓝豆子面包汤，托斯卡纳农家菜。', 'Bread, bean and kale soup.', ['ribollita', 'pappa al pomodoro', '面包汤']),
 'pappardelle': ('野猪肉宽面', 'Pappardelle al cinghiale', '🍝', '托斯卡纳宽面配野猪肉酱。', 'Wide ribbons with wild boar ragù.', ['pappardelle', 'cinghiale', 'wild boar', '野猪', '宽面']),
 'chianti': ('基安蒂红酒', 'Chianti', '🍷', '托斯卡纳红酒，配牛排和冷肉。', 'Tuscan red with steak and salumi.', ['chianti', 'brunello', 'wine', '葡萄酒', 'vino', 'enoteca']),
 'cicchetti': ('威尼斯小吃 Cicchetti', 'Cicchetti', '🍢', '在小酒馆 bacaro 站着吃小面包片，配一杯 ombra 白酒。', 'Bar snacks in a bacaro with a glass of wine.', ['cicchett', 'bacaro', 'baccalà mantecato', 'baccala', '小吃']),
 'sarde': ('糖醋沙丁鱼 Sarde in saor', 'Sarde in saor', '🐟', '洋葱醋渍沙丁鱼，加葡萄干松子。', 'Sweet-sour sardines with onions, raisins and pine nuts.', ['sarde', 'saor', 'sardine', '沙丁鱼']),
 'nero': ('墨鱼汁意面', 'Squid-ink pasta', '🦑', '威尼斯黑色墨鱼汁意面或烩饭。', 'Black squid-ink pasta or risotto.', ['nero di seppia', 'squid ink', '墨鱼汁', 'seppia', 'cuttlefish']),
 'pizzanapoletana': ('那不勒斯披萨', 'Neapolitan pizza', '🍕', '软边起泡的玛格丽特，60 秒柴火烤，披萨的发源地。', 'Puffy-crusted margherita in 60 seconds — where pizza was born.', ['pizza', 'margherita', 'marinara', '披萨', 'pizzeria']),
 'pizzafritta': ('炸披萨', 'Pizza fritta', '🥟', '油炸的折叠披萨，那不勒斯街头小吃。', 'Deep-fried folded pizza.', ['pizza fritta', 'fried pizza', '炸披萨', 'frittatina', 'montanara']),
 'sfogliatella': ('贝壳酥 Sfogliatella', 'Sfogliatella', '🥐', '层层酥脆的贝壳形酥皮，里面是乳清奶酪。', 'Shell-shaped flaky pastry with ricotta.', ['sfogliatell', '贝壳酥']),
 'baba': ('朗姆巴巴', 'Babà', '🧁', '浸透朗姆酒的蘑菇形蛋糕。', 'Rum-soaked mushroom-shaped cake.', ['babà', 'baba', '巴巴']),
 'spaghettivongole': ('蛤蜊意面', 'Spaghetti alle vongole', '🍝', '那不勒斯海边的白酒蒜香蛤蜊意面。', 'Clams, garlic and white wine.', ['vongole', 'clam', '蛤蜊', 'frutti di mare', 'seafood pasta']),
 'tortellini': ('博洛尼亚饺子 Tortellini', 'Tortellini', '🥟', '肉馅小饺子，传统泡在清汤里吃。', 'Tiny meat-filled pasta, traditionally in broth.', ['tortellini', 'tortelloni', '饺子', '小饺子']),
 'ragu': ('博洛尼亚肉酱宽面', 'Tagliatelle al ragù', '🍝', '真正的博洛尼亚肉酱配鸡蛋宽面，不是意粉。', 'Real Bolognese ragù on egg tagliatelle.', ['ragù', 'ragu', 'bolognese', '肉酱', 'tagliatelle']),
 'mortadella': ('摩德代拉香肠', 'Mortadella', '🥓', '博洛尼亚的开心果大香肠，切薄片配佛卡夏。', 'Pistachio-studded sausage, sliced thin.', ['mortadella', '摩德代拉', 'salumi', 'tagliere', '冷肉']),
 'lasagne': ('千层面', 'Lasagne verdi', '🍝', '博洛尼亚的菠菜千层面配肉酱和白酱。', 'Spinach lasagne with ragù and béchamel.', ['lasagn', '千层面']),
 'agnolotti': ('皮埃蒙特小方饺', 'Agnolotti del plin', '🥟', '捏出来的小肉饺，配黄油鼠尾草或烤肉汁。', 'Pinched meat ravioli with butter and sage.', ['agnolotti', 'plin', '小方饺', 'ravioli']),
 'vitellotonnato': ('金枪鱼酱小牛肉', 'Vitello tonnato', '🥩', '冷切小牛肉淋金枪鱼蛋黄酱。', 'Cold veal with tuna mayonnaise.', ['vitello tonnato', 'tonnato', '金枪鱼酱']),
 'bicerin': ('Bicerin 咖啡', 'Bicerin', '☕', '都灵特产：浓缩咖啡、热巧克力和奶油分层。', 'Layered espresso, chocolate and cream.', ['bicerin', 'gianduj', 'chocolate', '巧克力', 'cioccolat']),
 'barolo': ('巴罗洛红酒', 'Barolo', '🍷', '皮埃蒙特的"酒中之王"，配松露和炖牛肉。', 'The king of Piedmont reds.', ['barolo', 'barbaresco', 'nebbiolo', 'wine', '葡萄酒', 'vino']),
 'amarone': ('阿玛罗尼红酒烩饭', 'Amarone risotto', '🍷', '维罗纳风干葡萄酿的阿玛罗尼，也用来做烩饭。', "Verona's Amarone, in the glass or in risotto.", ['amarone', 'risotto', '烩饭', 'valpolicella']),
 'pandoro': ('维罗纳黄金面包 Pandoro', 'Pandoro', '⭐', '星形黄油蛋糕，撒满糖粉。', 'Star-shaped butter cake under icing sugar.', ['pandoro', 'bigoli', '黄金面包']),
 'arancine': ('西西里炸饭团 Arancine', 'Arancine', '🍙', '巴勒莫的圆形炸饭团，肉酱或黄油火腿馅。', 'Fried rice balls with ragù or ham and butter.', ['arancin', '炸饭团', '饭团']),
 'cannoli': ('西西里奶酪卷 Cannoli', 'Cannoli', '🥐', '脆壳现场填乳清奶酪。', 'Crisp shells filled with ricotta to order.', ['cannol', '奶酪卷']),
 'panelle': ('鹰嘴豆炸饼 Panelle', 'Panelle', '🥪', '鹰嘴豆炸饼夹面包，巴勒莫街头小吃。', 'Chickpea fritters in a bun.', ['panelle', 'pane e panelle', 'sfincione', 'street food', '街头']),
 'pastasarde': ('沙丁鱼茴香意面', 'Pasta con le sarde', '🐟', '沙丁鱼、野茴香、葡萄干松子的西西里意面。', 'Sardines, wild fennel, raisins and pine nuts.', ['con le sarde', 'sarde', 'sardine', '沙丁鱼', 'norma']),
 'granita': ('西西里冰沙 Granita', 'Granita', '🍧', '杏仁或咖啡冰沙配奶油布里欧修，西西里早餐。', 'Almond or coffee granita with brioche.', ['granita', '冰沙', 'brioche']),
 # ---- Spain ----
 'jamon': ('伊比利亚火腿', 'Jamón ibérico', '🥓', '橡果喂养的伊比利亚黑猪火腿，手切薄片。', 'Acorn-fed Iberian ham, hand-sliced.', ['jamón', 'jamon', 'ibérico', 'iberico', '火腿', 'ham']),
 'croquetas': ('炸丸子 Croquetas', 'Croquetas', '🧆', '奶油白酱炸丸子，火腿或鳕鱼馅。', 'Creamy béchamel croquettes with ham or cod.', ['croqueta', 'croquette', '炸丸子', '可乐饼']),
 'bravas': ('辣酱土豆 Patatas bravas', 'Patatas bravas', '🥔', '炸土豆配辣番茄酱和蒜泥蛋黄酱。', 'Fried potatoes with spicy sauce and aioli.', ['bravas', '辣酱土豆', '土豆']),
 'tortilla': ('西班牙土豆蛋饼', 'Tortilla española', '🍳', '土豆洋葱厚蛋饼，好的要中间溏心。', 'Thick potato omelette, runny in the middle.', ['tortilla', '土豆蛋饼', '蛋饼', 'omelette']),
 'calamares': ('炸鱿鱼圈三明治', 'Bocadillo de calamares', '🥪', '马德里马约尔广场一带的炸鱿鱼面包。', "Madrid's fried-squid sandwich.", ['calamar', 'squid', '鱿鱼']),
 'cocido': ('马德里炖菜 Cocido', 'Cocido madrileño', '🍲', '鹰嘴豆、肉和蔬菜分三道上的炖锅，冬天吃。', 'Chickpea and meat stew served in courses.', ['cocido', '炖菜', 'callos', '牛肚']),
 'churros': ('吉事果配热巧克力', 'Churros con chocolate', '🍫', '油条一样的吉事果蘸浓稠热巧克力。', 'Fried dough dipped in thick hot chocolate.', ['churro', 'porra', '吉事果', 'chocolate con']),
 'vermut': ('苦艾酒 Vermut', 'Vermut', '🍸', '周末中午喝一杯桶装苦艾酒配橄榄薯片。', 'A tap vermouth with olives at weekend noon.', ['vermut', 'vermouth', '苦艾酒']),
 'paella': ('瓦伦西亚海鲜饭', 'Paella', '🥘', '瓦伦西亚正宗是鸡兔肉和豆子，锅底要有焦饭 socarrat。', 'The original has chicken, rabbit and beans; look for socarrat.', ['paella', '海鲜饭', 'arroz', '西班牙饭']),
 'fideua': ('海鲜面饭 Fideuà', 'Fideuà', '🍜', '用短面条代替米做的海鲜锅。', 'Paella made with short noodles.', ['fideuà', 'fideua', 'arroz negro', '墨鱼饭']),
 'horchata': ('油莎豆奶 Horchata', 'Horchata', '🥛', '瓦伦西亚冰镇油莎豆奶，配长条面包 fartons。', 'Iced tiger-nut milk with fartons.', ['horchata', 'orxata', 'fartons', '油莎豆']),
 'pantomaca': ('番茄面包 Pa amb tomàquet', 'Pa amb tomàquet', '🍅', '烤面包抹番茄、橄榄油和盐，加泰罗尼亚每餐都有。', 'Toast rubbed with tomato and olive oil.', ['pan con tomate', 'pa amb', 'tomato bread', '番茄面包']),
 'cremacatalana': ('加泰罗尼亚焦糖奶冻', 'Crema catalana', '🍮', '表面烤焦糖的柠檬肉桂奶冻。', 'Lemon-cinnamon custard with burnt sugar.', ['crema catalana', '焦糖奶冻', 'catalana']),
 'bombas': ('炸土豆弹 Bomba', 'Bomba', '💣', '巴塞罗那海边的肉馅土豆炸球。', 'Meat-filled potato bomb from Barceloneta.', ['bomba', '土豆弹']),
 'seafood_es': ('海鲜与烤章鱼', 'Seafood & pulpo', '🐙', '加利西亚烤章鱼、蒜香虾和当日海鲜。', 'Galician octopus, garlic prawns and fresh catch.', ['pulpo', 'octopus', 'gambas', 'prawn', '章鱼', '虾', 'marisco', 'seafood', '海鲜']),
 'salmorejo': ('冷番茄汤 Salmorejo', 'Salmorejo', '🍅', '安达卢西亚的浓稠冷番茄面包汤，比西班牙凉菜汤更浓。', 'Thick chilled tomato-bread soup.', ['salmorejo', 'gazpacho', '冷汤', '凉菜汤']),
 'pescaito': ('炸小鱼 Pescaíto frito', 'Pescaíto frito', '🐟', '安达卢西亚炸小鱼拼盘，马拉加海边配啤酒。', 'Andalusian fried small fish.', ['pescaíto', 'pescaito', 'fried fish', 'boquerones', 'adobo', '炸鱼', 'chopitos']),
 'espetos': ('炭烤沙丁鱼串 Espetos', 'Espetos', '🔥', '马拉加海滩上插在船里炭烤的沙丁鱼串。', 'Sardines skewered and grilled on the beach.', ['espeto', 'sardine', '沙丁鱼']),
 'rabo': ('炖牛尾 Rabo de toro', 'Rabo de toro', '🐂', '科尔多瓦和塞维利亚的红酒炖牛尾。', 'Oxtail braised in red wine.', ['rabo', 'oxtail', '牛尾']),
 'freetapas': ('免费小吃', 'Free tapas', '🍻', '格拉纳达点一杯酒就送一份小吃。', 'Order a drink in Granada and a tapa comes free.', ['tapas', 'tapa', '小吃']),
 'pintxos_es': ('巴斯克小吃 Pintxos', 'Pintxos', '🍢', '老城吧台一字排开的小吃，一家一两样，配 txakoli 白酒。', 'Bar-top bites, one or two per bar, with txakoli.', ['pintxo', 'pinxto', 'tapas', 'gilda', '小吃', 'txakoli']),
 'txuleta': ('巴斯克大牛排 Txuleta', 'Txuleta', '🥩', '老牛肋排炭烤，外焦里红。', 'Aged rib steak, charred outside and rare inside.', ['txuleta', 'chuleta', 'chuletón', 'chuleton', 'steak', '牛排']),
 'cheesecake_ss': ('巴斯克烧焦芝士蛋糕', 'Basque cheesecake', '🍰', 'La Viña 发明的表面烤焦、中间流心的芝士蛋糕。', 'Burnt-top, molten-centre cheesecake.', ['cheesecake', 'tarta de queso', '芝士蛋糕', '巴斯克蛋糕']),
 'bacalao': ('蒜油鳕鱼 Bacalao al pil-pil', 'Bacalao al pil-pil', '🐟', '巴斯克咸鳕鱼在蒜油里慢摇乳化。', 'Salt cod in emulsified garlic oil.', ['bacalao', 'pil-pil', 'pil pil', 'cod', '鳕鱼']),
 # ---- Netherlands / Belgium ----
 'bitterballen': ('炸肉丸 Bitterballen', 'Bitterballen', '🟤', '酒馆标配：炸肉酱小球蘸芥末配啤酒。', 'Fried ragout balls with mustard and beer.', ['bitterbal', 'kroket', 'croquette', '炸肉丸', '可乐饼']),
 'herring': ('生鲱鱼 Haring', 'Hollandse nieuwe', '🐟', '配洋葱和酸黄瓜，拎着尾巴一口吃，6 月新鲜鲱鱼最好。', 'Raw herring with onions, best in June.', ['haring', 'herring', '鲱鱼', 'kibbeling']),
 'pannenkoek': ('荷兰松饼 Pannenkoek', 'Dutch pancakes', '🥞', '大薄饼甜咸都有，小的叫 poffertjes。', 'Large thin pancakes; poffertjes are the mini ones.', ['pannenkoek', 'pancake', 'poffertje', '松饼', '薄饼']),
 'appeltaart': ('荷兰苹果派', 'Appeltaart', '🥧', '厚厚的苹果派配一大团鲜奶油，Winkel 43 最出名。', 'Deep apple pie with whipped cream.', ['appeltaart', 'apple pie', 'apple tart', '苹果派']),
 'stroopwafel': ('焦糖华夫 Stroopwafel', 'Stroopwafel', '🧇', '两片薄华夫夹焦糖，现烤的最好。', 'Thin waffles glued with caramel syrup, best warm.', ['stroopwafel', '焦糖华夫']),
 'rijsttafel': ('印尼米饭桌 Rijsttafel', 'Rijsttafel', '🍛', '殖民历史留下的印尼十几小碟配米饭。', 'Dozens of small Indonesian dishes with rice.', ['rijsttafel', 'indonesian', 'rendang', 'sate', 'satay', '印尼']),
 'brownbar': ('棕色咖啡馆', 'Brown café', '🍺', '烟熏发黄的老酒馆，喝一杯 Heineken 之外的本地啤酒。', 'Old wood-panelled pubs for a local beer.', ['bruin', 'brown café', 'brown cafe', 'eetcafé', 'eetcafe', 'proeflokaal', 'beer', '啤酒']),
 'moules_be': ('青口薯条', 'Moules-frites', '🦪', '一大锅白酒青口配薯条，比利时国菜。', "Belgium's national dish.", ['moules', 'mussel', '青口', '贻贝']),
 'frites': ('比利时薯条', 'Belgian fries', '🍟', '牛油炸两次，纸筒装，配蛋黄酱。', 'Twice-fried in beef fat, with mayonnaise.', ['frites', 'fries', 'frituur', 'friterie', 'frit', '薯条']),
 'gaufre': ('比利时华夫饼', 'Belgian waffles', '🧇', '列日华夫有珍珠糖、布鲁塞尔华夫方而轻。', 'Sugary Liège or light rectangular Brussels waffles.', ['gaufre', 'waffle', 'wafel', '华夫']),
 'carbonnade_be': ('啤酒炖牛肉 Stoofvlees', 'Carbonnade / stoofvlees', '🍲', '佛兰德啤酒炖牛肉配薯条。', 'Beef stewed in Flemish beer, with fries.', ['carbonnade', 'carbonade', 'stoofvlees', 'stew', '炖牛肉']),
 'belgianbeer': ('比利时啤酒', 'Belgian beer', '🍺', '修道院三料、兰比克和樱桃啤酒，每种配专用杯。', 'Trappist tripels, lambics and krieks, each in its own glass.', ['beer', 'tripel', 'lambic', 'gueuze', 'kriek', 'trappist', 'bier', 'bière', '啤酒']),
 'chocolate_be': ('比利时巧克力', 'Belgian chocolate', '🍫', '果仁夹心巧克力 praline 的发源地。', 'Birthplace of the filled praline.', ['chocolat', 'chocolate', 'praline', '巧克力']),
 'waterzooi': ('根特奶油炖鸡 Waterzooi', 'Waterzooi', '🍲', '根特的奶油蔬菜炖鸡或炖鱼。', "Ghent's creamy chicken or fish stew.", ['waterzooi', '炖鸡', 'stew']),
 'stoemp': ('蔬菜土豆泥 Stoemp', 'Stoemp', '🥔', '布鲁塞尔土豆泥拌蔬菜，配香肠。', 'Mash mixed with vegetables, with sausage.', ['stoemp', 'mash', '土豆泥']),
 'shrimpcroquette': ('北海灰虾可乐饼', 'Shrimp croquettes', '🦐', '北海灰虾奶油可乐饼，配炸欧芹和柠檬。', 'Grey-shrimp croquettes with fried parsley.', ['shrimp croquette', 'garnaalkroket', 'croquettes de crevettes', 'grey shrimp', '虾可乐饼']),
 # ---- Switzerland / Austria ----
 'fondue_ch': ('瑞士奶酪火锅', 'Swiss fondue', '🫕', '格吕耶尔和瓦什寒奶酪 moitié-moitié，面包叉着蘸。', 'Gruyère and Vacherin moitié-moitié.', ['fondue', '奶酪火锅']),
 'raclette_ch': ('瓦莱烤奶酪 Raclette', 'Raclette', '🧀', '半轮奶酪烤化刮到土豆上，配酸黄瓜。', 'Melted cheese scraped over potatoes.', ['raclette', '烤奶酪', '拉克莱特']),
 'roesti': ('瑞士薯饼 Rösti', 'Rösti', '🥔', '土豆丝煎成金黄薯饼，配煎蛋或小牛肉。', 'Golden potato cake, with egg or veal.', ['rösti', 'rosti', 'röschti', '薯饼']),
 'geschnetzeltes': ('苏黎世奶油小牛肉', 'Zürcher Geschnetzeltes', '🥩', '小牛肉片奶油蘑菇汁配薯饼。', 'Sliced veal in cream sauce with rösti.', ['geschnetzelt', 'zürcher', 'zurich-style', 'zurich style', '小牛肉', 'veal']),
 'perch': ('湖鲈鱼柳', 'Filets de perche', '🐟', '日内瓦湖鲈鱼柳黄油煎，配薯条。', 'Lake perch fillets in butter, with fries.', ['perche', 'perch', '鲈鱼', 'egli']),
 'chocolate_ch': ('瑞士巧克力', 'Swiss chocolate', '🍫', '老牌巧克力店的松露巧克力和热巧克力。', 'Truffles and hot chocolate from old chocolatiers.', ['chocolat', 'chocolate', 'schokolade', 'sprüngli', 'truffe', '巧克力']),
 'luxemburgerli': ('小马卡龙 Luxemburgerli', 'Luxemburgerli', '🧁', 'Sprüngli 的迷你马卡龙，苏黎世伴手礼。', "Sprüngli's mini macarons.", ['luxemburgerli', 'macaron', '马卡龙', 'sprüngli']),
 'bratwurst_ch': ('圣加仑烤肠和 Cervelat', 'Swiss sausages', '🌭', '瑞士国民香肠 Cervelat 和白色烤肠。', 'Cervelat and white veal bratwurst.', ['bratwurst', 'cervelat', 'wurst', '香肠', '烤肠']),
 'mehlsuppe': ('巴塞尔面粉汤', 'Basler Mehlsuppe', '🥣', '狂欢节凌晨喝的烤面粉洋葱汤。', 'Roasted-flour soup of the Basel carnival.', ['mehlsuppe', 'basler', '面粉汤']),
 'chuegelipastete': ('卢塞恩酥皮肉馅 Chügelipastete', 'Chügelipastete', '🥧', '酥皮盒里装小牛肉丸奶油酱。', 'Puff-pastry shell filled with veal in cream.', ['pastete', 'vol-au-vent', 'chügeli', '酥皮']),
 'bernerplatte': ('伯尔尼大拼盘', 'Berner Platte', '🍖', '各种熏肉香肠配酸菜和豆子。', 'Smoked meats and sausages with sauerkraut and beans.', ['berner platte', 'berner', 'sauerkraut', '酸菜', '拼盘']),
 'wienerschnitzel': ('维也纳炸小牛排', 'Wiener Schnitzel', '🍖', '小牛肉拍薄裹粉炸到起泡，配土豆沙拉和越橘酱。', 'Veal pounded thin and fried until it ripples.', ['schnitzel', '炸小牛排', '炸肉排', 'wiener']),
 'tafelspitz': ('清炖牛肉 Tafelspitz', 'Tafelspitz', '🍲', '铜锅端上的清炖牛肉，先喝汤，配苹果辣根酱。', 'Boiled beef in its broth with apple-horseradish.', ['tafelspitz', 'boiled beef', '清炖牛肉', '炖牛肉', 'plachutta']),
 'sachertorte': ('萨赫蛋糕', 'Sachertorte', '🍫', '杏子酱夹心的巧克力蛋糕，配无糖奶油。', 'Chocolate cake with apricot jam and whipped cream.', ['sacher', '萨赫', 'chocolate cake', 'torte', '巧克力蛋糕']),
 'strudel': ('苹果卷 Apfelstrudel', 'Apfelstrudel', '🥧', '薄如纸的酥皮卷苹果和葡萄干，热的配香草酱。', 'Paper-thin pastry rolled around apples.', ['strudel', '苹果卷', '果馅卷']),
 'kaiserschmarrn': ('皇帝松饼 Kaiserschmarrn', 'Kaiserschmarrn', '🥞', '撕碎的焦糖松饼配李子酱。', 'Shredded caramelised pancake with plum compote.', ['kaiserschmarr', '皇帝松饼', 'schmarrn']),
 'melange': ('维也纳咖啡馆 Melange', 'Viennese coffee house', '☕', '在老咖啡馆点一杯米朗琪，坐一下午。', 'Order a Melange and linger for hours.', ['melange', 'kaffeehaus', 'coffee house', 'café central', 'einspänner', '咖啡馆']),
 'heuriger': ('新酒酒馆 Heuriger', 'Heuriger', '🍷', '维也纳近郊葡萄农自家酒馆，喝新酒吃冷肉。', 'Vintners\' taverns serving new wine and cold cuts.', ['heurig', 'wine tavern', 'grüner veltliner', 'veltliner', 'wein', 'wine', '葡萄酒']),
 'wuerstel': ('香肠摊 Würstelstand', 'Würstelstand', '🌭', '深夜香肠摊的奶酪肠 Käsekrainer。', 'Late-night sausage stands; try the Käsekrainer.', ['käsekrainer', 'kasekrainer', 'würstel', 'wurst', 'sausage', '香肠']),
 'goulash_at': ('维也纳炖牛肉 Gulasch', 'Fiakergulasch', '🍲', '红椒粉炖牛肉配面包丸子。', 'Paprika beef stew with bread dumplings.', ['gulasch', 'goulash', '炖牛肉']),
 'nockerl': ('萨尔茨堡舒芙蕾', 'Salzburger Nockerl', '⛰️', '三座山峰造型的蛋白舒芙蕾。', 'Three-peaked meringue soufflé.', ['nockerl', '舒芙蕾', 'soufflé']),
 'mozartkugel': ('莫扎特巧克力球', 'Mozartkugel', '🍬', '开心果杏仁糖芯的巧克力球，Fürst 是原创。', 'Pistachio-marzipan chocolate ball.', ['mozartkugel', 'mozart', 'fürst', '巧克力球']),
 'knoedel': ('蒂罗尔丸子', 'Tyrolean Knödel', '🥟', '培根面包丸子 Speckknödel，泡汤或配沙拉。', 'Bacon-bread dumplings in broth or with salad.', ['knödel', 'knodel', 'dumpling', '丸子', 'gröstl', 'groestl']),
 'kaesespaetzle_at': ('奶酪面疙瘩', 'Kässpätzle', '🧀', '阿尔卑斯山的奶酪面疙瘩配炸洋葱。', 'Alpine cheese spätzle with crispy onions.', ['spätzle', 'spatzle', 'kässpätzle', 'kasnock', '面疙瘩']),
 'speck': ('蒂罗尔烟熏火腿 Speck', 'Tiroler Speck', '🥓', '风干烟熏火腿，配面包和山区奶酪。', 'Smoked cured ham with mountain cheese.', ['speck', '火腿', 'brettljause', 'jause']),
 'backhendl': ('施蒂利亚炸鸡 Backhendl', 'Backhendl', '🍗', '裹面包屑炸鸡配南瓜籽油沙拉。', 'Breaded fried chicken with pumpkin-seed oil salad.', ['backhendl', 'fried chicken', '炸鸡']),
 'kuerbiskernoel': ('南瓜籽油', 'Pumpkin-seed oil', '🎃', '施蒂利亚墨绿色南瓜籽油，淋沙拉和冰淇淋。', 'Dark-green Styrian oil, on salad and even ice cream.', ['kürbis', 'kurbis', 'pumpkin', '南瓜籽']),
 # ---- Portugal / Czechia / Hungary / Denmark ----
 'nata': ('葡式蛋挞 Pastel de nata', 'Pastel de nata', '🥧', '酥皮奶油蛋挞撒肉桂，Belém 老店最出名。', 'Flaky custard tart dusted with cinnamon.', ['pastel de nata', 'pastéis de nata', 'pasteis de nata', 'custard tart', 'nata', '蛋挞']),
 'bacalhau': ('葡式鳕鱼 Bacalhau', 'Bacalhau', '🐟', '咸鳕鱼据说有 365 种做法，炸鳕鱼饼和焗鳕鱼最常见。', 'Salt cod, said to have 365 recipes.', ['bacalhau', 'bacalao', 'salt cod', 'codfish', 'cod', '鳕鱼']),
 'sardinhas': ('炭烤沙丁鱼', 'Grilled sardines', '🐟', '夏天街头炭烤整条沙丁鱼，配面包和烤甜椒。', 'Whole sardines grilled in the street in summer.', ['sardinha', 'sardine', '沙丁鱼']),
 'bifana': ('猪排包 Bifana', 'Bifana', '🥪', '蒜酒腌猪排夹软面包，配一杯啤酒。', 'Garlic-wine marinated pork in a soft roll.', ['bifana', 'prego', '猪排包', 'pork sandwich']),
 'polvo': ('葡式章鱼', 'Polvo à lagareiro', '🐙', '烤章鱼淋大量橄榄油，配拍扁的小土豆。', 'Roast octopus drenched in olive oil with crushed potatoes.', ['polvo', 'octopus', '章鱼']),
 'ginjinha': ('樱桃酒 Ginjinha', 'Ginjinha', '🍒', '里斯本街角小店一口一杯的酸樱桃利口酒。', 'Sour-cherry liqueur by the shot.', ['ginjinha', 'ginja', 'cherry liqueur', '樱桃酒']),
 'francesinha': ('波尔图三明治 Francesinha', 'Francesinha', '🥪', '多层肉夹面包盖满融化奶酪，泡在啤酒番茄酱里。', 'Meat-stacked sandwich under melted cheese and beer sauce.', ['francesinha', '波尔图三明治']),
 'portwine': ('波特酒', 'Port wine', '🍷', '杜罗河对岸的酒窖品尝甜型加强葡萄酒。', 'Fortified wine tasted in the Gaia cellars.', ['port wine', 'porto wine', 'tawny', 'vinho do porto', '波特酒', 'wine', 'vinho']),
 'svickova': ('奶油牛肉 Svíčková', 'Svíčková', '🥩', '腌牛里脊配蔬菜奶油酱、面包丸子和蔓越莓。', 'Marinated beef in vegetable cream sauce with dumplings.', ['svíčková', 'svickova', 'sirloin in cream', 'beef sirloin', '奶油牛肉']),
 'pilsner': ('捷克生啤', 'Czech lager', '🍺', '皮尔森的故乡，酒馆里一杯接一杯的泡沫生啤。', 'Home of pilsner, poured with a thick head.', ['pilsner', 'pilsen', 'beer', 'pivo', 'lager', 'tankové', '啤酒']),
 'koleno': ('烤猪肘 Pečené koleno', 'Roast pork knuckle', '🍖', '整只烤猪肘配芥末和辣根，两个人吃。', 'Whole roast knuckle with mustard and horseradish.', ['koleno', 'pork knuckle', 'knuckle', '猪肘', 'pork knee']),
 'knedliky': ('面包丸子 Knedlíky', 'Knedlíky', '🍞', '切片面包丸子，蘸汁吃，捷克菜标配。', 'Sliced bread dumplings for mopping up sauce.', ['knedlík', 'knedlik', 'dumpling', '丸子']),
 'gulas_cz': ('捷克炖牛肉 Guláš', 'Czech goulash', '🍲', '浓稠的红椒洋葱炖牛肉，配面包丸子和啤酒。', 'Thick paprika beef stew with dumplings.', ['guláš', 'gulas', 'goulash', '炖牛肉']),
 'trdelnik': ('烟囱卷 Trdelník', 'Trdelník', '🍩', '面团缠在铁棒上烤，滚糖和核桃，游客最爱。', 'Spit-baked sugar pastry.', ['trdelník', 'trdelnik', 'chimney cake', '烟囱卷']),
 'gulyas': ('匈牙利牛肉汤 Gulyás', 'Gulyás', '🍲', '红椒粉牛肉汤，匈牙利国菜。', 'Paprika beef soup, the national dish.', ['gulyás', 'gulyas', 'goulash', '牛肉汤', '炖牛肉']),
 'paprikas': ('红椒鸡 Paprikás', 'Chicken paprikash', '🌶️', '红椒粉酸奶油炖鸡，配小面疙瘩。', 'Chicken in paprika sour-cream sauce with nokedli.', ['paprikás', 'paprikas', 'paprikash', '红椒鸡', 'pörkölt', 'porkolt']),
 'langos': ('炸面饼 Lángos', 'Lángos', '🫓', '炸面饼抹酸奶油撒奶酪和蒜。', 'Fried dough with sour cream, cheese and garlic.', ['lángos', 'langos', '炸面饼']),
 'kurtos': ('烟囱卷 Kürtőskalács', 'Chimney cake', '🍩', '面团缠在木棒上烤成焦糖空心卷。', 'Spit-baked caramelised spiral cake.', ['kürtős', 'kurtos', 'chimney cake', '烟囱卷']),
 'hu_cake': ('匈牙利蛋糕', 'Hungarian cakes', '🍰', '老咖啡馆的多博什蛋糕、苏姆洛伊海绵蛋糕和果馅卷。', 'Dobos torte, Somlói galuska and strudel in old cafés.', ['dobos', 'somlói', 'somloi', 'rétes', 'retes', 'strudel', 'flódni', 'esterházy', 'cake', '蛋糕']),
 'tokaji': ('托卡伊贵腐酒', 'Tokaji', '🍷', '"酒中之王"甜白葡萄酒，配鹅肝最好。', 'Sweet "wine of kings".', ['tokaj', 'tokaji', 'aszú', 'wine', '葡萄酒', 'bor']),
 'smorrebrod': ('开放三明治 Smørrebrød', 'Smørrebrød', '🥪', '黑麦面包上堆鲱鱼、烤猪肉或虾，午餐配阿夸维特酒。', 'Open rye sandwiches with herring, pork or shrimp.', ['smørrebrød', 'smorrebrod', 'open sandwich', 'open-faced', '开放三明治', 'rugbrød']),
 'kanelsnegl': ('肉桂卷 Kanelsnegl', 'Cinnamon swirl', '🥐', '丹麦面包店的肉桂卷和"丹麦酥"。', 'Cinnamon swirls and Danish pastries.', ['kanelsnegl', 'cinnamon', 'cardamom', 'pastry', 'danish', 'wienerbrød', '肉桂卷']),
 'sild': ('腌鲱鱼 Sild', 'Pickled herring', '🐟', '各种口味的腌鲱鱼，配黑麦面包。', 'Pickled herring in many flavours.', ['sild', 'herring', '鲱鱼']),
 'polse': ('丹麦热狗 Pølse', 'Danish hot dog', '🌭', '街边热狗车的红肠配炸洋葱和酸黄瓜。', 'Red sausages with crispy onions from street carts.', ['pølse', 'polse', 'hot dog', '热狗']),
 'newnordic': ('新北欧料理', 'New Nordic', '🌿', '哥本哈根带起的本地时令发酵料理潮流。', 'The local, seasonal, fermented movement born here.', ['new nordic', 'nordic', 'fermented', 'foraged', '北欧']),
 'flaeskesteg': ('脆皮烤猪 Flæskesteg', 'Flæskesteg', '🍖', '脆皮烤猪肉配紫甘蓝，丹麦家常菜。', 'Crackling roast pork with red cabbage.', ['flæskesteg', 'flaeskesteg', 'pork roast', 'roast pork', 'crackling', '烤猪']),
 # ---- Sweden / Norway / Poland / Greece ----
 'kottbullar': ('瑞典肉丸 Köttbullar', 'Swedish meatballs', '🧆', '肉丸配奶油酱、越橘酱和土豆泥。', 'Meatballs with cream sauce, lingonberries and mash.', ['köttbullar', 'kottbullar', 'meatball', '肉丸']),
 'skagen': ('斯卡根虾吐司', 'Toast Skagen', '🦐', '黄油煎面包堆满蛋黄酱拌虾和鱼子。', 'Butter-fried toast piled with shrimp mayo and roe.', ['skagen', 'shrimp', 'räk', '虾']),
 'kanelbulle': ('肉桂卷 Kanelbulle', 'Cinnamon bun', '🥐', 'Fika 时间的肉桂卷和豆蔻卷。', 'Cinnamon and cardamom buns for fika.', ['kanelbulle', 'kardemumma', 'cardamom', 'cinnamon', 'bun', '肉桂卷', 'fika']),
 'sill': ('腌鲱鱼 Sill', 'Pickled herring', '🐟', '芥末、莳萝各种口味的腌鲱鱼配新土豆。', 'Pickled herring with new potatoes.', ['sill', 'herring', 'strömming', '鲱鱼']),
 'gravlax': ('腌三文鱼 Gravlax', 'Gravlax', '🐟', '糖盐莳萝腌制三文鱼，配甜芥末酱。', 'Salt-sugar-dill cured salmon with mustard sauce.', ['gravlax', 'gravad', 'gravlaks', 'cured salmon', 'salmon', '三文鱼']),
 'newnordic_se': ('新北欧料理', 'New Nordic', '🌿', '本地时令食材的北欧精致料理。', 'Seasonal Nordic fine dining.', ['new nordic', 'nordic', 'fermented', 'foraged', '北欧']),
 'laks': ('挪威三文鱼', 'Norwegian salmon', '🐟', '烟熏、生食或烤，挪威三文鱼怎么吃都好。', 'Smoked, raw or grilled.', ['salmon', 'laks', '三文鱼']),
 'fiskesuppe': ('奶油鱼汤 Fiskesuppe', 'Fish soup', '🍲', '奶油白汤里煮鳕鱼、三文鱼和虾。', 'Creamy soup with cod, salmon and shrimp.', ['fish soup', 'fiskesuppe', 'seafood soup', '鱼汤']),
 'kingcrab': ('帝王蟹', 'King crab', '🦀', '北极帝王蟹腿，蘸黄油吃。', 'Arctic king crab legs with butter.', ['king crab', 'kongekrabbe', '帝王蟹', 'crab']),
 'brunost': ('棕奶酪 Brunost', 'Brown cheese', '🧀', '焦糖味的乳清奶酪，切薄片配华夫饼。', 'Caramelly whey cheese on waffles.', ['brunost', 'brown cheese', 'waffle', 'vaffel', '棕奶酪']),
 'skillingsbolle': ('肉桂卷 Skillingsbolle', 'Cinnamon bun', '🥐', '挪威面包店的大肉桂卷和豆蔻卷。', 'Big cinnamon and cardamom buns.', ['skillingsbolle', 'kanelbolle', 'cardamom', 'cinnamon', 'bun', '肉桂卷']),
 'pierogi': ('波兰饺子 Pierogi', 'Pierogi', '🥟', '土豆奶酪、酸菜蘑菇或肉馅，煮或煎配洋葱。', 'Dumplings with potato-cheese, sauerkraut or meat.', ['pierog', 'dumpling', '饺子']),
 'zurek': ('酸黑麦汤 Żurek', 'Żurek', '🍲', '发酵黑麦汤加香肠和鸡蛋，常装在面包碗里。', 'Sour rye soup with sausage and egg.', ['żurek', 'zurek', 'sour rye', 'rye soup', '酸汤']),
 'bigos': ('猎人炖菜 Bigos', 'Bigos', '🥘', '酸菜和多种肉慢炖，越热越香。', 'Sauerkraut stewed with meats.', ['bigos', 'hunter', 'sauerkraut', '酸菜']),
 'schabowy': ('波兰炸猪排 Schabowy', 'Kotlet schabowy', '🍖', '裹粉炸猪排配土豆和卷心菜沙拉。', 'Breaded pork cutlet with potatoes and slaw.', ['schabowy', 'kotlet', 'pork chop', 'schnitzel', 'cutlet', '炸猪排']),
 'paczki': ('波兰甜甜圈 Pączki', 'Pączki', '🍩', '玫瑰果酱夹心的油炸甜甜圈。', 'Rose-jam filled doughnuts.', ['pączk', 'paczk', 'doughnut', 'donut', '甜甜圈']),
 'zapiekanka': ('法棍披萨 Zapiekanka', 'Zapiekanka', '🥖', '半根法棍铺蘑菇奶酪烤，克拉科夫卡齐米日的夜宵。', 'Open baguette with mushrooms and cheese.', ['zapiekank', '法棍披萨']),
 'obwarzanek': ('克拉科夫面包圈', 'Obwarzanek', '🥯', '街头小推车卖的扭花芝麻面包圈。', 'Braided sesame bread rings from street carts.', ['obwarzanek', 'bagel', '面包圈']),
 'peka': ('铁钟焖烤 Peka', 'Peka', '🍲', '铁钟盖下炭火慢焖的羊肉、小牛肉或章鱼，多需提前预订。', 'Lamb, veal or octopus slow-baked under an iron bell.', ['peka', 'ispod peke', '铁钟']),
 'crnirizot': ('墨鱼汁烩饭', 'Black risotto', '🦑', '达尔马提亚经典，墨鱼汁染黑的海鲜烩饭。', 'Dalmatian squid-ink risotto.', ['black risotto', 'crni rižot', 'crni rizot', 'squid ink', 'cuttlefish risotto', '墨鱼汁']),
 'cevapi': ('巴尔干烤肉肠 Ćevapi', 'Ćevapi', '🌭', '小肉肠配面饼、红椒酱和洋葱。', 'Grilled minced-meat fingers with flatbread and ajvar.', ['ćevapi', 'cevapi', 'cevapcici', 'ćevapčići', '烤肉肠']),
 'strukli': ('奶酪面卷 Štrukli', 'Štrukli', '🧀', '萨格勒布招牌，面皮裹鲜奶酪，水煮或焗烤。', 'Zagreb cheese-filled pastry, boiled or baked.', ['štrukli', 'strukli', 'štruklji', 'struklji', '面卷']),
 'oysters_hr': ('斯通生蚝', 'Ston oysters', '🦪', '杜布罗夫尼克附近斯通湾的扁蚝。', 'Flat oysters from nearby Ston.', ['oyster', 'ston', 'kamenice', '生蚝']),
 'burek': ('布雷克酥饼 Burek', 'Burek', '🥧', '巴尔干早餐，薄酥皮包肉或奶酪。', 'Flaky Balkan pie with meat or cheese.', ['burek', 'börek', 'borek', '酥饼']),
 'pasticada': ('达尔马提亚炖牛肉', 'Pašticada', '🥩', '红酒和李子干慢炖牛肉，配面疙瘩。', 'Beef braised with wine and prunes, with gnocchi.', ['pašticada', 'pasticada', '炖牛肉']),
 'lohikeitto': ('三文鱼奶油汤 Lohikeitto', 'Salmon soup', '🐟', '赫尔辛基人的家常汤，三文鱼、土豆、莳萝。', 'Creamy salmon soup with dill.', ['salmon soup', 'lohikeitto', '三文鱼汤']),
 'poro': ('炒驯鹿肉', 'Reindeer', '🦌', '拉普兰风味，配土豆泥和越橘酱。', 'Sautéed reindeer with mash and lingonberries.', ['reindeer', 'poro', 'poronkäristys', '驯鹿']),
 'karjalan': ('卡累利阿米派', 'Karelian pie', '🥧', '黑麦薄皮包米粥，抹蛋黄油。', 'Rye crust filled with rice porridge.', ['karelian', 'karjalanpiirakka', '卡累利阿']),
 'korvapuusti': ('芬兰肉桂卷 Korvapuusti', 'Korvapuusti', '🥐', '"耳光"肉桂卷，配咖啡最好。', 'Finnish cinnamon-cardamom bun.', ['korvapuusti', 'cinnamon bun', 'cinnamon roll', 'cardamom', '肉桂卷']),
 'newnordic_fi': ('新北欧料理', 'New Nordic', '🌿', '本地野生食材与当季料理。', 'Wild, seasonal Nordic tasting menus.', ['new nordic', 'nordic', 'tasting menu', '北欧']),
 'kebap': ('土耳其烤肉 Kebap', 'Kebap', '🥙', '炭火烤肉：阿达纳、乌尔法、伊斯坎德尔。', 'Charcoal kebabs: Adana, Urfa, İskender.', ['kebab', 'kebap', 'adana', 'urfa', 'iskender', 'döner', 'doner', 'ocakbaşı', '烤肉']),
 'meze': ('开胃小菜 Meze 与茴香酒', 'Meze & rakı', '🫒', '酒馆里一桌冷热小菜配茴香酒。', 'Small plates with rakı in a meyhane.', ['meze', 'meyhane', 'rakı', 'raki', '小菜']),
 'baklava': ('果仁蜜饼 Baklava', 'Baklava', '🍯', '开心果千层酥，糖浆浸透。', 'Pistachio filo pastry in syrup.', ['baklava', 'künefe', 'kunefe', 'kadayıf', '蜜饼']),
 'kahvalti': ('土耳其早餐 Kahvaltı', 'Turkish breakfast', '🍳', '奶酪、橄榄、蜂蜜奶油、炒蛋，一大桌。', 'A spread of cheese, olives, honey, eggs.', ['turkish breakfast', 'kahvaltı', 'kahvalti', 'menemen', '早餐']),
 'balikekmek': ('鱼肉面包 Balık ekmek', 'Fish sandwich', '🐟', '码头边的烤鲭鱼三明治。', 'Grilled mackerel sandwich by the water.', ['balık ekmek', 'balik ekmek', 'fish sandwich', 'midye', 'mussel', '鱼肉面包']),
 'lahmacun': ('土耳其薄饼 Lahmacun / Pide', 'Lahmacun & pide', '🫓', '薄脆肉末饼和船形烤饼。', 'Thin minced-meat flatbread and boat pide.', ['lahmacun', 'pide', '薄饼']),
 'turkcoffee': ('土耳其咖啡与茶', 'Turkish coffee & tea', '☕', '铜壶煮咖啡、郁金香杯红茶。', 'Cezve coffee and tulip-glass tea.', ['turkish coffee', 'türk kahvesi', 'çay', 'turkish tea', '土耳其咖啡']),
 'struklji_si': ('卷饼 Štruklji', 'Štruklji', '🧀', '斯洛文尼亚面卷，填核桃、龙蒿或奶酪。', 'Rolled dumplings with cheese, tarragon or walnut.', ['štruklji', 'struklji', '卷饼']),
 'kranjska': ('卡尼奥拉香肠', 'Kranjska klobasa', '🌭', '斯洛文尼亚国宝香肠，配芥末辣根。', 'Carniolan sausage with mustard and horseradish.', ['kranjska', 'klobasa', 'carniolan', 'sausage', '香肠']),
 'potica': ('核桃卷 Potica', 'Potica', '🍞', '节庆核桃卷蛋糕。', 'Festive walnut roll cake.', ['potica', 'walnut roll', '核桃卷']),
 'kremsnita': ('布莱德奶油蛋糕', 'Kremšnita', '🍰', '香草奶油与鲜奶油的千层方块。', 'Bled-style custard cream slice.', ['kremšnita', 'kremsnita', 'cream cake', 'cream slice', '奶油蛋糕']),
 'fishchips': ('炸鱼薯条', 'Fish & chips', '🐟', '啤酒面糊炸鳕鱼，配粗薯条、豌豆泥和麦芽醋。', 'Battered cod with chips, mushy peas and malt vinegar.', ['fish and chips', 'fish & chips', 'fish n chips', 'chippy', 'chipper', '炸鱼薯条']),
 'sundayroast': ('周日烤肉', 'Sunday roast', '🥩', '酒馆周日的烤牛肉、约克郡布丁和肉汁。', 'Roast beef, Yorkshire pudding and gravy at the pub.', ['sunday roast', 'roast beef', 'yorkshire pudding', 'roast dinner', '周日烤肉']),
 'fullenglish': ('英式全套早餐', 'Full English', '🍳', '煎蛋、培根、香肠、焗豆、黑布丁。', 'Eggs, bacon, sausage, beans and black pudding.', ['full english', 'english breakfast', 'full scottish', 'scottish breakfast', 'fry up', 'full breakfast', '英式早餐']),
 'afternoontea': ('下午茶', 'Afternoon tea', '🫖', '三层架上的司康、凝脂奶油和小三明治。', 'Scones, clotted cream and finger sandwiches.', ['afternoon tea', 'cream tea', 'scone', 'high tea', '下午茶', '司康']),
 'pie': ('英式肉派', 'Pies', '🥧', '牛肉腰子派、伦敦东区的派和土豆泥。', 'Steak pies and East End pie & mash.', ['pie and mash', 'pie & mash', 'steak pie', 'pie', 'sausage roll', '肉派']),
 'curry_uk': ('英式咖喱', 'British curry', '🍛', '咖喱几乎是英国国民菜，提卡马萨拉就诞生在这里。', 'Tikka masala and the curry house tradition.', ['curry', 'tikka masala', 'balti', 'biryani', 'dishoom', '咖喱']),
 'gastropub': ('美食酒馆', 'Gastropub', '🍺', '老酒馆里吃认真做的英国菜，配一品脱生啤。', 'Serious British cooking with a pint.', ['gastropub', 'pub', 'ale', 'bitter', '酒馆']),
 'haggis': ('羊杂布丁 Haggis', 'Haggis', '🐑', '苏格兰国菜，配芜菁泥和土豆泥。', 'Scotland\'s national dish, with neeps and tatties.', ['haggis', 'neeps', '羊杂']),
 'whisky': ('苏格兰威士忌', 'Scotch whisky', '🥃', '在老酒吧里试几款单一麦芽。', 'Single malts in an old bar.', ['whisky', 'single malt', 'scotch', '威士忌']),
 'guinness': ('健力士黑啤', 'Guinness', '🍺', '都柏林老酒馆里倒得最好的一品脱。', 'The perfect pint in a Dublin pub.', ['guinness', 'stout', '健力士']),
 'irishstew': ('爱尔兰炖菜', 'Irish stew', '🍲', '羊肉土豆慢炖，或健力士炖牛肉。', 'Lamb and potato stew, or beef and Guinness.', ['irish stew', 'beef and guinness', 'guinness stew', 'coddle', '炖菜']),
 'oysters_ie': ('生蚝与海鲜杂烩汤', 'Oysters & chowder', '🦪', '爱尔兰生蚝配黑啤，海鲜奶油浓汤配黑面包。', 'Irish oysters and seafood chowder with brown bread.', ['oyster', 'chowder', 'seafood chowder', '生蚝']),
 'fullirish': ('爱尔兰全套早餐', 'Full Irish', '🍳', '加了白布丁和苏打面包的全套早餐。', 'Full breakfast with white pudding and soda bread.', ['full irish', 'irish breakfast', 'full breakfast', 'white pudding', 'soda bread', '爱尔兰早餐']),
 'balti': ('巴尔蒂咖喱', 'Balti', '🍛', '伯明翰发明的铁锅咖喱，"巴尔蒂三角"最出名。', "Birmingham's own wok-cooked curry.", ['balti', 'curry', '咖喱']),
 'scouse': ('利物浦炖菜 Scouse', 'Scouse', '🍲', '利物浦人的牛羊肉土豆炖菜，城市昵称就来自它。', "Liverpool's beef or lamb stew.", ['scouse', 'stew', 'lobscouse', '炖菜']),
 'sallylunn': ('莎莉露恩面包', 'Sally Lunn bun', '🍞', '巴斯老屋里的巨大布里欧修圆面包。', "Bath's giant brioche-style bun.", ['sally lunn', 'bun', 'bath bun', '面包']),
 'creamtea': ('奶油茶 Cream tea', 'Cream tea', '🫖', '司康配凝脂奶油和果酱，西南英格兰的下午传统。', 'Scones with clotted cream and jam.', ['cream tea', 'scone', 'afternoon tea', 'clotted cream', '司康']),
 'englishmarket': ('英国市场', 'English Market', '🧺', '科克有 200 多年历史的室内市场，熟食和海鲜。', "Cork's historic covered market.", ['english market', 'market', 'farmgate', '市场']),
 'kiluleib': ('黑麦面包配鳀鱼', 'Sprat sandwich', '🐟', '爱沙尼亚黑面包配腌小鳀鱼和鸡蛋。', 'Rye bread with marinated sprats and egg.', ['sprat', 'kilu', 'black bread', 'rye bread', '鳀鱼']),
 'newnordic_ee': ('新北欧料理', 'New Nordic', '🌿', '塔林近年崛起的本地食材创意菜。', "Tallinn's local-produce tasting menus.", ['nordic', 'tasting menu', 'seasonal', '北欧']),
 'medieval': ('中世纪酒馆', 'Medieval tavern', '🏰', '老城里烛光下吃麋鹿汤、喝蜂蜜啤酒。', 'Elk soup and honey beer by candlelight.', ['medieval', 'elk', 'honey beer', 'tavern', '中世纪']),
 'kringel': ('肉桂辫子面包', 'Kringel', '🥨', '爱沙尼亚的肉桂辫子面包和杏仁糖。', 'Cardamom-cinnamon braid and marzipan.', ['kringel', 'cinnamon', 'marzipan', 'bakery', '面包']),
 'judd': ('烟熏猪颈配蚕豆', 'Judd mat Gaardebounen', '🥓', '卢森堡国菜：烟熏猪颈肉配奶油蚕豆。', 'Smoked pork collar with broad beans.', ['judd', 'gaardebounen', 'smoked pork', '猪颈']),
 'cremant': ('卢森堡起泡酒', 'Crémant', '🥂', '摩泽尔河谷的起泡酒和雷司令。', 'Moselle crémant and riesling.', ['crémant', 'cremant', 'riesling', 'moselle', 'wine', '起泡酒']),
 'kniddelen': ('面疙瘩 Kniddelen', 'Kniddelen', '🥟', '卢森堡面疙瘩配培根和奶油。', 'Dumplings with bacon and cream.', ['kniddelen', 'dumpling', 'gromperekichelcher', 'potato fritter', '面疙瘩']),
 'lambsoup': ('冰岛羊肉汤', 'Lamb soup', '🍲', '放养羊肉和根菜熬的暖身汤。', 'Hearty lamb and root vegetable soup.', ['lamb soup', 'kjötsúpa', 'lamb', '羊肉汤']),
 'hotdog_is': ('冰岛热狗', 'Icelandic hot dog', '🌭', '羊肉热狗配脆洋葱和特制酱。', 'Lamb hot dog with crispy onions.', ['hot dog', 'pylsa', 'pylsur', '热狗']),
 'lobstersoup': ('龙虾汤', 'Lobster soup', '🦞', '冰岛小龙虾熬的浓汤。', 'Creamy langoustine soup.', ['lobster soup', 'langoustine', 'humar', '龙虾汤']),
 'fish_is': ('北极鱼', 'Icelandic fish', '🐟', '鳕鱼、北极红点鲑和鱼肉炖菜。', 'Cod, arctic char and plokkfiskur.', ['cod', 'arctic char', 'plokkfiskur', 'fish stew', 'fish', '鳕鱼']),
 'skyr': ('冰岛酸奶 Skyr', 'Skyr', '🥛', '浓稠的冰岛酸奶，常做成甜点。', 'Thick Icelandic yoghurt, often as dessert.', ['skyr', '酸奶']),
 'pljeskavica': ('巴尔干肉饼', 'Pljeskavica', '🍔', '塞尔维亚炭烤大肉饼，夹面包配卡伊马克奶油。', 'Grilled patty with kajmak in flatbread.', ['pljeskavica', 'kajmak', '肉饼']),
 'karadjordjeva': ('卡拉乔尔杰炸肉卷', 'Karađorđeva', '🥩', '奶油芝士馅的炸肉卷。', 'Rolled breaded schnitzel filled with kajmak.', ['karađorđeva', 'karadjordjeva', 'šnicla', 'schnitzel', '肉卷']),
 'sarma': ('卷心菜肉卷', 'Sarma', '🥬', '酸卷心菜叶包肉米慢炖。', 'Sour cabbage rolls with meat and rice.', ['sarma', 'cabbage roll', '卷心菜']),
 'rakija': ('拉基亚果酒', 'Rakija', '🥃', '巴尔干水果白兰地，李子味最常见。', 'Balkan fruit brandy.', ['rakija', 'šljivovica', 'brandy', '果酒']),
 'pesto': ('热那亚青酱', 'Pesto genovese', '🌿', '罗勒、松子和佩科里诺奶酪的青酱，配特飞面。', 'Basil pesto with trofie or trenette.', ['pesto', 'trofie', 'trenette', '青酱']),
 'focaccia_ge': ('热那亚佛卡夏', 'Focaccia genovese', '🍞', '橄榄油浸透的薄佛卡夏，早餐配卡布奇诺。', 'Oily, salty focaccia, eaten for breakfast.', ['focaccia', 'farinata', '佛卡夏']),
 'farinata': ('鹰嘴豆薄饼', 'Farinata', '🥞', '柴火炉烤的鹰嘴豆粉薄饼。', 'Wood-oven chickpea flatbread.', ['farinata', 'panissa', 'chickpea', '鹰嘴豆']),
 'frittomisto_ge': ('利古里亚炸海鲜', 'Fried seafood', '🦑', '纸筒装的炸小鱼和鱿鱼。', 'Paper cone of fried fish and squid.', ['fritto misto', 'fritto', 'acciughe', 'anchov', '炸海鲜']),
 'norma': ('诺尔玛茄子面', 'Pasta alla Norma', '🍆', '炸茄子、番茄和咸乳清奶酪的卡塔尼亚名菜。', 'Fried aubergine, tomato and ricotta salata.', ['norma', 'alla norma', '茄子']),
 'arancini_ct': ('西西里炸饭团', 'Arancini', '🍙', '卡塔尼亚人叫它 arancino，尖顶的那种。', 'Catania\'s pointed arancino.', ['arancin', '炸饭团']),
 'horsemeat': ('马肉烧烤', 'Horse meat grill', '🔥', '卡塔尼亚夜里街边炭烤马肉卷。', 'Street-grilled horse meat rolls.', ['cavallo', 'horse', 'polpette di cavallo', '马肉']),
 'orecchiette': ('猫耳朵面', 'Orecchiette', '🍝', '巴里老城奶奶们手搓的面，配西兰花苗。', 'Hand-made pasta with turnip tops.', ['orecchiette', 'cime di rapa', '猫耳朵']),
 'focaccia_ba': ('巴里佛卡夏', 'Focaccia barese', '🍅', '番茄橄榄铺满的厚佛卡夏。', 'Thick focaccia with tomatoes and olives.', ['focaccia', 'panzerotti', 'panzerotto', '佛卡夏']),
 'crudo_ba': ('生海鲜', 'Raw seafood', '🦪', '海边直接吃生海胆、生蚝和章鱼。', 'Raw sea urchins, oysters and octopus.', ['crudo', 'ricci', 'sea urchin', 'oyster', 'raw', '生海鲜']),
 'flamenquin': ('炸火腿肉卷', 'Flamenquín', '🥖', '火腿裹猪排卷起来油炸，科尔多瓦特产。', 'Breaded rolled pork and ham.', ['flamenquín', 'flamenquin', '肉卷']),
 'berenjenas': ('蜂蜜炸茄子', 'Fried aubergine with honey', '🍯', '安达卢西亚小吃：炸茄子淋甘蔗蜜。', 'Fried aubergine with cane honey.', ['berenjena', 'aubergine', 'eggplant', '茄子']),
 'ensaimada': ('螺旋酥', 'Ensaïmada', '🌀', '马略卡猪油螺旋面包。', 'Mallorca\'s spiral lard pastry.', ['ensaïmada', 'ensaimada', '螺旋']),
 'sobrasada': ('红椒软肠', 'Sobrasada', '🌶️', '马略卡的可涂抹红椒香肠。', 'Spreadable paprika sausage.', ['sobrasada', 'sobrassada', '软肠']),
 'tumbet': ('马略卡烩菜', 'Tumbet', '🍅', '茄子、土豆、甜椒层层烤。', 'Layered aubergine, potato and pepper.', ['tumbet', 'frito mallorquín', 'arroz brut', '烩菜']),
 'culurgiones': ('撒丁饺子', 'Culurgiones', '🥟', '麦穗捏边的土豆薄荷馅饺子，撒丁岛特产。', 'Wheat-ear sealed potato and mint dumplings.', ['culurgion', 'culurgiones', 'malloreddus', 'fregola', 'gnocchetti sardi', '撒丁']),
 'porceddu': ('撒丁烤乳猪', 'Porceddu', '🐖', '桃金娘熏烤的撒丁乳猪。', 'Myrtle-roasted suckling pig.', ['porceddu', 'maialetto', 'suckling pig', '乳猪']),
 'bottarga': ('鱼子干', 'Bottarga', '🐟', '撒丁岛的腌鲻鱼子，刨在意面上。', 'Cured mullet roe grated over pasta.', ['bottarga', '鱼子']),
 'seadas': ('撒丁蜂蜜奶酪饼', 'Seadas', '🍯', '炸奶酪饼淋苦蜂蜜。', 'Fried cheese pastry with bitter honey.', ['seadas', 'sebadas', '蜂蜜']),
 'casoncelli': ('贝加莫饺子', 'Casoncelli', '🥟', '黄油鼠尾草淋的肉馅饺子。', 'Meat ravioli with butter and sage.', ['casoncelli', 'casonsei', '饺子']),
 'polenta': ('玉米糊', 'Polenta', '🌽', '伦巴第山区主食，配炖肉或奶酪。', 'Polenta with stews or cheese.', ['polenta', 'taragna', '玉米糊']),
 'polentaosei': ('玉米糊小鸟蛋糕', 'Polenta e osei', '🐤', '贝加莫特色杏仁糖小鸟蛋糕。', 'Bergamo\'s marzipan bird cake.', ['polenta e osei', 'osei']),
 'parmigiano': ('帕玛森奶酪与帕尔马火腿', 'Parmigiano & prosciutto', '🧀', '帕尔马本地的陈年帕玛森和风干火腿拼盘。', 'Aged Parmigiano Reggiano and Prosciutto di Parma.', ['parmigiano', 'parmesan', 'prosciutto', 'parma ham', 'culatello', '帕玛森', '火腿']),
 'anolini': ('帕尔马小饺子 Anolini', 'Anolini in brodo', '🥟', '炖牛肉馅小圆饺，泡在清汤里吃。', 'Small stuffed pasta served in broth.', ['anolini', 'cappelletti', 'tortelli', 'tortelli d\'erbetta', '饺子']),
 'tortafritta': ('炸面包 Torta fritta', 'Torta fritta / gnocco fritto', '🥟', '炸得鼓起的面饼，配火腿冷肉一起吃。', 'Puffy fried dough eaten with cured meats.', ['torta fritta', 'gnocco fritto', 'gnocco', 'tigelle', 'crescentine', '炸面包', '炸面饼']),
 'balsamico': ('摩德纳黑醋', 'Aceto balsamico', '🍇', '传统陈年黑醋，滴在帕玛森、草莓甚至冰淇淋上。', 'Traditional aged balsamic, on cheese, fruit or gelato.', ['balsamic', 'balsamico', '黑醋', '香醋']),
 'tortellini_mo': ('摩德纳饺子 Tortellini', 'Tortellini', '🥟', '肉馅小饺子泡清汤，或奶油焗。', 'Tiny meat-filled pasta in broth or cream.', ['tortellini', 'tortelloni', '饺子']),
 'pici': ('锡耶纳粗面 Pici', 'Pici', '🍝', '手搓的粗意面，配蒜香番茄或野猪肉酱。', 'Hand-rolled thick pasta, with garlic-tomato or wild boar ragù.', ['pici', '粗面', 'cinghiale', 'wild boar', '野猪']),
 'panforte': ('锡耶纳硬糕 Panforte', 'Panforte & ricciarelli', '🍪', '香料坚果硬糕和杏仁软饼干。', 'Spiced nut cake and soft almond biscuits.', ['panforte', 'ricciarelli', 'cantucci', '杏仁饼']),
 'cecina': ('鹰嘴豆薄饼 Cecina', 'Cecina', '🥞', '比萨街头的鹰嘴豆粉烤饼，夹在佛卡夏里吃。', 'Chickpea flatbread, often stuffed in focaccia.', ['cecina', 'farinata', 'torta di ceci', '鹰嘴豆']),
 'gnocchisorr': ('索伦托焗团子', 'Gnocchi alla sorrentina', '🍅', '番茄马苏里拉焗土豆团子，陶碗上桌。', 'Potato gnocchi baked with tomato and mozzarella.', ['gnocchi', 'sorrentina', '团子', '土豆团子']),
 'limone': ('柠檬与柠檬酒', 'Lemons & limoncello', '🍋', '索伦托大柠檬做的柠檬酒、柠檬蛋糕和柠檬雪葩。', 'Limoncello, delizia al limone and lemon sorbet.', ['limoncello', 'limone', 'lemon', 'delizia', '柠檬']),
 'seafood_amalfi': ('海边海鲜', 'Seafood by the sea', '🐟', '蛤蜊面、炸海鲜和当日鲜鱼。', 'Spaghetti alle vongole, fried seafood and catch of the day.', ['vongole', 'clams', 'frittura', 'pesce', 'seafood', 'fish', '海鲜', '蛤蜊']),
 'tortillitas': ('炸虾饼 Tortillitas', 'Tortillitas de camarones', '🦐', '加的斯的小虾薄脆煎饼。', 'Crispy shrimp fritters from Cádiz.', ['tortillita', 'camarones', 'shrimp fritter', '虾饼']),
 'atun': ('红金枪鱼 Almadraba', 'Almadraba tuna', '🐟', '加的斯定置网捕的大西洋红金枪鱼，烤、生吃都行。', 'Bluefin tuna from the traditional almadraba.', ['atún', 'atun', 'tuna', 'almadraba', '金枪鱼']),
 'ternasco': ('阿拉贡烤羔羊 Ternasco', 'Ternasco de Aragón', '🐑', '烤乳羊排配土豆，萨拉戈萨招牌。', 'Roast suckling lamb with potatoes.', ['ternasco', 'cordero', 'lamb', '羊', '羔羊']),
 'tapas_zgz': ('El Tubo 小吃街', 'Tapas in El Tubo', '🍢', '老城 El Tubo 小巷里一家家吃小吃。', 'Tapas crawl through the El Tubo lanes.', ['tapas', 'tapa', 'pincho', 'pintxo', '小吃']),
 'normand': ('诺曼底菜', 'Normandy cooking', '🧈', '奶油、苹果和卡蒙贝尔奶酪做的诺曼底菜，鲁昂鸭最有名。', 'Cream, apples and Camembert; Rouen duck is the classic.', ['normand', 'normande', 'canard à la rouennaise', 'camembert', 'neufchâtel', 'crème', '诺曼底']),
 'calvados': ('苹果白兰地与苹果酒', 'Calvados & cider', '🍏', '诺曼底苹果酒和苹果白兰地，餐中“诺曼底洞”来一杯。', 'Normandy cider and apple brandy.', ['calvados', 'cidre', 'cider', 'pommeau', '苹果酒']),
 'gratin': ('焗奶油土豆 Gratin dauphinois', 'Gratin dauphinois', '🥔', '多菲内的奶油焗土豆片，配肉一起上。', 'Potatoes baked in cream.', ['gratin', 'dauphinois', '焗土豆']),
 'noix': ('格勒诺布尔核桃', 'Grenoble walnuts', '🌰', '核桃挞和核桃酒，格勒诺布尔核桃是原产地保护产品。', 'Walnut tart and walnut liqueur.', ['noix', 'walnut', '核桃']),
 'quiche': ('洛林咸派 Quiche lorraine', 'Quiche lorraine', '🥧', '鸡蛋奶油培根馅的咸派，诞生在洛林。', 'Egg, cream and bacon tart from Lorraine.', ['quiche', 'lorraine', '咸派']),
 'mirabelle': ('黄香李与马卡龙', 'Mirabelles & macarons', '🍑', '洛林黄香李挞、李子酒，还有南锡老式马卡龙和佛手柑糖。', 'Mirabelle plum tarts, Nancy macarons and bergamotes.', ['mirabelle', 'macaron', 'bergamote', 'baba', '黄香李', '马卡龙']),
 'brandade_n': ('尼姆鳕鱼泥', 'Brandade de Nîmes', '🐟', '咸鳕鱼橄榄油土豆泥，尼姆招牌。', 'Salt cod, olive oil and potato purée.', ['brandade', 'morue', 'cod', '鳕鱼']),
 'leitao': ('烤乳猪 Leitão', 'Leitão da Bairrada', '🐖', '科英布拉附近 Bairrada 的脆皮烤乳猪，配胡椒酱和起泡酒。', 'Crispy suckling pig with peppery sauce.', ['leitão', 'leitao', 'suckling pig', '乳猪']),
 'chanfana': ('红酒炖羊 Chanfana', 'Chanfana', '🍷', '陶锅红酒炖山羊肉，科英布拉一带的农家菜。', 'Goat slow-cooked in red wine in clay pots.', ['chanfana', 'cabrito', 'goat', '羊']),
 'cataplana': ('海鲜铜锅 Cataplana', 'Cataplana', '🦐', '阿尔加维的铜锅焖海鲜、猪肉和蛤蜊。', 'Copper-pot seafood stew from the Algarve.', ['cataplana', 'arroz de marisco', 'marisco', 'seafood', '海鲜']),
 'doces_alg': ('杏仁无花果甜点', 'Algarve sweets', '🍬', '阿尔加维的杏仁蛋黄小点心和无花果糖。', 'Almond, fig and egg-yolk sweets.', ['doce', 'amêndoa', 'almond', 'figo', '杏仁']),
 'vlaai': ('林堡水果挞 Vlaai', 'Limburgse vlaai', '🥧', '马斯特里赫特的发酵面团水果挞，樱桃、杏和米布丁口味。', 'Yeasted fruit tart from Limburg.', ['vlaai', '水果挞']),
 'zuurvlees': ('酸肉炖 Zuurvlees', 'Zuurvlees', '🍖', '林堡的甜酸炖牛肉，配薯条和苹果酱。', 'Sweet-sour Limburg beef stew with fries.', ['zuurvlees', 'stoofvlees', '炖牛肉']),
 'boulets': ('列日肉丸 Boulets', 'Boulets à la liégeoise', '🍖', '大肉丸浇糖浆洋葱酱，配薯条。', 'Meatballs in sweet syrup gravy with fries.', ['boulet', 'liégeois', '肉丸']),
 'peket': ('列日金酒 Péket', 'Péket', '🥃', '列日的杜松子酒，节日里一杯接一杯。', "Liège's juniper spirit.", ['péket', 'peket', 'genièvre', 'jenever']),
 'smazeny': ('炸奶酪 Smažený sýr', 'Smažený sýr', '🧀', '裹面包屑炸的奶酪块，配塔塔酱和薯条，捷克酒馆必备。', 'Breaded fried cheese with tartar sauce.', ['smažený', 'fried cheese', '炸奶酪']),
 'fish_pl': ('波罗的海鱼', 'Baltic fish', '🐟', '格但斯克的烟熏鱼、鲱鱼和炸鳕鱼。', 'Smoked fish, herring and cod by the Baltic.', ['śledź', 'herring', 'dorsz', 'cod', 'fish', 'ryba', '鲱鱼', '鳕鱼']),
 'goldwasser': ('金箔酒 Goldwasser', 'Goldwasser', '🥃', '格但斯克老牌草药利口酒，里面漂着金箔。', 'Herbal liqueur with gold flakes.', ['goldwasser', 'nalewka', 'vodka', 'wódka', '伏特加']),
 'bougatsa': ('希腊奶油酥 Bougatsa', 'Bougatsa', '🥧', '塞萨洛尼基早餐：千层酥皮包奶油、奶酪或肉末，撒糖粉肉桂。', "Thessaloniki's filo pie with custard or cheese.", ['bougatsa', 'μπουγάτσα', 'pie', 'pita', '奶油酥']),
 'meze_gr': ('希腊小菜 Meze', 'Meze & ouzo', '🫒', '小酒馆的小盘菜配茴香酒或齐普罗酒。', 'Small plates with ouzo or tsipouro.', ['meze', 'ouzo', 'tsipouro', 'ouzeri', '小菜']),
 'pasticciotto': ('莱切奶油酥 Pasticciotto', 'Pasticciotto', '🥧', '酥皮包卡仕达，莱切人的早餐，配杏仁奶冰咖啡。', 'Custard-filled shortcrust, eaten with almond iced coffee.', ['pasticciotto', 'caffè leccese', 'pasticceria', '奶油酥']),
 'rustico': ('莱切咸酥 Rustico', 'Rustico leccese', '🥟', '千层酥皮包番茄、马苏里拉和白酱。', 'Puff pastry with tomato, mozzarella and béchamel.', ['rustico', 'puccia', 'friselle', '咸酥']),
 'canederli': ('面包丸子 Canederli', 'Canederli', '🥟', '特伦蒂诺的面包丸子，加斑点火腿，泡清汤或浇黄油。', 'Bread dumplings with speck, in broth or butter.', ['canederl', 'strangolapreti', 'knödel', '丸子']),
 'trentodoc': ('特伦托起泡酒', 'Trentodoc', '🍾', '阿尔卑斯山麓的传统法起泡酒。', 'Alpine traditional-method sparkling wine.', ['trentodoc', 'ferrari', 'spumante', 'bollicine', '起泡酒']),
 'umbria': ('翁布里亚菜', 'Umbrian cooking', '🐗', '黑松露、野猪酱宽面、烤乳猪和小扁豆。', 'Black truffle, wild boar pasta, porchetta and lentils.', ['tartufo', 'truffle', 'cinghiale', 'porchetta', 'umbricelli', 'strangozzi', 'torta al testo', '松露']),
 'chocolate_pg': ('佩鲁贾巧克力', 'Perugia chocolate', '🍫', '“亲吻”巧克力的故乡，十月有巧克力节。', 'Home of Baci chocolates.', ['cioccolat', 'chocolate', 'baci', '巧克力']),
 'hornazo': ('萨拉曼卡肉馅饼 Hornazo', 'Hornazo', '🥧', '面包里夹香肠、火腿和鸡蛋，萨拉曼卡春季传统。', 'Bread pie with chorizo, ham and egg.', ['hornazo', 'farinato', 'empanada']),
 'iberico_cyl': ('伊比利亚火腿与烤肉', 'Ibérico & roasts', '🐖', '萨拉曼卡山区的伊比利亚火腿，配烤乳猪和炖肉。', 'Guijuelo ibérico ham and roast suckling pig.', ['ibérico', 'iberico', 'jamón', 'guijuelo', 'cochinillo', 'lechazo', 'chuletón', '火腿']),
 'carcamusas': ('托莱多炖肉 Carcamusas', 'Carcamusas', '🍲', '番茄炖猪肉和豌豆，托莱多小酒馆招牌。', 'Pork stewed in tomato with peas.', ['carcamusa', 'perdiz', 'partridge', 'venado', '炖肉']),
 'mazapan': ('托莱多杏仁糖', 'Mazapán de Toledo', '🍬', '修道院传下来的杏仁糖小点心。', 'Convent-made almond marzipan.', ['mazapán', 'mazapan', 'marzipan', '杏仁糖']),
 'manchego': ('曼切戈奶酪', 'Manchego', '🧀', '拉曼恰的羊奶酪，配葡萄酒。', 'La Mancha sheep cheese.', ['manchego', 'queso', 'cheese', '奶酪']),
 'arroz_ali': ('阿利坎特米饭', 'Alicante rice', '🥘', '阿利坎特以各种米饭出名：锅巴饭、墨鱼饭和海鲜饭。', 'Arroz a banda, black rice and seafood rice.', ['arroz', 'paella', 'caldero', 'a banda', '米饭']),
 'turron': ('杏仁牛轧糖 Turrón', 'Turrón', '🍬', '附近 Jijona 产的杏仁蜂蜜牛轧糖。', 'Almond and honey nougat from nearby Jijona.', ['turrón', 'turron', 'nougat', '牛轧糖']),
 'boyoz': ('伊兹密尔酥饼 Boyoz', 'Boyoz', '🥐', '犹太传统的油酥饼，配煮蛋和茶，伊兹密尔早餐。', 'Sephardic-origin pastry eaten with boiled eggs.', ['boyoz', 'gevrek', 'simit', 'bakery', 'fırın', '酥饼']),
 'kumru': ('伊兹密尔三明治 Kumru', 'Kumru', '🥪', '芝麻面包夹香肠和奶酪，烤得热乎。', 'Sesame bread with sausage and cheese.', ['kumru', 'sandwich', 'tost', '三明治']),
 'midye': ('酿青口 Midye dolma', 'Midye dolma', '🦪', '青口塞香料米饭，挤柠檬一口一个，街头小吃。', 'Mussels stuffed with spiced rice.', ['midye', 'mussel', 'seafood', 'balık', 'fish', '青口']),
 'cider_uk': ('西南英格兰苹果酒', 'West Country cider', '🍏', '布里斯托周边果园的苹果酒，酒馆里大杯喝。', 'Farmhouse cider from the orchards around Bristol.', ['cider', 'scrumpy', '苹果酒']),
 'tearoom': ('约克茶室', 'Yorkshire tea rooms', '🫖', '老茶室里的下午茶、司康和约克郡热胖子饼。', 'Afternoon tea, scones and Fat Rascals.', ['tea room', 'tearoom', 'afternoon tea', 'scone', 'fat rascal', 'bettys', '下午茶', '司康']),
 'yorkpud': ('约克郡布丁与周日烤肉', 'Yorkshire pudding', '🥩', '烤牛肉配膨起的约克郡布丁和肉汁。', 'Roast beef with Yorkshire pudding and gravy.', ['yorkshire pudding', 'roast', 'sunday', 'carvery', '烤肉']),
 'stottie': ('纽卡斯尔扁面包 Stottie', 'Stottie & pease pudding', '🥪', '大圆扁面包夹火腿和豌豆布丁，配一杯纽卡斯尔棕色艾尔。', 'Flat loaf with ham and pease pudding.', ['stottie', 'pease pudding', 'stotty', 'brown ale', 'sandwich', '三明治']),
 'mustamakkara': ('坦佩雷黑血肠', 'Mustamakkara', '🌭', '坦佩雷的黑血肠，配越橘果酱和牛奶，在市场摊上吃。', 'Black sausage with lingonberry jam.', ['mustamakkara', 'blood sausage', 'makkara', 'sausage', '血肠']),
 'sauna_fi': ('芬兰小酒馆与精酿', 'Finnish pubs & craft beer', '🍺', '河边小酒馆和本地精酿啤酒。', 'Riverside pubs and local craft beer.', ['beer', 'olut', 'brewery', 'panimo', 'pub', '啤酒']),
 'grotto': ('提契诺石屋酒馆 Grotto', 'Ticino grotto', '🍷', '山边石屋里吃玉米糊、炖肉和冷肉，配梅洛红酒。', 'Rustic stone taverns with polenta, braises and Merlot.', ['grotto', 'polenta', 'brasato', 'merlot', 'risotto', 'luganighetta', '玉米糊']),
 'linzer': ('林茨挞 Linzer Torte', 'Linzer Torte', '🥧', '据说是最古老的蛋糕：榛子酥皮夹红醋栗果酱，格子花纹。', 'Nutty lattice tart with redcurrant jam.', ['linzer', 'torte', 'konditorei', 'kuchen', '蛋糕']),
 'stamppot': ('荷兰土豆泥 Stamppot', 'Stamppot & Dutch fare', '🥔', '土豆泥拌羽衣甘蓝或酸菜，配烟熏香肠。', 'Mash with kale or sauerkraut and smoked sausage.', ['stamppot', 'hutspot', 'rookworst', 'erwtensoep', 'kroket', '土豆泥']),
 'zadar_fish': ('达尔马提亚海鲜', 'Dalmatian seafood', '🐟', '扎达尔的炭烤鱼、海鲜汤和黑墨鱼饭。', 'Grilled fish, brodet and black risotto.', ['fish', 'riba', 'brodet', 'seafood', 'scampi', 'škampi', 'octopus', 'hobotnica', '鱼']),
 'maraschino': ('扎达尔樱桃酒', 'Maraschino', '🍒', '扎达尔几百年历史的马拉斯奇诺樱桃利口酒。', "Zadar's historic cherry liqueur.", ['maraschino', 'maraskino', 'cherry', '樱桃']),
 'piyaz': ('安塔利亚白豆沙拉 Piyaz', 'Antalya piyaz', '🫘', '安塔利亚做法的白豆沙拉，拌芝麻酱，常配烤肉丸。', 'White bean salad with tahini, served with köfte.', ['piyaz', 'şiş köfte', 'sis kofte', 'köfte', 'kofte', '肉丸']),
 'debreceni': ('德布勒森香肠', 'Debreceni sausage', '🌭', '用红椒粉调味的烟熏猪肉香肠，以这座城命名。', 'Paprika-spiced smoked pork sausage named after the city.', ['debreceni', 'kolbász', 'kolbasz', 'sausage', '香肠']),
 'ulsterfry': ('阿尔斯特早餐 Ulster Fry', 'Ulster fry', '🍳', '北爱尔兰全套早餐，加苏打面包和土豆饼。', 'Full breakfast with soda farl and potato bread.', ['ulster fry', 'fry', 'soda bread', 'soda farl', 'potato bread', 'breakfast', '早餐']),
 'rogal': ('圣马丁牛角包 Rogal', 'St. Martin croissant', '🥐', '波兹南特产，白罂粟籽杏仁馅的大牛角包。', "Poznań's white-poppy-seed croissant.", ['rogal', 'rogale', 'croissant', '牛角包', '可颂']),
 'gzik': ('土豆配洋葱奶酪 Pyry z gzikiem', 'Pyry z gzikiem', '🥔', '波兹南家常菜：带皮土豆配洋葱香葱拌的鲜奶酪。', 'Jacket potatoes with quark, onion and chives.', ['gzik', 'pyry', 'pyra', 'szare kluski', '土豆']),
 'fabada': ('阿斯图里亚斯豆子炖肉 Fabada', 'Fabada & cachopo', '🫘', '白豆配血肠、腊肠和五花肉慢炖；另有巨型夹芝士炸肉排 cachopo。', 'White beans with morcilla and chorizo; cheese-stuffed cachopo.', ['fabada', 'cachopo', 'fabes', 'asturian', 'asturiana', '豆']),
 'sidra': ('阿斯图里亚斯苹果酒 Sidra', 'Asturian cider', '🍏', '酒馆服务员高举酒瓶倒酒，让苹果酒起泡。', 'Natural cider poured from high above the head.', ['sidra', 'sidrería', 'sidreria', 'cider', '苹果酒']),
 'chistorra': ('纳瓦拉细香肠 Chistorra', 'Chistorra & Navarre fare', '🌭', '纳瓦拉的细红椒香肠，常做小吃；还有春季蔬菜和红椒。', 'Thin paprika sausage, piquillo peppers and Navarre veg.', ['chistorra', 'piquillo', 'pimientos', 'menestra', 'cordero', '香肠']),
 'worstenbrood': ('布拉班特香肠面包 Worstenbrood', 'Brabant sausage roll', '🌭', '北布拉班特特产：面包裹调味肉馅烤成。', 'Bread roll baked around spiced minced meat.', ['worstenbrood', 'saucijzenbroodje', 'brabant', 'brabants', '香肠面包']),
 'kasnudeln': ('克恩顿奶酪饺 Kasnudeln', 'Kärntner Kasnudeln', '🥟', '包着鲜奶酪、土豆和薄荷的手捏大饺子，配焦黄油。', 'Hand-crimped dumplings of quark, potato and mint.', ['kasnudel', 'kärntner', 'karntner', 'nudeln', 'reindling', '饺']),
 'halusky': ('羊奶酪土豆疙瘩 Bryndzové Halušky', 'Bryndzové halušky', '🥔', '斯洛伐克国菜：土豆面疙瘩拌羊奶酪和培根。', 'Potato dumplings with sheep cheese and bacon.', ['halušky', 'halusky', 'bryndz', 'pirohy', 'gnocchi', '疙瘩']),
 'kapustnica': ('酸菜汤 Kapustnica', 'Kapustnica', '🍲', '酸菜配香肠和蘑菇的浓汤，冬天和圣诞必喝。', 'Sauerkraut soup with sausage and mushrooms.', ['kapustnica', 'cabbage soup', 'sauerkraut soup', 'soup', '汤']),
 'greypeas': ('灰豌豆配培根 Pelēkie Zirņi', 'Grey peas with bacon', '🫛', '拉脱维亚国菜：灰豌豆配烟熏培根和洋葱。', 'Latvian grey peas with smoked bacon.', ['grey peas', 'gray peas', 'zirņi', 'zirni', 'peas', '豌豆']),
 'blackbalsam': ('里加黑香脂酒', 'Riga Black Balsam', '🥃', '二十多种草药泡的黑色苦酒，常兑进咖啡或鸡尾酒。', 'Herbal bitter liqueur, often in coffee or cocktails.', ['balsam', 'balzams', 'black balsam', '香脂']),
 'rye_lv': ('波罗的海黑麦面包', 'Baltic rye bread', '🍞', '酸甜的深色黑麦面包，配黄油、鲱鱼或蒜。', 'Dark sweet-sour rye bread with butter or herring.', ['rye', 'rupjmaize', 'rudzi', 'black bread', 'herring', '黑麦']),
 'cepelinai': ('齐柏林土豆饺 Cepelinai', 'Cepelinai', '🥟', '立陶宛国菜：土豆泥包肉馅，浇酸奶油和培根。', 'Potato dumplings stuffed with meat, with sour cream.', ['cepelin', 'zeppelin', 'didžkukuli', 'potato dumpling', '土豆饺']),
 'saltibarsciai': ('粉红冷汤 Šaltibarščiai', 'Pink cold beetroot soup', '🥣', '甜菜根酪乳冷汤，粉红色，配热土豆。', 'Cold beetroot and kefir soup with hot potatoes.', ['šaltibarščiai', 'saltibarsciai', 'cold beetroot', 'beetroot soup', 'pink soup', '冷汤']),
 'kibinai': ('卡拉伊姆馅饼 Kibinai', 'Kibinai', '🥟', '新月形酥皮馅饼，羊肉或鸡肉馅，源自特拉凯。', 'Crescent pastries filled with lamb or chicken.', ['kibin', 'pastry', 'pie', '馅饼']),
 'banitsa': ('保加利亚奶酪酥饼 Banitsa', 'Banitsa', '🥧', '酥皮夹白奶酪和鸡蛋，早餐配酸奶饮料。', 'Filo pastry with white cheese and egg.', ['banitsa', 'banica', 'баница', 'burek', 'pastry', '酥饼']),
 'shopska': ('保加利亚沙拉 Shopska', 'Shopska salad', '🥗', '番茄黄瓜青椒，堆满擦碎的白奶酪。', 'Tomato, cucumber and peppers under grated sirene.', ['shopska', 'шопска', 'salad', 'sirene', '沙拉']),
 'kebapche': ('保加利亚烤肉 Kebapche', 'Kebapche & grill', '🍖', '香料肉肠和肉饼炭烤，配薯条和啤酒。', 'Grilled spiced mince sausages and patties.', ['kebapche', 'кебапче', 'kyufte', 'кюфте', 'grill', 'skara', '烤肉']),
 'sarmale': ('罗马尼亚卷心菜卷 Sarmale', 'Sarmale', '🥬', '酸白菜叶包肉末米饭慢炖，配玉米糊和酸奶油。', 'Cabbage rolls with polenta and sour cream.', ['sarmale', 'cabbage roll', 'mămăligă', 'mamaliga', 'polenta', '卷心菜卷']),
 'mici': ('罗马尼亚烤肉肠 Mici', 'Mici', '🌭', '无肠衣的蒜香烤肉肠，配芥末和啤酒。', 'Skinless garlicky grilled sausages with mustard.', ['mici', 'mititei', 'grill', '烤肉肠']),
 'papanasi': ('奶酪甜甜圈 Papanași', 'Papanași', '🍩', '炸奶酪甜甜圈，配酸奶油和果酱。', 'Fried cheese doughnuts with sour cream and jam.', ['papanași', 'papanasi', 'doughnut', 'donut', '甜甜圈']),
 'balticbeer': ('本地精酿与啤酒馆', 'Local beer halls', '🍺', '东欧啤酒便宜好喝，配下酒小吃如蒜香炸面包。', 'Cheap, good local beer with bar snacks like garlic bread.', ['beer', 'brewery', 'pivnica', 'alus', 'craft', 'pub', '啤酒']),
 'ciorba': ('罗马尼亚酸汤 Ciorbă', 'Ciorbă', '🍲', '微酸的汤，牛肚汤 ciorbă de burtă 最有名。', 'Sour soups, most famously tripe soup.', ['ciorbă', 'ciorba', 'soup', 'tripe', '汤']),
 'bosniancoffee': ('波黑咖啡与甜点', 'Bosnian coffee & sweets', '☕', '铜壶煮的浓咖啡，配方糖和土耳其软糖；甜点有果仁蜜饼和酿苹果 tufahija。', 'Copper-pot coffee with lokum; baklava and tufahija.', ['bosnian coffee', 'coffee', 'kafa', 'baklava', 'tufahija', 'lokum', '咖啡']),
 'pita_ba': ('波黑卷饼 Pita', 'Burek & pita', '🥧', '螺旋酥皮卷，肉馅叫 burek，奶酪 sirnica，菠菜 zeljanica。', 'Coiled filo pies: burek, sirnica, zeljanica.', ['burek', 'pita', 'sirnica', 'zeljanica', 'krompiruša', '酥饼']),
 'begova': ('贝伊汤与波黑家常菜', 'Begova čorba & home cooking', '🍲', '奶油鸡肉秋葵汤，和酿洋葱、葡萄叶卷等家常炖菜。', 'Creamy chicken-okra soup and stuffed vegetables.', ['begova', 'čorba', 'corba', 'dolma', 'japrak', 'klepe', 'stew', '汤']),
 'njeguski': ('涅古什火腿与奶酪', 'Njeguši prosciutto & cheese', '🥓', '山区风干火腿配本地奶酪和红酒。', 'Air-dried mountain ham with local cheese and wine.', ['njegu', 'prosciutto', 'pršut', 'prsut', 'cheese', 'ham', '火腿']),
 'kotor_fish': ('科托尔湾海鲜', 'Bay of Kotor seafood', '🐟', '炭烤鲜鱼、青口、墨鱼汁烩饭和章鱼。', 'Grilled fish, mussels, black risotto and octopus.', ['fish', 'seafood', 'mussels', 'black risotto', 'octopus', 'squid', '鱼']),
 'tavekosi': ('酸奶焗羊肉 Tavë Kosi', 'Tavë kosi & fërgesë', '🍲', '阿尔巴尼亚国菜：羊肉焗酸奶鸡蛋；fërgesë 是红椒番茄奶酪炖菜。', 'Baked lamb in yoghurt; fërgesë pepper-cheese stew.', ['tavë', 'tave', 'kosi', 'fërgesë', 'fergese', 'lamb', '羊肉']),
 'byrek': ('阿尔巴尼亚酥饼 Byrek', 'Byrek', '🥧', '酥皮夹菠菜、奶酪或肉，早餐配酸奶。', 'Filo pie with spinach, cheese or meat.', ['byrek', 'burek', 'pie', 'pastry', '酥饼']),
 'qofte': ('烤肉丸 Qofte 与烤肉', 'Qofte & grill', '🍖', '香草肉丸和炭烤肉串，配沙拉和酸奶。', 'Herbed meatballs and grilled skewers.', ['qofte', 'qofte', 'grill', 'zgara', 'skewer', 'kebab', '肉丸']),
 'meze_cy': ('塞浦路斯开胃菜宴 Meze', 'Cypriot meze', '🫒', '二三十道小菜轮番上：哈罗米、肉串、炖羊肉一路吃到饱。', 'A parade of 20-30 small plates, from halloumi to kleftiko.', ['meze', 'mezze', 'taverna', 'tavern', '开胃菜']),
 'halloumi': ('哈罗米奶酪', 'Halloumi', '🧀', '塞浦路斯特产半硬奶酪，煎烤后外焦里韧。', 'Grilled squeaky Cypriot cheese.', ['halloumi', 'hellim', 'cheese', '奶酪']),
 'souvla': ('塞浦路斯烤肉 Souvla', 'Souvla & sheftalia', '🍖', '大块炭烤肉串和网油肉肠 sheftalia。', 'Big charcoal skewers and caul-fat sausages.', ['souvla', 'souvlaki', 'sheftalia', 'kleftiko', 'grill', '烤肉']),
 'fishpaprikas': ('多瑙河鱼汤 Riblja čorba', 'Fish paprikash', '🐟', '伏伊伏丁那河畔小馆的红椒鲤鱼汤，配面条或面包。', 'Paprika river-fish stew from Vojvodina riverside inns.', ['fish', 'riblja', 'paprikaš', 'paprikas', 'čorba', 'corba', '鱼汤']),
 'mostar_grill': ('黑塞哥维那烤肉与鳟鱼', 'Herzegovina grill & trout', '🍖', '古桥边吃烤肉肠、酿菜和内雷特瓦河鳟鱼。', 'Ćevapi, dolma and Neretva trout by the Old Bridge.', ['ćevapi', 'cevapi', 'trout', 'dolma', 'grill', '烤肉']),
 'struklji_maribor': ('施塔杰斯卡葡萄酒与南瓜籽油', 'Štajerska wine & pumpkin-seed oil', '🍷', '马里博尔有世界最老的葡萄藤，配南瓜籽油沙拉和农家菜。', 'Wine from the oldest vine and pumpkin-seed-oil dishes.', ['wine', 'pumpkin', 'vino', 'gostilna', '葡萄酒']),
 'tavce': ('焗白豆 Tavče Gravče', 'Tavče gravče', '🫘', '北马其顿国菜：陶锅焗红椒白豆。', 'Baked beans in a clay pot, the national dish.', ['tavče', 'tavce', 'gravče', 'gravce', 'beans', '豆']),
 'ajvar': ('红椒酱 Ajvar 与巴尔干沙拉', 'Ajvar & Balkan salads', '🫑', '烤红椒茄子酱，配肖普斯卡沙拉和白奶酪。', 'Roasted pepper relish with shopska salad and white cheese.', ['ajvar', 'shopska', 'šopska', 'salad', 'cheese', '沙拉']),
 'ohridtrout': ('奥赫里德湖鳟鱼', 'Ohrid trout', '🐟', '古老湖泊里的特有鳟鱼，炭烤或焗烤。', 'The lake’s endemic trout, grilled or baked.', ['trout', 'fish', 'pastrmka', '鳟鱼', '鱼']),
 'khinkali': ('格鲁吉亚汤包 Khinkali', 'Khinkali', '🥟', '大褶子肉汤包，拎着顶端咬一口先吸汤。', 'Twisted soup dumplings: bite, slurp, then eat.', ['khinkali', 'hinkali', 'dumpling', '包子', '饺']),
 'khachapuri': ('奶酪饼 Khachapuri', 'Khachapuri', '🧀', '船形阿扎尔奶酪饼配蛋黄黄油，或圆形伊梅列季版。', 'Cheese bread; the Adjarian boat comes with egg and butter.', ['khachapuri', 'adjaruli', 'imeruli', 'cheese bread', '奶酪饼']),
 'georgianwine': ('陶罐葡萄酒与恰恰', 'Qvevri wine & chacha', '🍷', '八千年历史的陶罐酿酒法，琥珀色橙酒和葡萄渣白兰地恰恰。', 'Amber qvevri wines and chacha grape brandy.', ['wine', 'qvevri', 'kvevri', 'saperavi', 'chacha', '葡萄酒']),
 'mtsvadi': ('格鲁吉亚烤肉与小菜', 'Mtsvadi & pkhali', '🍖', '葡萄藤炭烤肉串，配核桃菜泥 pkhali 和茄子卷。', 'Vine-wood skewers with walnut pkhali and aubergine rolls.', ['mtsvadi', 'pkhali', 'badrijani', 'lobio', 'shashlik', 'grill', '烤肉']),
 'khorovats': ('亚美尼亚烤肉 Khorovats', 'Khorovats', '🍖', '亚美尼亚炭烤肉串，配薄饼 lavash 和香草。', 'Charcoal barbecue wrapped in lavash with herbs.', ['khorovats', 'barbecue', 'kebab', 'grill', 'shashlik', '烤肉']),
 'tolma': ('亚美尼亚菜叶卷与薄饼', 'Tolma & lavash', '🌿', '葡萄叶卷肉、薄饼 lavash 和香草饼 zhingyalov hats。', 'Vine-leaf tolma, lavash and herb flatbread.', ['tolma', 'dolma', 'lavash', 'zhingyalov', 'harissa', '叶卷']),
 'armenianbrandy': ('亚美尼亚白兰地与葡萄酒', 'Armenian brandy & wine', '🥃', '亚拉腊白兰地和本地 Areni 红酒。', 'Ararat brandy and Areni red wine.', ['brandy', 'cognac', 'wine', 'areni', 'ararat', '白兰地']),
 'gata': ('亚美尼亚甜面包 Gata', 'Gata & sweets', '🥐', '酥甜面包 gata 和果仁甜点。', 'Sweet buttery gata and nut pastries.', ['gata', 'pakhlava', 'baklava', 'pastry', '甜点']),
 'placinte': ('摩尔多瓦馅饼 Plăcinte', 'Plăcinte', '🥧', '薄皮馅饼，奶酪、土豆、卷心菜或南瓜馅。', 'Thin pies with cheese, potato, cabbage or pumpkin.', ['placinte', 'plăcinte', 'pie', 'pastry', '馅饼']),
 'mamaliga': ('玉米糊 Mămăligă 与鸡汤', 'Mămăligă & zeamă', '🍲', '玉米糊配酸奶油羊奶酪，摩尔多瓦酸鸡汤 zeamă。', 'Polenta with sour cream and brânză; sour chicken soup.', ['mamaliga', 'mămăligă', 'zeama', 'zeamă', 'polenta', 'soup', '汤']),
 'moldovanwine': ('摩尔多瓦葡萄酒', 'Moldovan wine', '🍷', '地下酒窖之国：本地 Fetească 和 Rara Neagră。', 'Land of vast cellars: Fetească and Rara Neagră.', ['wine', 'vin', 'feteasca', 'fetească', 'cricova', 'purcari', '葡萄酒']),
 'cretan': ('克里特菜 Dakos 与 Staka', 'Cretan dishes', '🫒', '大麦干面包沙拉 dakos、奶油黄油 staka、蜗牛和婚礼饭。', 'Dakos rusk salad, staka, snails and gamopilafo.', ['dakos', 'staka', 'cretan', 'snails', 'chochlioi', 'gamopilafo', 'kalitsounia', '克里特']),
 'raki_gr': ('克里特拉基与小菜', 'Tsikoudia & meze', '🥃', '饭后免费送的葡萄渣白兰地 tsikoudia 和小点心。', 'Complimentary tsikoudia raki with small bites.', ['raki', 'tsikoudia', 'meze', '白兰地']),
 'santorini_fava': ('圣托里尼黄豌豆泥与番茄饼', 'Fava & tomato fritters', '🍅', '火山土种的黄豌豆泥 fava 和小番茄炸饼。', 'Volcanic-soil fava and tomatokeftedes.', ['fava', 'tomato fritter', 'tomatokeftedes', 'assyrtiko', '豌豆']),
 'corfu_pastitsada': ('科孚威尼斯风味菜', 'Pastitsada & sofrito', '🍝', '威尼斯遗风：香料炖肉配面 pastitsada、白酒蒜醋牛排 sofrito。', 'Venetian-legacy pastitsada and sofrito.', ['pastitsada', 'sofrito', 'bourdeto', 'kumquat', '炖肉']),
 'bodrum_meze': ('博德鲁姆海鲜与开胃菜', 'Bodrum seafood & meze', '🐟', '海边小酒馆的爱琴海开胃菜、烤鱼和茴香酒。', 'Aegean meze, grilled fish and rakı by the sea.', ['fish', 'seafood', 'meze', 'octopus', 'rakı', 'raki', '海鲜']),
 'istria_truffle': ('伊斯特拉松露与手卷面', 'Istrian truffles & fuži', '🍄', '伊斯特拉白松露、黑松露配手卷面 fuži 和 pljukanci。', 'Truffles over hand-rolled fuži and pljukanci.', ['truffle', 'tartufi', 'fuži', 'fuzi', 'pljukanci', '松露']),
 'espetada': ('马德拉月桂烤牛肉串 Espetada', 'Espetada & bolo do caco', '🍖', '月桂枝串烤牛肉，配大蒜黄油石板面包 bolo do caco。', 'Beef on bay-laurel skewers with garlic bolo do caco.', ['espetada', 'bolo do caco', 'picado', 'beef skewer', '烤肉']),
 'poncha': ('马德拉朗姆鸡尾酒 Poncha', 'Poncha & Madeira wine', '🍹', '甘蔗酒加蜂蜜柠檬现搅的 poncha，以及马德拉加强酒。', 'Cane-spirit poncha and fortified Madeira wine.', ['poncha', 'madeira wine', 'rum', 'wine', '酒']),
 'scabbard': ('黑刀鱼配香蕉', 'Black scabbardfish', '🐟', '深海黑刀鱼排配炸香蕉和百香果，马德拉特色。', 'Espada fillet with banana and passion fruit.', ['espada', 'scabbard', 'black scabbard', 'tuna', 'limpets', 'lapas', '鱼']),
 'furnas': ('火山温泉炖菜 Cozido', 'Cozido das Furnas', '🌋', '埋在火山地热里慢炖的肉菜锅。', 'Meat stew slow-cooked in volcanic ground.', ['cozido', 'furnas', 'stew', '炖']),
 'azores_sea': ('亚速尔帽贝与海鲜', 'Azorean limpets & seafood', '🦪', '蒜香黄油烤帽贝 lapas、金枪鱼和本地奶酪。', 'Garlic-butter limpets, tuna and island cheese.', ['lapas', 'limpets', 'tuna', 'octopus', 'cheese', 'seafood', '海鲜']),
 'papas': ('皱皮土豆配莫霍酱', 'Papas arrugadas & mojo', '🥔', '盐水煮小土豆配红绿莫霍酱，加那利必点。', 'Salt-crusted potatoes with red and green mojo.', ['papas arrugadas', 'mojo', 'potatoes', 'gofio', '土豆']),
 'canary_fish': ('加那利鲜鱼与山羊奶酪', 'Canarian fish & goat cheese', '🐟', '炭烤鹦嘴鱼、煎山羊奶酪配棕榈蜜。', 'Grilled vieja fish and fried goat cheese with palm honey.', ['vieja', 'cherne', 'fish', 'queso', 'goat cheese', 'carne de cabra', '鱼']),
 'ibiza_fish': ('伊维萨鱼汤 Bullit de peix', 'Bullit de peix & sofrit', '🐟', '鱼汤配藏红花饭 arroz a banda，和农家炖肉 sofrit pagès。', 'Fish stew with arroz a banda; sofrit pagès.', ['bullit', 'arroz', 'paella', 'fish', 'sofrit', 'seafood', '鱼']),
 'flao': ('伊维萨薄荷奶酪挞 Flaó', 'Flaó & greixonera', '🥧', '薄荷羊奶酪挞和面包布丁 greixonera。', 'Mint cheese tart and ensaïmada pudding.', ['flaó', 'flao', 'greixonera', 'cheesecake', '甜点']),
 'ricci': ('海胆意面与锡拉库萨海鲜', 'Sea-urchin pasta & Ortigia fish', '🦔', '奥提伽岛市场旁的海胆意面、生红虾和箭鱼。', 'Sea-urchin pasta, raw red prawns and swordfish.', ['ricci', 'sea urchin', 'pesce spada', 'swordfish', 'gamberi', 'crudo', '海胆']),
 'lucana': ('巴西利卡塔农家菜', 'Lucanian cucina', '🌶️', '脆干辣椒 peperoni cruschi、豆麦汤 crapiata 和手工面 cavatelli。', 'Crispy peppers, crapiata soup and cavatelli.', ['cruschi', 'crapiata', 'cavatelli', 'orecchiette', 'lucan', 'peperoni', '辣椒']),
 'pane_matera': ('马泰拉面包', 'Pane di Matera', '🍞', 'IGP 硬粒小麦大面包，配橄榄油和腌菜。', 'IGP durum-wheat bread with olive oil.', ['bread', 'pane', 'focaccia', '面包']),
 'flija': ('千层薄饼 Flija', 'Flija', '🥧', '炭火下一层层烤出的科索沃千层饼，配酸奶油和蜂蜜。', 'Layered crêpe-pie baked under embers, with cream and honey.', ['flija', 'flia', 'fli', 'pite', 'pita', '饼']),
 'qebapa': ('科索沃烤肉 Qebapa', 'Qebapa & grill', '🍖', '小肉肠 qebapa 配洋葱和烤饼，普里兹伦最有名。', 'Little grilled sausages with onions and flatbread.', ['qebap', 'qebapa', 'kebab', 'ćevap', 'cevap', 'grill', 'meat', '烤肉']),
 'macchiato_xk': ('科索沃玛奇朵', 'Kosovo macchiato', '☕', '普里什蒂纳咖啡馆文化的招牌：一杯浓缩加奶泡。', 'Pristina’s café culture runs on macchiato.', ['macchiato', 'makiato', 'espresso', 'coffee', '咖啡']),
 'trilece': ('三奶蛋糕 Trileçe', 'Trileçe', '🍰', '巴尔干版三奶蛋糕，焦糖顶。', 'Balkan tres leches with caramel top.', ['trileçe', 'trilece', 'tres leches', 'baklava', '蛋糕']),
 'buffet_ts': ('的里雅斯特熟肉小馆 Buffet', 'Buffet triestino', '🥩', '奥匈遗风的熟肉馆：蒸猪肉配芥末辣根和酸菜。', 'Habsburg-era boiled pork with mustard, horseradish and kraut.', ['buffet', 'porchetta', 'cotto', 'jota', 'kaiserfleisch', 'pork', 'sauerkraut', '猪肉']),
 'caffe_ts': ('的里雅斯特咖啡馆', 'Trieste coffee houses', '☕', '咖啡之都：点 capo in b（玻璃杯玛奇朵）。', 'Italy’s coffee port: order a capo in b.', ['capo', 'caffè', 'coffee', 'espresso', 'presnitz', '咖啡']),
 'cawl': ('威尔士羊肉汤 Cawl', 'Cawl & Welsh lamb', '🍲', '威尔士国汤：羊肉韭葱炖菜，配奶酪面包。', 'Welsh lamb and leek stew with bread and cheese.', ['cawl', 'welsh lamb', 'lamb', 'stew', '羊肉']),
 'welshcakes': ('威尔士小饼', 'Welsh cakes & bara brith', '🍪', '铁板煎的葡萄干小饼和茶味水果面包。', 'Griddled currant cakes and tea-soaked bara brith.', ['welsh cake', 'welshcake', 'bara brith', 'scone', '饼']),
 'ovosmoles': ('阿威罗蛋黄甜点 Ovos Moles', 'Ovos moles', '🥚', '威化壳里包着糖渍蛋黄，做成贝壳和鱼形。', 'Sweet egg-yolk filling in shell-shaped wafers.', ['ovos moles', 'egg', 'doce', 'pastry', '蛋']),
 'enguias': ('鳗鱼汤与海鲜', 'Eels & seafood', '🐟', '潟湖鳗鱼汤 caldeirada 和炸鳗鱼。', 'Lagoon eel stew and fried eels.', ['enguia', 'eel', 'caldeirada', 'bacalhau', 'seafood', 'fish', '鳗鱼']),
 'piadina': ('罗马涅薄饼 Piadina', 'Piadina romagnola', '🫓', '铁板烙的薄饼，夹火腿、斯夸克奶酪和芝麻菜。', 'Griddled flatbread with prosciutto, squacquerone and rocket.', ['piadina', 'piada', 'crescione', 'squacquerone', '薄饼']),
 'mykonos_sea': ('米科诺斯海鲜与小酒馆', 'Mykonos seafood & tavernas', '🐙', '港口边的烤章鱼、龙虾意面和辣奶酪 kopanisti。', 'Grilled octopus, lobster pasta and spicy kopanisti.', ['octopus', 'lobster', 'kopanisti', 'louza', 'seafood', 'fish', '海鲜']),
 'laurel': ('洛格罗尼奥 Laurel 街小吃', 'Calle Laurel pinchos', '🍢', '一条街几十家小吧，每家一道招牌：蘑菇串、烤青椒、猪耳。', 'One signature pincho per bar: mushrooms, peppers, pig ear.', ['pincho', 'pintxo', 'champiñ', 'mushroom', 'oreja', 'tapa', '小吃']),
 'rioja_wine': ('里奥哈葡萄酒', 'Rioja wine', '🍷', '西班牙最有名的红酒产区，酒吧按杯卖。', 'Spain’s famous red, poured by the glass.', ['rioja', 'wine', 'vino', 'crianza', 'tempranillo', '葡萄酒']),
 'marinera': ('穆尔西亚海军面包圈 Marinera', 'Marinera & zarangollo', '🥖', '面包圈抹俄式沙拉配鳀鱼，西葫芦炒蛋 zarangollo。', 'Breadstick with Russian salad and anchovy; courgette scramble.', ['marinera', 'zarangollo', 'pastel de carne', 'ensaladilla', 'paparajote', '小吃']),
 'sherry': ('赫雷斯雪莉酒小馆 Tabanco', 'Sherry & tabancos', '🍷', '老酒馆从木桶里直接打雪莉酒，配火腿和奶酪。', 'Sherry drawn from the cask with ham and cheese.', ['sherry', 'jerez', 'fino', 'oloroso', 'tabanco', 'manzanilla', 'wine', '雪莉']),
 'alentejo': ('阿连特茹菜', 'Alentejo cooking', '🐖', '黑猪肉配蛤蜊、面包糊 migas 和香菜面包汤。', 'Pork with clams, migas and coriander bread soup.', ['porco preto', 'migas', 'açorda', 'carne de porco', 'alentejana', 'black pork', '猪肉']),
 'morcilla': ('布尔戈斯血肠 Morcilla', 'Morcilla de Burgos', '🌭', '加米的血肠煎到外脆，配烤红椒。', 'Rice blood sausage fried crisp, with peppers.', ['morcilla', 'blood sausage', '血肠']),
 'lechazo': ('烤乳羊 Lechazo', 'Roast milk lamb', '🐑', '卡斯蒂利亚的乳羊在柴窑里慢烤，皮脆肉嫩。', 'Milk-fed lamb roasted in a wood oven.', ['lechazo', 'cordero', 'lamb', 'asado', 'cochinillo', '羊']),
 'cappellacci': ('南瓜帽子饺 Cappellacci', 'Cappellacci di zucca', '🎃', '费拉拉的南瓜馅大饺子，配黄油鼠尾草或肉酱。', 'Pumpkin pasta with butter and sage or ragù.', ['cappellacci', 'zucca', 'pumpkin', 'cappelletti', 'tortelli', 'ravioli', '饺']),
 'salama': ('费拉拉炖香肠 Salama da sugo', 'Salama da sugo & coppia', '🥖', '煮几小时的香料猪肉肠配土豆泥；还有麻花面包 coppia。', 'Long-cooked spiced sausage with mash; coppia bread.', ['salama', 'coppia', 'pasticcio', 'cappellacci', 'salumi', '香肠']),
 'rojoes': ('米尼奥炸猪肉 Rojões', 'Rojões & Minho cooking', '🐖', '猪肉块用猪油和葡萄酒煎，配血肠和土豆。', 'Pork fried in lard and wine, with blood sausage.', ['rojões', 'rojoes', 'cabrito', 'arroz de pato', 'porco', 'pork', '猪肉']),
 'extremadura': ('埃斯特雷马杜拉菜', 'Extremadura cooking', '🧀', '卡萨尔软奶酪用勺挖着吃，配面包糊 migas 和伊比利亚猪肉。', 'Spoonable Torta del Casar, migas and ibérico pork.', ['torta del casar', 'casar', 'migas', 'ibérico', 'iberico', 'presa', 'secreto', 'cheese', 'queso', '奶酪']),
 'sbrisolona': ('曼托瓦南瓜饺和碎饼 Sbrisolona', 'Tortelli di zucca & sbrisolona', '🎃', '南瓜杏仁饼馅的饺子配黄油；碎杏仁饼当甜点。', 'Pumpkin-amaretti tortelli; crumbly almond cake.', ['tortelli', 'zucca', 'sbrisolona', 'sbrisolona', 'risotto', 'luccio', 'cappellacci', '饺']),
 'tvaruzky': ('奥洛穆克臭奶酪 Tvarůžky', 'Olomouc tvarůžky', '🧀', '味道冲的熟成小奶酪，配啤酒、洋葱或炸着吃。', 'Pungent ripened cheese with beer, onion or fried.', ['tvarůžk', 'tvaruzk', 'syr', 'cheese', 'nakládaný', '奶酪']),
 'halaszle': ('鱼汤 Halászlé', 'Halászlé fish soup', '🐟', '红椒熬的河鱼汤，又红又辣。', 'Fiery paprika river-fish soup.', ['halászlé', 'halaszle', 'fish soup', 'harcsa', 'ponty', 'carp', '鱼汤']),
 'black_sea': ('黑海鱼 Cacao 与贻贝', 'Black Sea fish & mussels', '🐟', '炸小鱼、烤竹荚鱼和贻贝锅。', 'Fried sprats, grilled horse mackerel and mussels.', ['цаца', 'tsatsa', 'сафрид', 'миди', 'mussel', 'sprat', 'fish', 'риба', 'калкан', 'turbot', '鱼']),
 'pierniki': ('托伦姜饼 Pierniki', 'Toruń gingerbread', '🍪', '中世纪传下来的香料姜饼，做成各种花样。', 'Medieval spiced gingerbread in moulded shapes.', ['piernik', 'pierniki', 'gingerbread', '姜饼']),
 'cebularz': ('卢布林洋葱饼 Cebularz', 'Cebularz', '🧅', '扁面饼上铺洋葱和罂粟籽烤，街头早餐。', 'Flatbread topped with onion and poppy seed.', ['cebularz', 'cebularze', 'onion', 'forszmak', 'pierogi', '洋葱']),
 'smoked_fish_lt': ('立陶宛熏鱼', 'Baltic smoked fish', '🐟', '海边熏的鲽鱼、鳗鱼，配黑麦面包和啤酒。', 'Smoked flounder and eel with rye bread.', ['rūkyt', 'rukyt', 'smoked', 'flounder', 'eel', 'fish', 'žuv', '鱼']),
 'krap': ('斯库台湖鲤鱼 Tavë krapi', 'Lake Shkodër carp', '🐟', '湖里的鲤鱼焗洋葱番茄，或烤鳗鱼。', 'Lake carp baked with onion, or grilled eel.', ['krap', 'carp', 'ngjal', 'eel', 'peshk', 'fish', '鲤鱼']),
 'butteries': ('阿伯丁黄油面包 Buttery', 'Butteries & Cullen skink', '🥐', '又咸又油的扁圆面包当早餐；烟熏黑线鳕浓汤。', 'Salty flaky rowies; smoked haddock soup.', ['buttery', 'butteries', 'rowie', 'cullen skink', 'haddock', 'skink', '面包']),
 'cockles': ('斯旺西鸟蛤与紫菜饼', 'Cockles & laverbread', '🐚', '高尔半岛的鸟蛤配紫菜泥、培根，威尔士早餐。', 'Gower cockles with laverbread and bacon.', ['cockle', 'laverbread', 'laver', 'welsh breakfast', '蛤']),
 'pasty': ('康沃尔馅饼 Pasty', 'Cornish pasty', '🥟', '牛肉、土豆、芜菁和洋葱包进酥皮，边上捏成褶。', 'Beef, potato, swede and onion in crimped pastry.', ['pasty', 'pasties', 'cornish', '馅饼']),
 'golden_mile': ('莱斯特印度菜 Golden Mile', 'Leicester Indian food', '🍛', '金色一英里的古吉拉特素食、甜点和街头小吃。', 'Gujarati vegetarian food, sweets and chaat.', ['curry', 'masala', 'thali', 'dosa', 'paneer', 'chaat', 'biryani', 'samosa', 'tikka', '咖喱']),
 'bridie': ('福弗尔馅饼 Bridie', 'Forfar bridie', '🥟', '邓迪一带的马蹄形牛肉馅酥饼。', 'Horseshoe-shaped beef pasty from Angus.', ['bridie', 'pie', 'pastry', 'bakery', '馅饼']),
 'tordelli': ('卢卡肉馅饺', 'Tordelli lucchesi', '🥟', '肉酱浇的卢卡大饺子。', 'Meat-filled pasta with ragù.', ['tordell', 'tortelli', '饺子']),
 'buccellato': ('茴香葡萄干面包', 'Buccellato', '🍞', '卢卡的环形甜面包。', 'Lucca\'s ring-shaped sweet bread.', ['buccellato', 'taddeucci']),
 'farro': ('斯佩尔特小麦汤', 'Farro soup', '🥣', '加尔法尼亚纳的斯佩尔特小麦汤。', 'Garfagnana spelt soup.', ['farro', 'zuppa di farro', 'spelt', 'garmugia']),
 'pulpo': ('加利西亚章鱼', 'Pulpo a feira', '🐙', '煮章鱼片撒红椒粉和橄榄油。', 'Boiled octopus with paprika and oil.', ['pulpo', 'polbo', 'octopus', '章鱼']),
 'marisco': ('加利西亚海鲜', 'Galician seafood', '🦀', '鹅颈藤壶、扇贝、蛤蜊和蟹。', 'Barnacles, scallops, clams and crab.', ['marisco', 'percebe', 'vieira', 'zamburiña', 'navaja', 'seafood', '海鲜']),
 'empanada_ga': ('加利西亚馅饼', 'Empanada gallega', '🥧', '大张的金枪鱼或扇贝馅饼。', 'Tuna or scallop pie.', ['empanada', '馅饼']),
 'tartasantiago': ('圣地亚哥杏仁蛋糕', 'Tarta de Santiago', '🍰', '印着圣雅各十字的杏仁蛋糕。', 'Almond cake with the cross of St James.', ['tarta de santiago', 'almond cake', '杏仁蛋糕']),
 'padron': ('帕德隆小青椒', 'Pimientos de Padrón', '🫑', '"有的辣有的不辣"的煎小青椒。', 'Blistered green peppers; some are hot.', ['padrón', 'padron', 'pimientos', '青椒']),
 'pastizzi': ('马耳他酥饼', 'Pastizzi', '🥐', '乳清奶酪或豌豆馅的千层酥，几毛钱一个。', 'Flaky ricotta or pea pastries.', ['pastizz', 'qassatat', '酥饼']),
 'fenek': ('马耳他炖兔肉', 'Stuffat tal-fenek', '🐇', '马耳他国菜：红酒番茄炖兔肉。', 'Rabbit stewed in wine and tomato.', ['rabbit', 'fenek', '兔']),
 'ftira': ('马耳他夹饼', 'Ftira', '🥖', '圆环面包夹番茄酱、金枪鱼、橄榄和刺山柑。', 'Ring bread with tomato, tuna, olives and capers.', ['ftira', 'hobz', 'ħobż', 'maltese bread', '夹饼']),
 'lampuki': ('鲯鳅鱼派', 'Lampuki', '🐟', '秋季鲯鳅鱼做成鱼派或煎鱼。', 'Dorado, baked in pies or pan-fried.', ['lampuki', 'aljotta', 'fish soup', 'lampuka', '鱼派']),
 'maltaplatter': ('马耳他拼盘', 'Maltese platter', '🧀', '小羊奶酪、豆泥、香肠和面包的拼盘。', 'Gbejna, bigilla, sausage and bread.', ['maltese platter', 'gbejna', 'ġbejna', 'bigilla', 'platter', '拼盘']),
 'kinnie': ('苦橙汽水与本地啤酒', 'Kinnie & Cisk', '🍺', '马耳他苦橙汽水和 Cisk 啤酒。', 'Bitter-orange soda and Cisk lager.', ['kinnie', 'cisk', '啤酒']),
 'raksmorgas': ('鲜虾三明治', 'Räksmörgås', '🦐', '黑麦面包上堆满北海甜虾、蛋和莳萝。', 'Open sandwich piled with shrimp and egg.', ['räksmörgås', 'raksmorgas', 'räkor', 'shrimp sandwich', 'skagen', '虾']),
 'seafood_got': ('西海岸海鲜', 'West-coast seafood', '🦞', '哥德堡"鱼教堂"市场边的生蚝、龙虾和鱼汤。', 'Oysters, lobster and fish soup by the Fish Church.', ['seafood', 'oyster', 'lobster', 'hummer', 'fisk', 'fish', 'skaldjur', '海鲜']),
 'hagabulle': ('哈加大肉桂卷', 'Haga cinnamon bun', '🥐', '哈加老街的巨型肉桂卷。', 'Giant cinnamon buns in the Haga district.', ['kanelbulle', 'cinnamon bun', 'hagabulle', '肉桂卷']),
 'falafel_mo': ('马尔默炸丸子', 'Malmö falafel', '🧆', '马尔默人的"国民快餐"，几十克朗一个卷。', 'Malmö\'s beloved cheap falafel wrap.', ['falafel', '炸丸子']),
 'spettekaka': ('斯科讷塔糕', 'Spettekaka', '🎂', '斯科讷特产的蛋白霜塔糕。', 'Skåne\'s tall meringue spit cake.', ['spettekaka', 'äggakaka', 'ålagille', 'skånsk', '塔糕']),
 'fisketorget': ('卑尔根鱼市', 'Bergen fish market', '🐟', '港口鱼市的鱼汤、帝王蟹和鲸鱼。', 'Fish soup, king crab and more at the harbour.', ['fish market', 'fisketorget', 'fiskesuppe', 'fish soup', 'king crab', '鱼市']),
 'sodd': ('特隆赫姆肉丸汤', 'Sodd', '🍲', '特伦德拉格的清汤羊肉丸，配薄饼。', 'Clear mutton-and-meatball soup with flatbread.', ['sodd', 'meatball soup', '肉丸汤']),
 'souvlaki': ('烤肉串 Souvlaki / Gyros', 'Souvlaki & gyros', '🥙', '皮塔饼卷烤肉、番茄洋葱和酸奶黄瓜酱。', 'Grilled meat in pita with tzatziki.', ['souvlaki', 'gyro', 'kalamaki', 'pita', '烤肉串']),
 'moussaka': ('希腊茄子千层 Moussaka', 'Moussaka', '🍆', '茄子、肉酱和白酱层层烤。', 'Layers of aubergine, meat sauce and béchamel.', ['moussaka', 'mousaka', 'pastitsio', '茄子千层']),
 'horiatiki': ('希腊沙拉', 'Greek salad', '🥗', '番茄黄瓜橄榄配一整块菲达奶酪。', 'Tomato, cucumber and olives under a slab of feta.', ['greek salad', 'horiatiki', 'feta', '希腊沙拉']),
 'grilledfish_gr': ('烤鱼和章鱼', 'Grilled fish & octopus', '🐙', '海边小馆的炭烤鲜鱼和章鱼，配柠檬橄榄油。', 'Charcoal-grilled fish and octopus.', ['octopus', 'grilled fish', 'fresh fish', 'calamari', 'sardine', '章鱼', '烤鱼']),
 'loukoumades': ('希腊蜂蜜球 Loukoumades', 'Loukoumades', '🍯', '炸小面球淋蜂蜜撒肉桂核桃。', 'Fried dough balls with honey and cinnamon.', ['loukoumad', '蜂蜜球']),
 'freddo': ('希腊冰咖啡 Freddo', 'Freddo espresso', '☕', '希腊人一年四季都喝的冰摇浓缩。', 'Shaken iced espresso.', ['freddo', 'frappe', 'frappé', '冰咖啡']),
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
city('rouen', '鲁昂：诺曼底奶油菜、鲁昂鸭、苹果酒和生蚝。', 'Normandy cream cooking, Rouen duck, cider and oysters.', ['normand', 'calvados', 'oysters', 'crepe'])
city('grenoble', '格勒诺布尔：焗奶油土豆、核桃、奶酪火锅和阿尔卑斯奶酪。', 'Gratin dauphinois, walnuts and Alpine cheese.', ['gratin', 'noix', 'tartiflette'])
city('nancy', '南锡：洛林咸派、黄香李、老式马卡龙和朗姆巴巴。', 'Quiche lorraine, mirabelles, macarons and baba.', ['quiche', 'mirabelle'])
city('nimes', '尼姆：鳕鱼泥、普罗旺斯菜和桃红酒。', 'Brandade, Provençal cooking and rosé.', ['brandade_n', 'rose'])


# Italy
city('roma', '永恒之城：四大意面、炸饭团、洋蓟和冰淇淋。', 'Carbonara and its cousins, supplì, artichokes and gelato.', ['carbonara', 'suppli', 'carciofi', 'pizzaromana', 'gelato', 'espresso'])
city('milano', '时尚之都：藏红花烩饭、炸小牛排和开胃酒。', 'Saffron risotto, cotoletta and aperitivo.', ['risottomilanese', 'cotoletta', 'aperitivo', 'panettone', 'espresso', 'gelato'])
city('firenze', '托斯卡纳：大牛排、牛肚包、面包汤和基安蒂。', 'Bistecca, lampredotto, ribollita and Chianti.', ['bistecca', 'lampredotto', 'ribollita', 'pappardelle', 'chianti', 'gelato'])
city('venezia', '水城：小酒馆小吃、糖醋沙丁鱼、墨鱼汁和提拉米苏。', 'Cicchetti, sarde in saor, squid ink and tiramisù.', ['cicchetti', 'sarde', 'nero', 'tiramisu', 'aperitivo', 'gelato'])
city('napoli', '披萨的故乡：那不勒斯披萨、炸披萨、贝壳酥和朗姆巴巴。', 'Birthplace of pizza; sfogliatella and babà.', ['pizzanapoletana', 'pizzafritta', 'sfogliatella', 'baba', 'spaghettivongole', 'espresso'])
city('bologna', '"胖子城"：饺子、肉酱宽面、摩德代拉和千层面。', 'La Grassa: tortellini, ragù, mortadella and lasagne.', ['tortellini', 'ragu', 'mortadella', 'lasagne', 'gelato', 'aperitivo'])
city('rimini', '里米尼：罗马涅薄饼、海鲜炸物和意式饺。', 'Piadina, fried seafood and pasta.', ['piadina', 'tortellini', 'gelato'])
city('torino', '都灵：小方饺、金枪鱼酱小牛肉、Bicerin 和巴罗洛。', 'Agnolotti, vitello tonnato, bicerin and Barolo.', ['agnolotti', 'vitellotonnato', 'bicerin', 'barolo', 'aperitivo', 'gelato'])
city('verona', '罗密欧与朱丽叶的城市：阿玛罗尼烩饭和黄金面包。', 'Amarone risotto and pandoro.', ['amarone', 'pandoro', 'tiramisu', 'aperitivo', 'gelato'])
city('padova', '大学城帕多瓦：开胃酒斯普里茨、小吃、提拉米苏和意式冰淇淋。', 'Spritz, cicchetti, tiramisù and gelato.', ['aperitivo', 'cicchetti', 'tiramisu', 'gelato'])
city('como', '科莫湖：湖鱼、玉米糊、藏红花烩饭和冰淇淋。', 'Lake fish, polenta, saffron risotto and gelato.', ['fishlake', 'polenta', 'risottomilanese', 'gelato'])
city('palermo', '西西里街头小吃之都：炸饭团、奶酪卷、鹰嘴豆饼和冰沙。', 'Arancine, cannoli, panelle and granita.', ['arancine', 'cannoli', 'panelle', 'pastasarde', 'granita', 'gelato'])
city('cagliari', '撒丁岛首府：撒丁饺子、鱼子干意面、烤乳猪和蜂蜜奶酪饼。', 'Culurgiones, bottarga, porceddu and seadas.', ['culurgiones', 'bottarga', 'porceddu', 'seadas', 'gelato'])
city('bergamo', '贝加莫：黄油鼠尾草饺子、玉米糊和小鸟蛋糕。', 'Casoncelli, polenta and polenta e osei.', ['casoncelli', 'polenta', 'polentaosei', 'aperitivo', 'gelato'])
city('mantova', '曼托瓦：南瓜饺、碎杏仁饼和香肠烩饭。', 'Tortelli di zucca, sbrisolona and risotto.', ['sbrisolona', 'gelato', 'aperitivo'])
city('lucca', '卢卡：肉馅大饺子、小麦汤和茴香葡萄干面包。', 'Tordelli, farro soup and buccellato.', ['tordelli', 'farro', 'buccellato', 'bistecca', 'gelato'])
city('parma', '帕尔马：火腿、帕玛森、清汤小饺子和炸面包。', 'Prosciutto, Parmigiano, anolini and torta fritta.', ['parmigiano', 'anolini', 'tortafritta', 'gelato'])
city('ferrara', '费拉拉：南瓜帽子饺、炖香肠、麻花面包和千层派。', 'Cappellacci, salama da sugo and coppia bread.', ['cappellacci', 'salama', 'gelato'])
city('ravenna', '拉文纳：罗马涅薄饼、帽子饺和海鲜。', 'Piadina, cappelletti and Adriatic fish.', ['piadina', 'cappellacci', 'gelato'])
city('modena', '摩德纳：黑醋、肉馅小饺子和炸面饼。', 'Balsamic, tortellini and gnocco fritto.', ['balsamico', 'tortellini_mo', 'tortafritta', 'gelato'])
city('siena', '锡耶纳：手搓粗面、野猪肉酱、面包汤和香料硬糕。', 'Pici, wild boar, ribollita and panforte.', ['pici', 'ribollita', 'bistecca', 'panforte', 'gelato'])
city('pisa', '比萨：鹰嘴豆薄饼、托斯卡纳家常菜和冰淇淋。', 'Cecina, Tuscan home cooking and gelato.', ['cecina', 'ribollita', 'bistecca', 'gelato'])
city('sorrento', '索伦托：焗团子、柠檬酒、海鲜和冰淇淋。', 'Gnocchi alla sorrentina, limoncello, seafood and gelato.', ['gnocchisorr', 'limone', 'seafood_amalfi', 'gelato'])
city('salerno', '萨莱诺：那不勒斯披萨、阿马尔菲海鲜和柠檬。', 'Neapolitan pizza, Amalfi seafood and lemons.', ['pizzanapoletana', 'seafood_amalfi', 'limone', 'gelato'])
city('cadiz', '加的斯：炸小鱼、炸虾饼和红金枪鱼。', 'Fried fish, shrimp fritters and almadraba tuna.', ['pescaito', 'tortillitas', 'atun', 'jamon'])
city('jerez', '赫雷斯：雪莉酒小馆、炸小鱼、火腿和弗拉门戈。', 'Sherry tabancos, fried fish and ham.', ['sherry', 'pescaito', 'jamon'])
city('zaragoza', '萨拉戈萨：烤羔羊和 El Tubo 小吃街。', 'Ternasco lamb and tapas in El Tubo.', ['ternasco', 'tapas_zgz', 'jamon'])
city('genova', '热那亚：青酱特飞面、佛卡夏、鹰嘴豆薄饼和炸海鲜。', 'Pesto, focaccia, farinata and fried seafood.', ['pesto', 'focaccia_ge', 'farinata', 'frittomisto_ge', 'gelato'])
city('catania', '卡塔尼亚：诺尔玛茄子面、尖顶炸饭团、马肉烧烤和冰沙。', 'Pasta alla Norma, arancini, horse meat and granita.', ['norma', 'arancini_ct', 'horsemeat', 'granita', 'cannoli'])
city('taormina', '陶尔米纳：冰沙配布里欧、炸饭团、奶油卷和海鲜。', 'Granita, arancini, cannoli and seafood.', ['granita', 'arancini_ct', 'cannoli', 'ricci'])
city('siracusa', '锡拉库萨：海胆意面、生红虾、炸饭团和冰沙。', 'Sea-urchin pasta, raw prawns, arancini and granita.', ['ricci', 'arancini_ct', 'granita', 'cannoli'])
city('matera', '马泰拉：脆干辣椒、豆麦汤、手工面和马泰拉面包。', 'Peperoni cruschi, crapiata, cavatelli and bread.', ['lucana', 'pane_matera', 'orecchiette'])
city('bari', '巴里：猫耳朵面、番茄佛卡夏、生海鲜和炸面饺。', 'Orecchiette, focaccia barese and raw seafood.', ['orecchiette', 'focaccia_ba', 'crudo_ba', 'gelato'])
city('lecce', '巴洛克之城莱切：奶油酥、咸酥、猫耳朵面和杏仁奶咖啡。', 'Pasticciotto, rustico, orecchiette and almond coffee.', ['pasticciotto', 'rustico', 'orecchiette', 'gelato'])
city('trento', '特伦托：面包丸子、斑点火腿、玉米糊和起泡酒。', 'Canederli, speck, polenta and Trentodoc.', ['canederli', 'speck', 'polenta', 'trentodoc', 'strudel'])
city('trieste', '的里雅斯特：熟肉小馆、酸菜豆汤和咖啡馆。', 'Buffet pork, jota soup and coffee houses.', ['buffet_ts', 'caffe_ts', 'gelato'])
city('bolzano', '博尔扎诺：面包丸子、烟熏火腿、苹果卷和南蒂罗尔酒。', 'Knödel, speck, strudel and South Tyrol wine.', ['canederli', 'speck', 'strudel'])
city('perugia', '佩鲁贾：黑松露、野猪酱、烤乳猪和巧克力。', 'Truffle, wild boar, porchetta and chocolate.', ['umbria', 'chocolate_pg', 'gelato'])
# Spain
city('madrid', '首都的小吃酒吧：火腿、炸丸子、鱿鱼面包、炖菜和吉事果。', 'Jamón, croquetas, calamari rolls, cocido and churros.', ['jamon', 'croquetas', 'bravas', 'calamares', 'cocido', 'churros', 'vermut'])
city('barcelona', '加泰罗尼亚：番茄面包、海鲜饭、土豆弹、苦艾酒和焦糖奶冻。', 'Pa amb tomàquet, seafood rice, bombas, vermut and crema catalana.', ['pantomaca', 'paella', 'bombas', 'vermut', 'seafood_es', 'cremacatalana', 'croquetas'])
city('sevilla', '安达卢西亚：冷番茄汤、火腿、炖牛尾和炸小鱼。', 'Salmorejo, jamón, oxtail and fried fish.', ['salmorejo', 'jamon', 'rabo', 'pescaito', 'tortilla', 'croquetas'])
city('santiago', '朝圣终点：加利西亚章鱼、海鲜、馅饼、小青椒和杏仁蛋糕。', 'Pulpo, seafood, empanada, Padrón peppers and almond cake.', ['pulpo', 'marisco', 'empanada_ga', 'padron', 'tartasantiago'])
city('cordoba', '科尔多瓦：冷番茄汤、炸火腿肉卷、蜂蜜炸茄子和炖牛尾。', 'Salmorejo, flamenquín, honeyed aubergine and oxtail.', ['salmorejo', 'flamenquin', 'berenjenas', 'rabo', 'jamon'])
city('palma', '帕尔马：螺旋酥、红椒软肠、马略卡烩菜和海鲜饭。', 'Ensaïmada, sobrasada, tumbet and rice dishes.', ['ensaimada', 'sobrasada', 'tumbet', 'paella', 'croquetas'])
city('ibiza', '伊维萨：鱼汤配海鲜饭、农家炖肉和薄荷奶酪挞。', 'Bullit de peix, sofrit pagès and flaó.', ['ibiza_fish', 'flao', 'sobrasada', 'croquetas'])
city('laspalmas', '大加那利：皱皮土豆、莫霍酱、炭烤鲜鱼和山羊奶酪。', 'Papas arrugadas, mojo, fresh fish and goat cheese.', ['papas', 'canary_fish', 'croquetas'])
city('tenerife', '特内里费：皱皮土豆、山羊肉、乡村小馆 guachinche 和葡萄酒。', 'Papas arrugadas, goat, guachinches and wine.', ['papas', 'canary_fish', 'croquetas'])
city('valencia', '海鲜饭的故乡：瓦伦西亚饭、面饭和油莎豆奶。', 'Home of paella, fideuà and horchata.', ['paella', 'fideua', 'horchata', 'seafood_es', 'bravas', 'croquetas'])
city('salamanca', '萨拉曼卡：肉馅饼、伊比利亚火腿、烤乳猪和小吃。', 'Hornazo, ibérico ham, roasts and tapas.', ['hornazo', 'iberico_cyl', 'croquetas', 'freetapas'])
city('burgos', '布尔戈斯：加米血肠、烤乳羊、奶酪和小吃。', 'Morcilla, roast lamb, cheese and tapas.', ['morcilla', 'lechazo', 'croquetas'])
city('leon', '莱昂：点酒送小吃的 Barrio Húmedo、风干牛肉和血肠。', 'Free tapas in Barrio Húmedo, cecina and morcilla.', ['freetapas', 'cecina', 'morcilla'])
city('toledo', '托莱多：番茄炖肉、杏仁糖、曼切戈奶酪和野味。', 'Carcamusas, marzipan, Manchego and game.', ['carcamusas', 'mazapan', 'manchego', 'croquetas'])
city('alicante', '阿利坎特：各种米饭、牛轧糖、海鲜和小吃。', 'Rice dishes, turrón, seafood and tapas.', ['arroz_ali', 'turron', 'seafood_es', 'croquetas'])
city('sansebastian', '米其林密度最高的城市之一：小吃、大牛排、烧焦芝士蛋糕。', 'Pintxos, txuleta and burnt cheesecake.', ['pintxos_es', 'txuleta', 'cheesecake_ss', 'bacalao', 'seafood_es'])
city('bilbao', '巴斯克：小吃、蒜油鳕鱼和大牛排。', 'Basque pintxos, bacalao al pil-pil and txuleta.', ['pintxos_es', 'bacalao', 'txuleta', 'cheesecake_ss', 'croquetas'])
city('oviedo', '阿斯图里亚斯首府：豆子炖肉、苹果酒、炸肉排和奶酪。', 'Fabada, cider, cachopo and cheese.', ['fabada', 'sidra', 'croquetas'])
city('gijon', '希洪：苹果酒馆、豆子炖肉、炸肉排和海鲜。', 'Cider houses, fabada, cachopo and seafood.', ['sidra', 'fabada', 'croquetas'])
city('logrono', '洛格罗尼奥：Laurel 街小吃一条龙和里奥哈红酒。', 'Calle Laurel pinchos and Rioja wine.', ['laurel', 'rioja_wine', 'croquetas'])
city('murcia', '穆尔西亚：海军面包圈、西葫芦炒蛋、肉派和菜园蔬菜。', 'Marineras, zarangollo, meat pies and huerta veg.', ['marinera', 'croquetas', 'tortilla'])
city('pamplona', '奔牛节之城：小吃、细香肠、红椒和羊肉。', 'Pintxos, chistorra, piquillos and lamb.', ['pintxos_es', 'chistorra', 'croquetas'])
city('malaga', '太阳海岸：炭烤沙丁鱼串、炸小鱼和冷番茄汤。', 'Espetos, pescaíto frito and salmorejo.', ['espetos', 'pescaito', 'salmorejo', 'seafood_es', 'churros'])
city('marbella', '马贝拉：炸小鱼、海鲜、火腿可乐饼和土豆蛋饼。', 'Pescaíto frito, seafood, croquetas and tortilla.', ['pescaito', 'seafood_es', 'croquetas', 'tortilla'])
city('granada', '阿尔罕布拉宫脚下：点酒送小吃、冷汤和炖牛尾。', 'Free tapas, cold soups and oxtail.', ['freetapas', 'salmorejo', 'rabo', 'jamon', 'churros'])
city('caceres', '卡塞雷斯：卡萨尔软奶酪、面包糊、伊比利亚火腿和猪肉。', 'Torta del Casar, migas and ibérico ham.', ['extremadura', 'jamon', 'croquetas'])
city('almeria', '阿尔梅里亚：点酒送小吃、炸小鱼和红虾。', 'Free tapas, fried fish and red prawns.', ['freetapas', 'pescaito', 'jamon'])
# Netherlands
city('amsterdam', '运河城：炸肉丸、生鲱鱼、苹果派、印尼米饭桌和棕色咖啡馆。', 'Bitterballen, herring, apple pie, rijsttafel and brown cafés.', ['bitterballen', 'herring', 'appeltaart', 'pannenkoek', 'rijsttafel', 'brownbar'])
city('rotterdam denhaag utrecht', '荷兰城市：炸肉丸、鲱鱼、松饼和焦糖华夫。', 'Bitterballen, herring, pancakes and stroopwafels.', ['bitterballen', 'herring', 'pannenkoek', 'stroopwafel', 'appeltaart', 'rijsttafel'])
city('eindhoven', '设计之城：布拉班特香肠面包、炸肉丸和苹果派。', 'Worstenbrood, bitterballen and apple pie.', ['worstenbrood', 'bitterballen', 'appeltaart', 'brownbar'])
city('haarlem groningen leiden delft', '荷兰古城：炸肉丸、土豆泥配香肠、苹果派和棕色咖啡馆。', 'Bitterballen, stamppot, apple pie and brown cafés.', ['bitterballen', 'stamppot', 'appeltaart', 'brownbar', 'pannenkoek'])
city('maastricht', '马斯特里赫特：林堡水果挞、酸肉炖、啤酒和法式风味。', 'Vlaai, zuurvlees and Burgundian Limburg.', ['vlaai', 'zuurvlees', 'frites', 'belgianbeer'])
# Belgium
city('bruxelles', '欧洲之都：青口薯条、华夫饼、巧克力和啤酒。', 'Moules-frites, waffles, chocolate and beer.', ['moules_be', 'frites', 'gaufre', 'chocolate_be', 'belgianbeer', 'stoemp', 'shrimpcroquette'])
city('antwerpen', '钻石城：薯条、啤酒炖牛肉、青口和比利时啤酒。', 'Fries, stoofvlees, mussels and beer.', ['frites', 'carbonnade_be', 'moules_be', 'belgianbeer', 'chocolate_be', 'gaufre'])
city('leuven', '大学城鲁汶：比利时啤酒、薯条、啤酒炖牛肉和华夫饼。', 'Belgian beer, fries, stoofvlees and waffles.', ['belgianbeer', 'frites', 'carbonnade_be', 'gaufre'])
city('gent', '根特：奶油炖鸡、啤酒炖牛肉和啤酒。', 'Waterzooi, stoofvlees and beer.', ['waterzooi', 'carbonnade_be', 'frites', 'belgianbeer', 'moules_be', 'gaufre'])
city('liege', '列日：珍珠糖华夫、列日肉丸、金酒和薯条。', 'Liège waffles, boulets, péket and fries.', ['gaufre', 'boulets', 'peket', 'frites', 'belgianbeer'])
city('brugge', '中世纪水城：啤酒炖牛肉、青口、巧克力和华夫饼。', 'Flemish stew, mussels, chocolate and waffles.', ['carbonnade_be', 'moules_be', 'frites', 'chocolate_be', 'gaufre', 'belgianbeer'])
# Switzerland
city('zuerich', '苏黎世：奶油小牛肉、薯饼、奶酪火锅和巧克力。', 'Geschnetzeltes, rösti, fondue and chocolate.', ['geschnetzeltes', 'roesti', 'fondue_ch', 'chocolate_ch', 'luxemburgerli', 'bratwurst_ch'])
city('stgallen', '圣加仑：烤香肠、薯饼、奶酪火锅和巧克力。', 'Bratwurst, rösti, fondue and chocolate.', ['bratwurst_ch', 'roesti', 'fondue_ch', 'chocolate_ch'])
city('geneve', '日内瓦湖畔：湖鲈鱼柳、奶酪火锅和巧克力。', 'Lake perch, fondue and chocolate.', ['perch', 'fondue_ch', 'raclette_ch', 'chocolate_ch', 'roesti'])
city('lausanne', '日内瓦湖北岸：湖鲈鱼柳、奶酪火锅、烤奶酪和巧克力。', 'Lake perch, fondue, raclette and chocolate.', ['perch', 'fondue_ch', 'raclette_ch', 'chocolate_ch'])
city('basel', '巴塞尔：面粉汤、奶酪火锅和薯饼。', 'Mehlsuppe, fondue and rösti.', ['mehlsuppe', 'fondue_ch', 'roesti', 'chocolate_ch', 'bratwurst_ch'])
city('luzern', '卢塞恩：酥皮肉馅、奶酪火锅和湖鱼。', 'Chügelipastete, fondue and lake fish.', ['chuegelipastete', 'fondue_ch', 'roesti', 'perch', 'chocolate_ch'])
city('lugano', '意大利语区卢加诺：石屋酒馆、玉米糊、烩饭和冰淇淋。', 'Grotti, polenta, risotto and gelato.', ['grotto', 'gelato', 'chocolate_ch'])
city('bern', '伯尔尼：伯尔尼大拼盘、薯饼和奶酪火锅。', 'Berner Platte, rösti and fondue.', ['bernerplatte', 'roesti', 'fondue_ch', 'raclette_ch', 'chocolate_ch'])
# Austria
city('wien', '咖啡馆之城：维也纳炸小牛排、清炖牛肉、萨赫蛋糕、苹果卷和新酒酒馆。', 'Schnitzel, Tafelspitz, Sachertorte, strudel and Heurigen.', ['wienerschnitzel', 'tafelspitz', 'sachertorte', 'strudel', 'melange', 'heuriger', 'wuerstel'])
city('salzburg', '莫扎特故乡：萨尔茨堡舒芙蕾、莫扎特球、炸小牛排和啤酒。', 'Nockerl, Mozartkugeln, schnitzel and beer.', ['nockerl', 'mozartkugel', 'wienerschnitzel', 'kaiserschmarrn', 'strudel'])
city('innsbruck', '阿尔卑斯山城：蒂罗尔丸子、奶酪面疙瘩、烟熏火腿和皇帝松饼。', 'Knödel, Kässpätzle, Speck and Kaiserschmarrn.', ['knoedel', 'kaesespaetzle_at', 'speck', 'kaiserschmarrn', 'wienerschnitzel'])
city('graz', '施蒂利亚：炸鸡、南瓜籽油、炸小牛排和葡萄酒。', 'Backhendl, pumpkin-seed oil, schnitzel and wine.', ['backhendl', 'kuerbiskernoel', 'wienerschnitzel', 'heuriger', 'strudel'])
city('klagenfurt', '沃尔特湖畔：奶酪饺、炸小牛排、湖鱼和苹果卷。', 'Kasnudeln, schnitzel, lake fish and strudel.', ['kasnudeln', 'wienerschnitzel', 'fishlake', 'strudel'])
city('linz', '林茨：林茨挞、炸小牛排、面包丸子和啤酒馆。', 'Linzer Torte, schnitzel, dumplings and beer halls.', ['linzer', 'wienerschnitzel', 'knoedel', 'strudel'])

# Portugal / Czechia / Hungary / Denmark
city('lisboa', '七丘之城：葡式蛋挞、鳕鱼、炭烤沙丁鱼、猪排包和樱桃酒。', 'Pastéis de nata, bacalhau, sardines, bifanas and ginjinha.', ['nata', 'bacalhau', 'sardinhas', 'bifana', 'polvo', 'ginjinha'])
city('porto', '杜罗河畔：波尔图三明治、波特酒、鳕鱼和蛋挞。', 'Francesinha, port wine, bacalhau and nata.', ['francesinha', 'portwine', 'bacalhau', 'nata', 'polvo', 'bifana'])
city('coimbra', '科英布拉：脆皮烤乳猪、红酒炖羊和葡式蛋挞。', 'Leitão, chanfana and pastéis de nata.', ['leitao', 'chanfana', 'bacalhau', 'nata'])
city('aveiro', '阿威罗：蛋黄甜点、鳗鱼汤、鳕鱼和海鲜。', 'Ovos moles, eel stew, bacalhau and seafood.', ['ovosmoles', 'enguias', 'bacalhau', 'nata'])
city('braga', '布拉加：鳕鱼、波尔图三明治、蛋挞和炭烤章鱼。', 'Bacalhau, francesinha, nata and octopus.', ['bacalhau', 'francesinha', 'nata', 'polvo'])
city('guimaraes', '吉马良斯：米尼奥炸猪肉、鳕鱼、修道院甜点和蛋挞。', 'Rojões, bacalhau, convent sweets and nata.', ['rojoes', 'bacalhau', 'nata'])
city('faro', '法鲁：海鲜铜锅、炭烤沙丁鱼、章鱼和杏仁甜点。', 'Cataplana, sardines, octopus and almond sweets.', ['cataplana', 'sardinhas', 'polvo', 'doces_alg'])
city('lagos', '拉各斯：海鲜铜锅、炭烤沙丁鱼和章鱼。', 'Cataplana, grilled sardines and octopus.', ['cataplana', 'sardinhas', 'polvo', 'nata'])
city('evora', '埃武拉：阿连特茹黑猪、面包糊、炖菜和葡萄酒。', 'Alentejo pork, migas, stews and wine.', ['alentejo', 'bacalhau', 'nata'])
city('funchal', '马德拉：月桂烤牛肉串、石板面包、黑刀鱼和 poncha。', 'Espetada, bolo do caco, espada and poncha.', ['espetada', 'scabbard', 'poncha', 'nata'])
city('pontadelgada', '亚速尔：火山温泉炖菜、帽贝、金枪鱼和菠萝。', 'Cozido das Furnas, limpets, tuna and pineapple.', ['furnas', 'azores_sea', 'nata'])
city('praha', '百塔之城：奶油牛肉、烤猪肘、炖牛肉、面包丸子和生啤。', 'Svíčková, pork knuckle, goulash, dumplings and pilsner.', ['svickova', 'koleno', 'gulas_cz', 'knedliky', 'pilsner', 'trdelnik'])
city('brno', '布尔诺：奶油牛肉、炸奶酪、炖牛肉和生啤。', 'Svíčková, fried cheese, goulash and lager.', ['svickova', 'smazeny', 'gulas_cz', 'pilsner'])
city('olomouc', '奥洛穆克：臭奶酪、奶油牛肉、炸奶酪和生啤。', 'Tvarůžky, svíčková, fried cheese and lager.', ['tvaruzky', 'svickova', 'smazeny', 'pilsner'])
city('budapest', '多瑙河明珠：牛肉汤、红椒鸡、炸面饼、烟囱卷和托卡伊。', 'Gulyás, paprikash, lángos, chimney cake and Tokaji.', ['gulyas', 'paprikas', 'langos', 'kurtos', 'hu_cake', 'tokaji'])
city('debrecen', '德布勒森：同名香肠、牛肉汤、炸面饼和烟囱卷。', 'Debreceni sausage, gulyás, lángos and chimney cake.', ['debreceni', 'gulyas', 'langos', 'kurtos'])
city('pecs', '佩奇：红椒鱼汤、牛肉汤、炸面饼和匈牙利甜点。', 'Halászlé, gulyás, lángos and cakes.', ['halaszle', 'gulyas', 'langos', 'hu_cake'])
city('kobenhavn', '新北欧料理之都：开放三明治、肉桂卷、腌鲱鱼和热狗。', 'Smørrebrød, cinnamon swirls, herring and hot dogs.', ['smorrebrod', 'newnordic', 'kanelsnegl', 'sild', 'polse', 'flaeskesteg'])
city('aarhus', '奥胡斯：开放三明治、新北欧料理、肉桂卷和热狗。', 'Smørrebrød, New Nordic, kanelsnegl and hot dogs.', ['smorrebrod', 'newnordic', 'kanelsnegl', 'polse'])
city('odense', '安徒生故乡：开放三明治、肉桂卷和热狗。', 'Smørrebrød, cinnamon swirls and hot dogs.', ['smorrebrod', 'kanelsnegl', 'polse', 'newnordic'])
# Sweden / Norway / Poland / Greece
city('stockholm', '北方威尼斯：肉丸、虾吐司、腌鲱鱼、肉桂卷和新北欧料理。', 'Köttbullar, Toast Skagen, herring, kanelbullar and New Nordic.', ['kottbullar', 'skagen', 'sill', 'gravlax', 'kanelbulle', 'newnordic_se'])
city('uppsala', '大学城乌普萨拉：肉丸、肉桂卷和新北欧料理。', 'Köttbullar, kanelbullar and New Nordic.', ['kottbullar', 'kanelbulle', 'newnordic_se'])
city('goteborg', '西海岸海鲜之都：鲜虾三明治、海鲜、哈加大肉桂卷和肉丸。', 'Shrimp sandwiches, seafood, Haga buns and meatballs.', ['raksmorgas', 'seafood_got', 'hagabulle', 'kottbullar', 'newnordic_se'])
city('malmo', '马尔默：炸丸子卷、斯科讷塔糕、肉丸和肉桂卷。', 'Falafel, spettekaka, meatballs and cinnamon buns.', ['falafel_mo', 'spettekaka', 'kottbullar', 'kanelbulle', 'newnordic_se'])
city('oslo', '峡湾之城：三文鱼、奶油鱼汤、帝王蟹、棕奶酪和肉桂卷。', 'Salmon, fish soup, king crab, brunost and cinnamon buns.', ['laks', 'fiskesuppe', 'kingcrab', 'brunost', 'skillingsbolle', 'newnordic_se'])
city('bergen', '雨城卑尔根：鱼市、奶油鱼汤、三文鱼和肉桂卷。', 'Fish market, fish soup, salmon and cinnamon buns.', ['fisketorget', 'fiskesuppe', 'laks', 'skillingsbolle', 'kingcrab'])
city('stavanger', '石油之都：奶油鱼汤、三文鱼、帝王蟹和新北欧料理。', 'Fish soup, salmon, king crab and New Nordic.', ['fiskesuppe', 'laks', 'kingcrab', 'newnordic_se'])
city('trondheim', '特隆赫姆：肉丸汤、三文鱼、肉桂卷和新北欧料理。', 'Sodd, salmon, cinnamon buns and New Nordic.', ['sodd', 'laks', 'skillingsbolle', 'newnordic_se'])
city('warszawa', '华沙：饺子、酸黑麦汤、炸猪排和甜甜圈。', 'Pierogi, żurek, schabowy and pączki.', ['pierogi', 'zurek', 'schabowy', 'bigos', 'paczki'])
city('krakow', '古都克拉科夫：饺子、法棍披萨、面包圈和猎人炖菜。', 'Pierogi, zapiekanka, obwarzanek and bigos.', ['pierogi', 'zapiekanka', 'obwarzanek', 'zurek', 'bigos', 'schabowy'])
city('gdansk', '格但斯克：饺子、波罗的海鱼、酸黑麦汤和金箔酒。', 'Pierogi, Baltic fish, żurek and Goldwasser.', ['pierogi', 'fish_pl', 'zurek', 'goldwasser'])
city('torun', '托伦：姜饼、饺子、酸黑麦汤和炸猪排。', 'Gingerbread, pierogi, żurek and schabowy.', ['pierniki', 'pierogi', 'zurek', 'schabowy'])
city('lublin', '卢布林：洋葱饼、饺子和酸黑麦汤。', 'Cebularz, pierogi and żurek.', ['cebularz', 'pierogi', 'zurek', 'schabowy'])
city('wroclaw', '弗罗茨瓦夫：饺子、酸黑麦汤、炸猪排和法棍披萨。', 'Pierogi, żurek, schabowy and zapiekanka.', ['pierogi', 'zurek', 'schabowy', 'zapiekanka'])
city('lodz', '罗兹：饺子、甜甜圈、炸猪排和老工厂里的新馆子。', 'Pierogi, pączki, schabowy and factory-hall dining.', ['pierogi', 'paczki', 'schabowy', 'zapiekanka'])
city('poznan', '波兹南：圣马丁牛角包、饺子、酸黑麦汤和炸猪排。', 'Rogal, pierogi, żurek and schabowy.', ['rogal', 'gzik', 'pierogi', 'zurek', 'schabowy'])
city('athina', '卫城脚下：烤肉串、茄子千层、希腊沙拉、烤章鱼和蜂蜜球。', 'Souvlaki, moussaka, Greek salad, grilled octopus and loukoumades.', ['souvlaki', 'moussaka', 'horiatiki', 'grilledfish_gr', 'loukoumades', 'freddo'])
city('chania', '哈尼亚：大麦干面包沙拉、克里特奶酪饼、烤羊肉和拉基。', 'Dakos, kalitsounia, lamb and tsikoudia.', ['cretan', 'raki_gr', 'souvlaki', 'grilledfish_gr'])
city('heraklion', '伊拉克利翁：克里特小菜、蜗牛、烤肉串和拉基。', 'Cretan meze, snails, souvlaki and raki.', ['cretan', 'raki_gr', 'souvlaki', 'loukoumades'])
city('rhodes', '罗得岛：古城小酒馆、烤章鱼、希腊沙拉和烤肉串。', 'Old Town tavernas, octopus, Greek salad and souvlaki.', ['grilledfish_gr', 'horiatiki', 'souvlaki', 'moussaka'])
city('santorini', '圣托里尼：黄豌豆泥、番茄饼、海鲜和火山葡萄酒。', 'Fava, tomato fritters, seafood and Assyrtiko.', ['santorini_fava', 'grilledfish_gr', 'horiatiki'])
city('mykonos', '米科诺斯：港口烤章鱼、龙虾意面、希腊沙拉和烤肉串。', 'Octopus, lobster pasta, Greek salad and souvlaki.', ['mykonos_sea', 'horiatiki', 'souvlaki'])
city('nafplio', '纳夫普利奥：老城小酒馆、烤肉串、茄子千层和希腊沙拉。', 'Old-town tavernas, souvlaki, moussaka and Greek salad.', ['souvlaki', 'moussaka', 'horiatiki', 'grilledfish_gr'])
city('corfu', '科孚：香料炖肉面、白酒蒜醋牛排和金桔。', 'Pastitsada, sofrito and kumquat.', ['corfu_pastitsada', 'grilledfish_gr', 'moussaka'])
city('bodrum', '博德鲁姆：海鲜开胃菜、烤鱼、烤肉和土耳其甜点。', 'Seafood meze, grilled fish, kebab and baklava.', ['bodrum_meze', 'kebap', 'baklava'])
city('rovinj', '罗维尼：伊斯特拉松露面、海鲜和烤肉肠。', 'Istrian truffle pasta, seafood and ćevapi.', ['istria_truffle', 'oysters_hr', 'cevapi'])
city('thessaloniki', '塞萨洛尼基：奶油酥、烤肉串、小菜配茴香酒。', 'Bougatsa, souvlaki and meze with ouzo.', ['bougatsa', 'souvlaki', 'meze_gr', 'horiatiki'])
city('zagreb', '萨格勒布：奶酪面卷、烤肉肠、布雷克酥饼和墨鱼汁烩饭。', 'Štrukli, ćevapi, burek and black risotto.', ['strukli', 'cevapi', 'burek', 'crnirizot', 'pasticada'])
city('split', '戴克里先宫边的海港：铁钟焖烤、墨鱼汁烩饭、达尔马提亚炖牛肉。', 'Peka, black risotto, pašticada and ćevapi.', ['peka', 'crnirizot', 'pasticada', 'cevapi', 'burek'])
city('pula', '普拉：伊斯特拉松露面、海鲜和烤肉肠。', 'Istrian truffle pasta, seafood and ćevapi.', ['istria_truffle', 'oysters_hr', 'cevapi'])
city('zadar', '扎达尔：达尔马提亚海鲜、铁钟焖烤、樱桃酒和墨鱼饭。', 'Seafood, peka, maraschino and black risotto.', ['zadar_fish', 'peka', 'maraschino', 'crnirizot'])
city('dubrovnik', '古城墙内外：斯通生蚝、墨鱼汁烩饭、铁钟焖烤。', 'Ston oysters, black risotto and peka.', ['oysters_hr', 'crnirizot', 'peka', 'pasticada', 'cevapi'])
city('helsinki', '赫尔辛基：三文鱼奶油汤、驯鹿肉、卡累利阿米派和肉桂卷。', 'Salmon soup, reindeer, Karelian pies and korvapuusti.', ['lohikeitto', 'poro', 'karjalan', 'korvapuusti', 'newnordic_fi'])
city('turku', '芬兰古都图尔库：三文鱼汤、卡累利阿米派、肉桂卷和河边小馆。', 'Salmon soup, Karelian pies and riverside pubs.', ['lohikeitto', 'karjalan', 'korvapuusti', 'sauna_fi'])
city('tampere', '坦佩雷：黑血肠、三文鱼汤、肉桂卷和精酿。', 'Mustamakkara, salmon soup, buns and craft beer.', ['mustamakkara', 'lohikeitto', 'korvapuusti', 'sauna_fi'])
city('istanbul', '横跨欧亚：烤肉、开胃小菜配茴香酒、果仁蜜饼、土耳其早餐和鱼肉面包。', 'Kebap, meze & rakı, baklava, Turkish breakfast and fish sandwiches.', ['kebap', 'meze', 'baklava', 'kahvalti', 'balikekmek', 'lahmacun', 'turkcoffee'])
city('izmir', '爱琴海边的伊兹密尔：油酥饼、香肠三明治、酿青口和开胃菜。', 'Boyoz, kumru, stuffed mussels and meze.', ['boyoz', 'kumru', 'midye', 'meze', 'kebap'])
city('antalya', '地中海边的安塔利亚：白豆沙拉配烤肉丸、烤肉、开胃菜和果仁蜜饼。', 'Piyaz with köfte, kebap, meze and baklava.', ['piyaz', 'kebap', 'meze', 'baklava'])
city('ljubljana', '卢布尔雅那：卷饼、卡尼奥拉香肠、核桃卷和布莱德奶油蛋糕。', 'Štruklji, Carniolan sausage, potica and kremšnita.', ['struklji_si', 'kranjska', 'potica', 'kremsnita', 'burek'])
city('bratislava', '多瑙河畔的布拉迪斯拉发：羊奶酪土豆疙瘩、酸菜汤、啤酒馆和葡萄酒。', 'Bryndzové halušky, kapustnica, beer halls and wine.', ['halusky', 'kapustnica', 'gulas_cz', 'balticbeer'])
city('riga', '里加：灰豌豆配培根、黑麦面包、黑香脂酒和中央市场。', 'Grey peas, rye bread, Black Balsam and the Central Market.', ['greypeas', 'rye_lv', 'blackbalsam', 'balticbeer'])
city('vilnius', '维尔纽斯：齐柏林土豆饺、粉红冷汤、馅饼和啤酒小吃。', 'Cepelinai, pink soup, kibinai and beer snacks.', ['cepelinai', 'saltibarsciai', 'kibinai', 'balticbeer'])
city('sofia', '索非亚：奶酪酥饼、保加利亚沙拉、烤肉肠和酸奶。', 'Banitsa, shopska salad, kebapche and yoghurt.', ['banitsa', 'shopska', 'kebapche', 'meze'])
city('varna', '瓦尔纳：黑海炸小鱼、贻贝、保加利亚沙拉和烤肉。', 'Black Sea sprats, mussels, shopska and grill.', ['black_sea', 'shopska', 'kebapche'])
city('bucuresti', '小巴黎布加勒斯特：卷心菜卷、烤肉肠、酸汤和奶酪甜甜圈。', 'Sarmale, mici, ciorbă and papanași.', ['sarmale', 'mici', 'ciorba', 'papanasi'])
city('cluj', '特兰西瓦尼亚首府：卷心菜卷、烤肉肠、酸汤和奶酪甜甜圈。', 'Sarmale, mici, ciorbă and papanași.', ['sarmale', 'mici', 'ciorba', 'papanasi'])
city('brasov', '布拉索夫：卷心菜卷、烤肉肠、酸汤和奶酪甜甜圈。', 'Sarmale, mici, ciorbă and papanași.', ['sarmale', 'mici', 'ciorba', 'papanasi'])
city('sibiu', '锡比乌：撒克逊老城的卷心菜卷、酸汤和奶酪甜甜圈。', 'Sarmale, ciorbă and papanași in the Saxon old town.', ['sarmale', 'ciorba', 'papanasi', 'mici'])
city('plovdiv', '古城普罗夫迪夫：奶酪酥饼、保加利亚沙拉和烤肉。', 'Banitsa, shopska salad and grill.', ['banitsa', 'shopska', 'kebapche'])
city('kaunas', '考纳斯：齐柏林土豆饺、粉红冷汤和啤酒小吃。', 'Cepelinai, pink soup and beer snacks.', ['cepelinai', 'saltibarsciai', 'kibinai', 'balticbeer'])
city('klaipeda', '克莱佩达：海边熏鱼、齐柏林土豆饺和粉红冷汤。', 'Smoked fish, cepelinai and pink soup.', ['smoked_fish_lt', 'cepelinai', 'saltibarsciai', 'balticbeer'])
city('skopje', '斯科普里：焗白豆、红椒酱、烤肉肠和老巴扎甜点。', 'Tavče gravče, ajvar, kebapi and bazaar sweets.', ['tavce', 'ajvar', 'cevapi', 'baklava'])
city('ohrid', '奥赫里德湖畔：湖鳟鱼、焗白豆和红椒酱。', 'Ohrid trout, tavče gravče and ajvar.', ['ohridtrout', 'tavce', 'ajvar'])
city('tbilisi', '第比利斯：汤包、奶酪饼、葡萄藤烤肉和陶罐葡萄酒。', 'Khinkali, khachapuri, mtsvadi and qvevri wine.', ['khinkali', 'khachapuri', 'mtsvadi', 'georgianwine'])
city('batumi', '黑海边的巴统：阿扎尔奶酪船、汤包和海鲜。', 'Adjarian khachapuri, khinkali and Black Sea fish.', ['khachapuri', 'khinkali', 'georgianwine'])
city('yerevan', '埃里温：炭烤肉、菜叶卷、薄饼和亚拉腊白兰地。', 'Khorovats, tolma, lavash and Ararat brandy.', ['khorovats', 'tolma', 'armenianbrandy', 'gata'])
city('chisinau', '基希讷乌：馅饼、玉米糊、酸鸡汤和葡萄酒。', 'Plăcinte, mămăligă, zeamă and wine.', ['placinte', 'mamaliga', 'moldovanwine', 'sarmale'])
city('novisad', '诺维萨德：多瑙河鱼汤、烤肉肠、大肉饼和果子白兰地。', 'Fish paprikash, ćevapi, pljeskavica and rakija.', ['fishpaprikas', 'cevapi', 'pljeskavica', 'rakija'])
city('nis', '尼什：塞尔维亚烤肉之都，大肉饼、烤肉肠和酥饼。', 'Serbia’s grill capital: pljeskavica, ćevapi and burek.', ['pljeskavica', 'cevapi', 'burek', 'rakija'])
city('maribor', '马里博尔：施塔杰斯卡葡萄酒、卡尼奥拉香肠和烤肉肠。', 'Štajerska wine, Carniolan sausage and ćevapi.', ['struklji_maribor', 'kranjska', 'cevapi'])
city('kosice', '科希策：羊奶酪土豆疙瘩、酸菜汤和啤酒馆。', 'Bryndzové halušky, kapustnica and beer halls.', ['halusky', 'kapustnica', 'balticbeer'])
city('mostar', '莫斯塔尔：古桥边的烤肉、鳟鱼、卷饼和波黑咖啡。', 'Grill and trout by the Old Bridge, burek and coffee.', ['mostar_grill', 'pita_ba', 'bosniancoffee'])
city('budva', '布德瓦：亚得里亚海鲜、墨鱼汁烩饭和涅古什火腿。', 'Adriatic seafood, black risotto and Njeguši ham.', ['kotor_fish', 'njeguski', 'cevapi'])
city('nicosia', '尼科西亚：开胃菜宴、哈罗米和炭烤肉串。', 'Meze, halloumi and souvla.', ['meze_cy', 'halloumi', 'souvla'])
city('sarajevo', '东西方交汇的萨拉热窝：烤肉肠、卷饼、贝伊汤和波黑咖啡。', 'Ćevapi, burek, begova čorba and Bosnian coffee.', ['cevapi', 'pita_ba', 'begova', 'bosniancoffee'])
city('kotor', '科托尔湾：海鲜、墨鱼汁烩饭和涅古什火腿。', 'Bay seafood, black risotto and Njeguši ham.', ['kotor_fish', 'njeguski', 'cevapi'])
city('tirana', '地拉那：酸奶焗羊肉、酥饼、烤肉丸和果子白兰地。', 'Tavë kosi, byrek, qofte and raki.', ['tavekosi', 'byrek', 'qofte'])
city('shkoder', '斯库台：湖鲤鱼、酸奶焗羊肉和酥饼。', 'Lake carp, tavë kosi and byrek.', ['krap', 'tavekosi', 'byrek', 'qofte'])
city('pristina', '普里什蒂纳：千层薄饼、烤肉肠、酥饼和满城的玛奇朵。', 'Flija, qebapa, byrek and macchiato everywhere.', ['flija', 'qebapa', 'byrek', 'macchiato_xk'])
city('limassol', '利马索尔：开胃菜宴、哈罗米、炭烤肉串和海鲜。', 'Meze, halloumi, souvla and seafood.', ['meze_cy', 'halloumi', 'souvla'])
city('paphos', '帕福斯：开胃菜宴、哈罗米、炭烤肉串和海鲜。', 'Meze, halloumi, souvla and seafood.', ['meze_cy', 'halloumi', 'souvla'])
city('tallinn', '塔林：黑麦面包配鳀鱼、中世纪酒馆、新北欧料理和肉桂面包。', 'Sprat sandwiches, medieval taverns, New Nordic and kringel.', ['kiluleib', 'medieval', 'newnordic_ee', 'kringel'])
city('tartu', '大学城塔尔图：爱沙尼亚菜、黑麦面包和肉桂面包。', 'Estonian cooking, rye bread and kringel.', ['kiluleib', 'kringel', 'newnordic_ee'])
city('luxembourg', '卢森堡：烟熏猪颈配蚕豆、面疙瘩和摩泽尔起泡酒。', 'Judd mat Gaardebounen, kniddelen and Moselle crémant.', ['judd', 'kniddelen', 'cremant'])
city('reykjavik', '雷克雅未克：羊肉汤、热狗、龙虾汤、北极鱼和 Skyr 酸奶。', 'Lamb soup, hot dogs, lobster soup, Icelandic fish and skyr.', ['lambsoup', 'hotdog_is', 'lobstersoup', 'fish_is', 'skyr'])
city('beograd', '贝尔格莱德：烤肉肠、大肉饼、炸肉卷、卷心菜卷、布雷克和拉基亚。', 'Ćevapi, pljeskavica, Karađorđeva, sarma, burek and rakija.', ['cevapi', 'pljeskavica', 'karadjordjeva', 'sarma', 'burek', 'rakija'])
city('valletta', '马耳他：酥饼、炖兔肉、夹饼、鲯鳅鱼和本地拼盘。', 'Pastizzi, rabbit stew, ftira, lampuki and a Maltese platter.', ['pastizzi', 'fenek', 'ftira', 'lampuki', 'maltaplatter', 'kinnie'])
city('london', '伦敦：炸鱼薯条、周日烤肉、下午茶、英式肉派、咖喱和美食酒馆。', 'Fish & chips, Sunday roast, afternoon tea, pies, curry and gastropubs.', ['fishchips', 'sundayroast', 'afternoontea', 'pie', 'curry_uk', 'gastropub', 'fullenglish'])
city('edinburgh', '爱丁堡：羊杂布丁、苏格兰威士忌、炸鱼薯条和全套早餐。', 'Haggis, Scotch whisky, fish & chips and a full breakfast.', ['haggis', 'whisky', 'fishchips', 'fullenglish', 'gastropub'])
city('dundee', '邓迪：福弗尔馅饼、橘子酱的故乡、威士忌和炸鱼薯条。', 'Bridies, marmalade, whisky and fish & chips.', ['bridie', 'whisky', 'fishchips', 'gastropub'])
city('inverness', '因弗内斯：高地羊杂布丁、威士忌、三文鱼和海鲜。', 'Haggis, whisky, salmon and seafood.', ['haggis', 'whisky', 'fishchips', 'gastropub'])
city('aberdeen', '阿伯丁：黄油面包、烟熏鳕鱼汤、威士忌和海鲜。', 'Butteries, Cullen skink, whisky and seafood.', ['butteries', 'whisky', 'fishchips', 'gastropub'])
city('manchester', '曼彻斯特：咖喱一条街、周日烤肉、肉派和酒馆。', 'Curry, Sunday roast, pies and pubs.', ['curry_uk', 'sundayroast', 'pie', 'gastropub', 'fishchips'])
city('bristol', '布里斯托：苹果酒、精酿、周日烤肉和街头美食。', 'Cider, craft beer, Sunday roast and street food.', ['cider_uk', 'sundayroast', 'gastropub', 'pie'])
city('belfast', '贝尔法斯特：阿尔斯特早餐、黑啤、炸鱼薯条和酒馆菜。', 'Ulster fry, stout, fish & chips and pub food.', ['ulsterfry', 'guinness', 'fishchips', 'gastropub'])
city('brighton', '布莱顿：海滨炸鱼薯条、素食小馆和酒馆。', 'Seafront fish and chips, vegan cafés and pubs.', ['fishchips', 'gastropub', 'sundayroast', 'fullenglish'])
city('york', '约克：茶室下午茶、约克郡布丁和老酒馆。', 'Tea rooms, Yorkshire pudding and old pubs.', ['tearoom', 'yorkpud', 'gastropub', 'fishchips'])
city('canterbury', '坎特伯雷：老酒馆、周日烤肉和奶油茶。', 'Old pubs, Sunday roast and cream tea.', ['gastropub', 'sundayroast', 'creamtea', 'fishchips'])
city('portsmouth', '朴茨茅斯：海边炸鱼薯条、酒馆和周日烤肉。', 'Seaside fish & chips, pubs and Sunday roast.', ['fishchips', 'gastropub', 'sundayroast', 'curry_uk'])
city('chester', '切斯特：都铎老街的酒馆、茶室和周日烤肉。', 'Tudor-street pubs, tea rooms and Sunday roast.', ['gastropub', 'tearoom', 'sundayroast', 'fishchips'])
city('durham', '达勒姆：大教堂旁的酒馆、周日烤肉和茶室。', 'Pubs, Sunday roast and tea rooms by the cathedral.', ['gastropub', 'sundayroast', 'tearoom', 'fishchips'])
city('cardiff', '加的夫：威尔士羊肉汤、焗奶酪、威尔士小饼和酒馆。', 'Cawl, rarebit, Welsh cakes and pubs.', ['cawl', 'welsh', 'welshcakes', 'gastropub'])
city('leeds', '利兹：约克郡布丁、周日烤肉、英式咖喱和酒馆。', 'Yorkshire pudding, Sunday roast, curry and pubs.', ['yorkpud', 'curry_uk', 'gastropub', 'fishchips'])
city('sheffield', '谢菲尔德：周日烤肉、约克郡布丁、英式咖喱和酒馆。', 'Sunday roast, Yorkshire pudding, curry and pubs.', ['yorkpud', 'gastropub', 'curry_uk', 'fishchips'])
city('nottingham', '诺丁汉：酒馆、周日烤肉、英式咖喱和全套早餐。', 'Pubs, Sunday roast, curry and a full breakfast.', ['gastropub', 'curry_uk', 'fishchips', 'fullenglish'])
city('norwich', '诺里奇：老酒馆、炸鱼薯条、茶室和全套早餐。', 'Old pubs, fish & chips, tea rooms and breakfast.', ['gastropub', 'fishchips', 'tearoom', 'fullenglish'])
city('swansea', '斯旺西：鸟蛤紫菜早餐、威尔士小饼和酒馆。', 'Cockles and laverbread, Welsh cakes and pubs.', ['cockles', 'welshcakes', 'gastropub', 'fishchips'])
city('newcastle', '纽卡斯尔：扁面包、炸鱼薯条、周日烤肉和酒馆。', 'Stotties, fish and chips, Sunday roast and pubs.', ['stottie', 'fishchips', 'sundayroast', 'gastropub'])
city('dublin', '都柏林：健力士、爱尔兰炖菜、生蚝和海鲜浓汤、全套早餐。', 'Guinness, Irish stew, oysters & chowder and a full Irish.', ['guinness', 'irishstew', 'oysters_ie', 'fullirish', 'fishchips'])
city('glasgow', '格拉斯哥：羊杂布丁、威士忌、咖喱（这里有"咖喱之都"之称）和酒馆。', 'Haggis, whisky, curry and pubs.', ['haggis', 'whisky', 'curry_uk', 'fishchips', 'gastropub'])
city('birmingham', '伯明翰：巴尔蒂咖喱的发源地，还有酒馆和周日烤肉。', 'Home of the balti, plus pubs and Sunday roast.', ['balti', 'curry_uk', 'sundayroast', 'gastropub', 'fishchips'])
city('liverpool', '利物浦：Scouse 炖菜、炸鱼薯条和老酒馆。', 'Scouse, fish & chips and old pubs.', ['scouse', 'fishchips', 'sundayroast', 'gastropub', 'fullenglish'])
city('bath', '巴斯：莎莉露恩面包、奶油茶和古镇酒馆。', 'Sally Lunn buns, cream tea and old pubs.', ['sallylunn', 'creamtea', 'sundayroast', 'gastropub', 'pie'])
city('exeter', '埃克塞特：德文奶油茶、周日烤肉和老酒馆。', 'Devon cream tea, Sunday roast and old pubs.', ['creamtea', 'sundayroast', 'gastropub', 'fishchips'])
city('plymouth', '普利茅斯：康沃尔馅饼、炸鱼薯条和港口酒馆。', 'Cornish pasties, fish & chips and harbour pubs.', ['pasty', 'fishchips', 'gastropub', 'creamtea'])
city('southampton', '南安普顿：周日烤肉、酒馆和炸鱼薯条。', 'Sunday roast, pubs and fish & chips.', ['sundayroast', 'gastropub', 'fishchips', 'curry_uk'])
city('leicester', '莱斯特：金色一英里的印度菜、酒馆和猪肉派。', 'Golden Mile Indian food, pubs and pies.', ['golden_mile', 'gastropub', 'pie', 'fishchips'])
city('oxford', '牛津：学院城的老酒馆、周日烤肉和下午茶。', 'Historic pubs, Sunday roast and afternoon tea.', ['gastropub', 'sundayroast', 'afternoontea', 'pie', 'fullenglish'])
city('cambridge', '剑桥：河边酒馆、下午茶和周日烤肉。', 'Riverside pubs, afternoon tea and Sunday roast.', ['gastropub', 'afternoontea', 'sundayroast', 'fishchips', 'fullenglish'])
city('cork', '科克：英国市场、海鲜浓汤、本地黑啤和全套早餐。', 'English Market, chowder, local stout and a full Irish.', ['englishmarket', 'oysters_ie', 'guinness', 'fullirish', 'irishstew'])
city('limerick', '利默里克：爱尔兰炖菜、黑啤、全套早餐和酒馆。', 'Irish stew, stout, full Irish and pubs.', ['irishstew', 'guinness', 'fullirish', 'gastropub'])
city('galway', '戈尔韦：生蚝和海鲜浓汤、酒馆音乐和炖菜。', 'Oysters & chowder, pub music and stew.', ['oysters_ie', 'guinness', 'irishstew', 'fishchips', 'fullirish'])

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
