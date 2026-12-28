# Google review topics (lower-case English) -> Chinese dish names. None = food word we skip.
TRANS = {
 # German / Austrian
 'pork knuckle': '烤猪肘', 'pork knuckles': '烤猪肘', 'schweinshaxe': '烤猪肘', 'haxe': '烤猪肘', 'schnitzel': '炸肉排', 'wiener schnitzel': '维也纳炸小牛排',
 'jägerschnitzel': '猎人炸肉排', 'jaegerschnitzel': '猎人炸肉排', 'cordon bleu': '芝士火腿肉排', 'sauerbraten': '醋焖牛肉 Sauerbraten', 'rhenish sauerbraten': '莱茵醋焖牛肉',
 'goulash': '匈牙利炖牛肉', 'goulash soup': '匈牙利牛肉汤', 'currywurst': '咖喱香肠', 'bratwurst': '烤香肠', 'sausage': '香肠', 'sausages': '香肠',
 'potato pancakes': '土豆饼 Reibekuchen', 'reibekuchen': '土豆饼 Reibekuchen', 'potato fritters': '土豆饼', 'himmel un ääd': '苹果土豆泥配血肠',
 'halve hahn': '黑麦面包配奶酪 Halve Hahn', 'mettbrötchen': '生猪肉面包 Mett', 'minced pork roll': '生猪肉面包 Mett', 'mett': '生猪肉 Mett', 'flammkuchen': '火焰薄饼',
 'spätzle': '德式面疙瘩', 'käsespätzle': '奶酪面疙瘩', 'cheese spaetzle': '奶酪面疙瘩', 'roulade': '牛肉卷', 'beef roulade': '牛肉卷', 'rinderroulade': '牛肉卷',
 'kaiserschmarrn': '皇帝煎饼', 'tafelspitz': '清炖牛肉', 'apple strudel': '苹果卷', 'strudel': '苹果卷', 'pork belly': '五花肉', 'roast pork': '烤猪肉',
 'kölsch': 'Kölsch 啤酒', 'kolsch': 'Kölsch 啤酒', 'altbier': 'Altbier 啤酒', 'beer': '啤酒', 'craft beer': '精酿啤酒', 'pils': '皮尔森啤酒', 'wheat beer': '小麦啤酒',
 'blood sausage': '血肠', 'black pudding': '血肠', 'sauerkraut': '酸菜', 'red cabbage': '紫甘蓝', 'dumplings': '饺子 / 丸子', 'potato salad': '土豆沙拉', 'fried potatoes': '煎土豆',
 'pork schnitzel': '炸猪排', 'veal schnitzel': '炸小牛排', 'pork roast': '烤猪肉', 'roast duck': '烤鸭', 'duck': '鸭肉', 'goose': '烤鹅', 'venison': '鹿肉', 'wild boar': '野猪肉',
 'onion rostbraten': '洋葱烤牛排', 'rostbraten': '烤牛排', 'pfefferpotthast': '胡椒炖牛肉', 'grünkohl': '羽衣甘蓝炖', 'kale': '羽衣甘蓝', 'pumpernickel': '黑麦面包',
 'westphalian ham': '威斯特法伦火腿', 'pickert': '土豆煎饼 Pickert', 'asparagus': '白芦笋', 'white asparagus': '白芦笋', 'mussels': '青口贝', 'herring': '鲱鱼',
 # Chinese
 'dim sum': '点心', 'dumpling': '饺子', 'xiao long bao': '小笼包', 'xiaolongbao': '小笼包', 'soup dumplings': '小笼包', 'bao': '包子', 'baos': '包子', 'bao buns': '刈包',
 'peking duck': '北京烤鸭', 'hot pot': '火锅', 'hotpot': '火锅', 'mapo tofu': '麻婆豆腐', 'dan dan noodles': '担担面', 'kung pao chicken': '宫保鸡丁', 'fried rice': '炒饭',
 'hand-pulled noodles': '手拉面', 'noodles': '面条', 'noodle soup': '汤面', 'wonton': '馄饨', 'wontons': '馄饨', 'wonton soup': '馄饨汤', 'spring rolls': '春卷', 'spring roll': '春卷',
 'crispy duck': '香酥鸭', 'char siu': '叉烧', 'roast pork belly': '烧肉', 'sweet and sour': '糖醋', 'sichuan': '川菜', 'spicy chicken': '辣子鸡', 'lamb skewers': '羊肉串',
 'laghman': '新疆拌面 Laghman', 'lagman': '新疆拌面 Laghman', 'big plate chicken': '大盘鸡', 'jiaozi': '饺子', 'bubble tea': '珍珠奶茶', 'egg tarts': '蛋挞', 'egg tart': '蛋挞',
 'pineapple buns': '菠萝包', 'boiled fish': '水煮鱼', 'twice-cooked pork': '回锅肉', 'eggplant': '茄子', 'beef noodle soup': '牛肉面', 'rice noodles': '米粉', 'guobaorou': '锅包肉',
 # Japanese / Korean / SE Asian
 'ramen': '拉面', 'tonkotsu ramen': '豚骨拉面', 'tonkotsu': '豚骨拉面', 'miso ramen': '味噌拉面', 'shoyu ramen': '酱油拉面', 'tantanmen': '担担面', 'gyoza': '煎饺', 'karaage': '唐扬炸鸡',
 'sushi': '寿司', 'nigiri': '握寿司', 'maki': '寿司卷', 'sashimi': '刺身', 'tempura': '天妇罗', 'udon': '乌冬面', 'soba': '荞麦面', 'donburi': '盖饭', 'katsu': '炸猪排',
 'tonkatsu': '炸猪排', 'katsu curry': '咖喱猪排', 'takoyaki': '章鱼烧', 'okonomiyaki': '大阪烧', 'edamame': '毛豆', 'matcha': '抹茶', 'matcha latte': '抹茶拿铁', 'mochi': '麻薯',
 'poke bowl': '波奇饭', 'poke': '波奇饭', 'bowls': '饭碗', 'omakase': 'Omakase', 'omakase menu': 'Omakase 套餐', 'wagyu': '和牛', 'eel': '鳗鱼', 'eel rice': '鳗鱼饭', 'chirashi': '散寿司',
 'bibimbap': '石锅拌饭', 'korean fried chicken': '韩式炸鸡', 'fried chicken': '炸鸡', 'bulgogi': '烤牛肉 Bulgogi', 'kimchi': '泡菜', 'korean bbq': '韩式烤肉', 'bbq': '烤肉',
 'tteokbokki': '辣炒年糕', 'japchae': '杂菜', 'kimbap': '紫菜包饭', 'corn dog': '韩式热狗', 'corn dogs': '韩式热狗', 'hotdog': '韩式热狗', 'hot dog': '热狗', 'banchan': '小菜',
 'pho': '越南河粉 Pho', 'banh mi': '越南法棍 Bánh mì', 'bánh mì': '越南法棍 Bánh mì', 'bun bo': '牛肉米粉', 'summer rolls': '越南春卷', 'pad thai': '泰式炒河粉', 'green curry': '泰式绿咖喱',
 'red curry': '红咖喱', 'curry': '咖喱', 'tom yum': '冬阴功', 'tom kha gai': '椰汁鸡汤', 'massaman curry': '马沙文咖喱', 'papaya salad': '青木瓜沙拉', 'laksa': '叻沙', 'satay': '沙爹',
 'rice paper rolls': '越南春卷', 'duck curry': '鸭肉咖喱', 'crispy duck': '香酥鸭', 'fish sauce': None,
 # Western / world
 'pizza': '披萨', 'neapolitan pizza': '那不勒斯披萨', 'margherita': '玛格丽特披萨', 'pasta': '意面', 'carbonara': '卡邦尼意面', 'truffle pasta': '松露意面', 'lasagna': '千层面',
 'risotto': '烩饭', 'gnocchi': '土豆团子 Gnocchi', 'tiramisu': '提拉米苏', 'burrata': '布拉塔奶酪', 'carpaccio': '生牛肉片', 'vitello tonnato': '金枪鱼酱小牛肉', 'antipasti': '前菜拼盘',
 'burger': '汉堡', 'burgers': '汉堡', 'cheeseburger': '芝士汉堡', 'smash burger': '压扁汉堡', 'fries': '薯条', 'sweet potato fries': '红薯条', 'truffle fries': '松露薯条', 'onion rings': '洋葱圈',
 'steak': '牛排', 'ribs': '肋排', 'spare ribs': '猪肋排', 'tacos': '塔可', 'burrito': '墨西哥卷', 'nachos': '玉米片', 'ceviche': '酸橘汁腌鱼', 'falafel': '炸鹰嘴豆丸 Falafel',
 'hummus': '鹰嘴豆泥', 'shawarma': '沙威玛', 'kebab': '烤肉', 'doner': '旋转烤肉 Döner', 'döner': '旋转烤肉 Döner', 'mezze': '中东拼盘 Mezze', 'halloumi': '哈罗米芝士', 'baklava': '果仁蜜饼',
 'shakshuka': '番茄炖蛋 Shakshuka', 'mansaf': '约旦羊肉饭', 'butter chicken': '黄油鸡', 'chicken tikka masala': '咖喱鸡 Tikka Masala', 'tikka masala': 'Tikka Masala 咖喱', 'naan': '印度烤饼',
 'cheese naan': '芝士烤饼', 'garlic naan': '蒜香烤饼', 'biryani': '香料饭 Biryani', 'samosa': '咖喱角', 'mango lassi': '芒果拉西', 'lassi': '拉西', 'palak paneer': '菠菜奶酪', 'dal': '豆汤',
 'tapas': 'Tapas', 'paella': '西班牙海鲜饭', 'croquettes': '可乐饼', 'patatas bravas': '辣味土豆', 'churros': '吉事果', 'oysters': '生蚝', 'tartare': '鞑靼生牛肉', 'steak tartare': '鞑靼生牛肉',
 'beef tartare': '鞑靼生牛肉', 'lobster': '龙虾', 'fish': '鱼', 'seafood': '海鲜', 'scallops': '扇贝', 'octopus': '章鱼', 'calamari': '炸鱿鱼', 'tuna': '金枪鱼', 'salmon': '三文鱼',
 'lamb': '羊肉', 'lamb chops': '羊排', 'entrecôte': '肋眼牛排', 'entrecote': '肋眼牛排', 'foie gras': '鹅肝', 'goose liver': '鹅肝', 'creme brulee': '焦糖布丁', 'crème brûlée': '焦糖布丁',
 'chocolate mousse': '巧克力慕斯', 'soufflé': '舒芙蕾', 'souffle': '舒芙蕾', 'cheese platter': '奶酪拼盘', 'bread': '面包', 'sourdough': '酸种面包', 'tasting menu': '品鉴套餐',
 'surprise menu': '惊喜套餐', 'wine pairing': None, 'amuse-bouche': None, 'menu': None, 'dessert': '甜点', 'desserts': '甜点', 'soup': '汤', 'salad': '沙拉', 'salads': '沙拉',
 'khinkali': '格鲁吉亚饺子', 'khachapuri': '格鲁吉亚奶酪饼', 'pierogi': '波兰饺子', 'pelmeni': '俄式饺子', 'borscht': '罗宋汤', 'gyros': '希腊烤肉 Gyros', 'souvlaki': '希腊烤串', 'moussaka': '茄子千层',
 'injera': '埃塞俄比亚薄饼', 'manti': '土耳其饺子', 'lahmacun': '土耳其薄饼', 'pide': '土耳其船形饼', 'adana kebab': '阿达纳烤串', 'ćevapčići': '巴尔干烤肉卷', 'cevapcici': '巴尔干烤肉卷',
 # cafe / bakery / dessert
 'coffee': '咖啡', 'cappuccino': '卡布奇诺', 'flat white': 'Flat White', 'latte': '拿铁', 'espresso': '意式浓缩', 'filter coffee': '手冲', 'pour over': '手冲', 'cold brew': '冷萃', 'chai latte': '印度奶茶',
 'cortado': 'Cortado', 'latte art': None, 'cake': '蛋糕', 'cakes': '蛋糕', 'cheesecake': '芝士蛋糕', 'carrot cake': '胡萝卜蛋糕', 'banana bread': '香蕉面包', 'croissant': '可颂', 'croissants': '可颂',
 'pistachio croissant': '开心果可颂', 'cinnamon roll': '肉桂卷', 'cinnamon rolls': '肉桂卷', 'cinnamon buns': '肉桂卷', 'franzbrötchen': '肉桂面包 Franzbrötchen', 'pastries': '酥皮点心', 'pastry': '酥皮点心',
 'tarte': '挞', 'tarts': '挞', 'macarons': '马卡龙', 'brownie': '布朗尼', 'brownies': '布朗尼', 'cookies': '曲奇', 'waffles': '华夫饼', 'pancakes': '松饼', 'french toast': '法式吐司',
 'eggs benedict': '班尼迪克蛋', 'avocado toast': '牛油果吐司', 'avocado bread': '牛油果面包', 'scrambled eggs': '炒蛋', 'breakfast': '早餐', 'brunch': '早午餐', 'bagel': '贝果', 'bagels': '贝果',
 'ice cream': '冰淇淋', 'gelato': '意式冰淇淋', 'sorbet': '雪葩', 'spaghetti ice cream': '意面冰淇淋', 'chocolate': '巧克力', 'pralines': '夹心巧克力', 'hot chocolate': '热巧克力',
 'apple pie': '苹果派', 'black forest cake': '黑森林蛋糕', 'pretzel': '碱水结', 'pretzels': '碱水结', 'sandwich': '三明治', 'sandwiches': '三明治', 'bread rolls': '小面包', 'baked goods': '烘焙点心',
 'sourdough bread': '酸种面包', 'quiche': '法式咸派', 'granola': '格兰诺拉麦片', 'acai bowl': '巴西莓碗', 'matcha tiramisu': '抹茶提拉米苏',
 # bar / drinks
 'cocktails': '鸡尾酒', 'cocktail': '鸡尾酒', 'signature cocktails': '招牌鸡尾酒', 'negroni': 'Negroni', 'gin': '金酒', 'gin tonic': '金汤力', 'whisky': '威士忌', 'whiskey': '威士忌', 'rum': '朗姆酒',
 'wine': '葡萄酒', 'wines': '葡萄酒', 'natural wine': '自然酒', 'riesling': '雷司令', 'sparkling wine': '起泡酒', 'champagne': '香槟', 'aperol spritz': 'Aperol Spritz', 'spritz': 'Spritz',
 'mojito': '莫吉托', 'old fashioned': 'Old Fashioned', 'espresso martini': '浓缩咖啡马天尼', 'margarita': '玛格丽特', 'pisco sour': 'Pisco Sour', 'sake': '清酒', 'mezcal': '梅斯卡尔',
 'belgian beers': '比利时啤酒', 'belgian beer': '比利时啤酒', 'ipa': 'IPA 精酿', 'cider': '苹果酒', 'lemonade': '柠檬水', 'homemade lemonade': '自制柠檬水', 'iced tea': '冰茶',
}
WARN = {
 'cash only': '只收现金', 'only cash': '只收现金', 'cash payment': '只收现金', 'rude staff': '服务态度有差评', 'rude waiter': '服务态度有差评', 'unfriendly staff': '服务态度有差评',
 'unfriendly waiter': '服务态度有差评', 'rude waitress': '服务态度有差评', 'unfriendly service': '服务态度有差评', 'wait time': '高峰要等位', 'long wait': '高峰要等位', 'waiting time': '高峰要等位',
 'queue': '常要排队', 'line': '常要排队', 'reservation': '建议提前订位', 'reservations': '建议提前订位', 'booking': '建议提前订位', 'table reservation': '建议提前订位',
 'expensive': '价格偏高', 'pricey': '价格偏高', 'prices': None, 'volume': '比较吵', 'noise level': '比较吵', 'loud music': '比较吵', 'cramped': '座位较挤', 'small portions': '份量偏小',
}
KIND = {
 'brewpub': '自酿啤酒屋', 'german restaurant': '德国菜', 'bavarian restaurant': '巴伐利亚菜', 'beer hall': '啤酒馆', 'brewery': '啤酒厂', 'austrian restaurant': '奥地利菜', 'restaurant': '餐厅',
 'chinese restaurant': '中餐', 'cantonese restaurant': '粤菜', 'sichuan restaurant': '川菜', 'hot pot restaurant': '火锅', 'dim sum restaurant': '点心', 'dumpling restaurant': '饺子馆',
 'taiwanese restaurant': '台湾菜', 'uyghur cuisine restaurant': '新疆菜', 'noodle shop': '面馆', 'asian restaurant': '亚洲菜', 'pan-asian restaurant': '泛亚洲菜', 'vegan restaurant': '纯素餐厅',
 'vegetarian restaurant': '素食餐厅', 'japanese restaurant': '日料', 'ramen restaurant': '拉面', 'sushi restaurant': '寿司', 'izakaya restaurant': '居酒屋', 'korean restaurant': '韩餐',
 'korean barbecue restaurant': '韩式烤肉', 'vietnamese restaurant': '越南菜', 'thai restaurant': '泰国菜', 'indonesian restaurant': '印尼菜', 'filipino restaurant': '菲律宾菜',
 'italian restaurant': '意大利菜', 'pizza restaurant': '披萨', 'neapolitan restaurant': '那不勒斯菜', 'hamburger restaurant': '汉堡', 'american restaurant': '美式', 'steak house': '牛排馆',
 'mexican restaurant': '墨西哥菜', 'spanish restaurant': '西班牙菜', 'tapas restaurant': 'Tapas', 'tapas bar': 'Tapas', 'greek restaurant': '希腊菜', 'turkish restaurant': '土耳其菜',
 'lebanese restaurant': '黎巴嫩菜', 'syrian restaurant': '叙利亚菜', 'middle eastern restaurant': '中东菜', 'mediterranean restaurant': '地中海菜', 'israeli restaurant': '以色列菜',
 'persian restaurant': '伊朗菜', 'afghan restaurant': '阿富汗菜', 'indian restaurant': '印度菜', 'north indian restaurant': '北印度菜', 'pakistani restaurant': '巴基斯坦菜', 'nepalese restaurant': '尼泊尔菜',
 'sri lankan restaurant': '斯里兰卡菜', 'ethiopian restaurant': '埃塞俄比亚菜', 'georgian restaurant': '格鲁吉亚菜', 'french restaurant': '法国菜', 'bistro': '小酒馆 Bistro', 'brasserie': '法式 Brasserie',
 'fine dining restaurant': 'Fine Dining', 'seafood restaurant': '海鲜', 'fish restaurant': '鱼餐厅', 'portuguese restaurant': '葡萄牙菜', 'peruvian restaurant': '秘鲁菜', 'falafel restaurant': 'Falafel',
 'kebab shop': '烤肉店', 'doner kebab restaurant': 'Döner', 'fusion restaurant': '融合菜', 'modern european restaurant': '现代欧陆菜', 'european restaurant': '欧陆菜', 'international restaurant': '国际菜',
 'cafe': '咖啡馆', 'coffee shop': '咖啡店', 'coffee roasters': '咖啡烘焙', 'coffee store': '咖啡店', 'espresso bar': '意式咖啡吧', 'bakery': '面包房', 'pastry shop': '甜点店', 'patisserie': '法式甜点',
 'cake shop': '蛋糕店', 'dessert shop': '甜品店', 'dessert restaurant': '甜品店', 'ice cream shop': '冰淇淋店', 'breakfast restaurant': '早餐', 'brunch restaurant': '早午餐', 'chocolate shop': '巧克力店',
 'tea house': '茶馆', 'bubble tea store': '奶茶店', 'confectionery': '糖果甜点', 'bagel shop': '贝果店', 'sandwich shop': '三明治店',
 'bar': '酒吧', 'cocktail bar': '鸡尾酒吧', 'wine bar': '葡萄酒吧', 'pub': '酒馆', 'irish pub': '爱尔兰酒馆', 'beer garden': '啤酒花园', 'craft beer bar': '精酿酒吧', 'lounge': 'Lounge', 'beer bar': '啤酒吧',
 'gastropub': '餐酒馆', 'bar & grill': '餐吧',
 # Michelin cuisine labels (German)
 'moderne küche': '现代料理', 'modern': '现代料理', 'kreativ': '创意料理', 'französisch-modern': '现代法餐', 'französisch-klassisch': '经典法餐', 'französisch': '法国菜', 'französisch-zeitgemäß': '现代法餐',
 'klassische küche': '经典料理', 'international': '国际料理', 'italienisch': '意大利菜', 'japanisch': '日料', 'asiatisch': '亚洲料理', 'mediterran': '地中海菜', 'österreichisch': '奥地利菜',
 'regional': '地方菜', 'saisonal': '时令料理', 'marktküche': '市场料理', 'traditionelle küche': '传统料理', 'fisch und meeresfrüchte': '海鲜', 'fusion': '融合菜',
}
WARN_EN = {'只收现金': 'Cash only', '服务态度有差评': 'Some complaints about service', '高峰要等位': 'Expect a wait at peak times', '常要排队': 'Often a queue',
 '建议提前订位': 'Book ahead', '价格偏高': 'On the pricey side', '比较吵': 'Can be loud', '座位较挤': 'Tight seating', '份量偏小': 'Small portions'}
KIND_EN = {v: k.title() for k, v in KIND.items() if not any(ch in k for ch in 'äöüß')}
KIND_EN.update({'现代料理': 'Modern cuisine', '创意料理': 'Creative', '现代法餐': 'Modern French', '经典法餐': 'Classic French', '法国菜': 'French', '经典料理': 'Classic cuisine',
 '国际料理': 'International', '意大利菜': 'Italian', '日料': 'Japanese', '亚洲料理': 'Asian', '地中海菜': 'Mediterranean', '奥地利菜': 'Austrian', '地方菜': 'Regional',
 '时令料理': 'Seasonal', '市场料理': 'Market cuisine', '传统料理': 'Traditional', '海鲜': 'Seafood', '融合菜': 'Fusion'})
LEVEL_EN = {None: None, '米其林三星 2026': 'MICHELIN 3 Stars 2026', '米其林二星 2026': 'MICHELIN 2 Stars 2026', '米其林一星 2026': 'MICHELIN 1 Star 2026', '米其林必比登 2026': 'MICHELIN Bib Gourmand 2026', '米其林推荐 2026': 'MICHELIN Selected 2026'}

TRANS.update({
 'wine pairing': None, 'kaiserschmarren': '皇帝煎饼', 'pistachio ice cream': '开心果冰淇淋', 'snails': '焗蜗牛', 'samsa': '新疆烤包子', 'plov': '手抓饭', 'waffle': '华夫饼',
 'fish soup': '鱼汤', 'affogato': '阿芙佳朵', 'nigiris': '握寿司', 'carrot salad': '胡萝卜沙拉', 'austrian fried chicken': '奥地利炸鸡', 'vegan ice cream': '纯素冰淇淋',
 'homemade ice cream': '自制冰淇淋', 'volcano roll': '火山寿司卷', 'chocolates': '巧克力', 'petit four': '小甜点', '3-course menu': '三道菜套餐', '4-course menu': '四道菜套餐',
 '5-course menu': '五道菜套餐', '6-course menu': '六道菜套餐', '12-course menu': '12 道菜套餐', 'vegetarian menu': '素食套餐', 'vegan menu': '纯素套餐', 'delirium tremens': 'Delirium 比利时啤酒',
 'non-alcoholic pairing': None, 'fancy cocktails': '创意鸡尾酒', 'beers on tap': '生啤', 'craft beer selection': '精酿啤酒', 'non-alcoholic cocktails': '无酒精鸡尾酒',
 'specialty coffee': '精品咖啡', 'wine selection': None, 'wine list': None, 'mezze bar': '中东拼盘 Mezze', 'creamy ice cream': '冰淇淋', 'kölsch': 'Kölsch 啤酒',
 'halve hahn': '黑麦面包配奶酪 Halve Hahn', 'flönz': '科隆血肠 Flönz', 'flonz': '科隆血肠 Flönz', 'rievkooche': '土豆饼 Rievkooche', 'tatar': '鞑靼生牛肉', 'lamb shank': '羊腿',
 'duck breast': '鸭胸', 'beef cheeks': '牛脸肉', 'veal': '小牛肉', 'dumpling soup': '饺子汤', 'potato soup': '土豆汤', 'pea soup': '豌豆汤', 'lentil soup': '扁豆汤',
 'baozi': '包子', 'gua bao': '刈包', 'ramen bowl': '拉面', 'sushi rolls': '寿司卷', 'inside out rolls': '寿司卷', 'crispy chicken': '脆皮鸡', 'chicken wings': '鸡翅',
 'beef tartare': '鞑靼生牛肉', 'pizza margherita': '玛格丽特披萨', 'pinsa': '罗马披萨 Pinsa', 'focaccia': '佛卡夏', 'panna cotta': '意式奶冻', 'cannoli': '西西里奶酪卷',
 'pastel de nata': '葡式蛋挞', 'pasteis de nata': '葡式蛋挞', 'danish pastries': '丹麦酥', 'cardamom buns': '豆蔻卷', 'cardamom bun': '豆蔻卷', 'cheesecake': '芝士蛋糕',
 'pumpkin soup': '南瓜汤', 'onion soup': '洋葱汤', 'veal cheeks': '小牛脸', 'sole': '比目鱼', 'turbot': '多宝鱼', 'langoustine': '海螯虾', 'caviar': '鱼子酱', 'pigeon': '乳鸽',
})
DRINK = {'葡萄酒', '啤酒', '鸡尾酒', '金酒', '威士忌', '朗姆酒', '香槟', '起泡酒', '雷司令', '自然酒', 'Spritz', 'Aperol Spritz', '生啤', '精酿啤酒', '无酒精鸡尾酒', '创意鸡尾酒'}
TRANS.update({'pork chop': '猪排', 'malatang': '麻辣烫', 'simply biang biang': 'Biangbiang 面', 'biang biang noodles': 'Biangbiang 面', 'pan-fried potatoes': '煎土豆', 'helles': '淡色啤酒 Helles',
 'homemade noodles': '手工面', 'table grill': '桌边烤肉', 'chicken bao': '鸡肉包', 'curly fries': '螺旋薯条', 'hunter sauce': '猎人酱肉排', 'honey duck': '蜜汁鸭', 'vegetarian pho': '素河粉',
 'squid': '鱿鱼', 'cucumber salad': '黄瓜沙拉', 'augustiner beer': '奥古斯丁啤酒', 'marinated meat': '腌制烤肉', 'deep-fried burgers': '炸汉堡', 'charcoal grill': '炭烤',
 'build your own ramen': '自选配料拉面', 'live grill': '现烤', 'buffet': None, 'all-you-can-eat': None})
WARN.update({'cash-only': '只收现金', 'reservation recommended': '建议提前订位', 'spice level': None})
KIND.update({'snack bar': '小吃', 'asian fusion restaurant': '亚洲融合菜', 'buffet restaurant': '自助餐', 'gastropub': '德式酒馆', 'syrian restaurant': '叙利亚菜', 'hamburger restaurant': '汉堡'})
TRANS.update({'cheese schnitzel': '芝士炸肉排', 'kohlrabi schnitzel': '大头菜炸排', 'vegan schnitzel': '纯素炸肉排', 'poutine': '肉汁奶酪薯条', 'sushi platter': '寿司拼盘', 'lemonades': '自制柠檬水',
 'vegetarian options': None, 'vegan option': None, 'vegan options': None})

KIND_EN.update({v: k.title() for k, v in KIND.items() if v not in KIND_EN and not any(ch in k for ch in 'äöüß')})
TRANS.update({'schweinshaxe': '烤猪肘', 'himmel un ääd': '苹果土豆泥配血肠 Himmel un Ääd', 'minced pork roll': '生猪肉面包 Mett'})
WARN.update({'volume': '比较吵'})
TRANS.update({'doner kebab': '旋转烤肉 Döner', 'momos': '尼泊尔饺子 Momo', 'grill platter': '烤肉拼盘', 'cupcakes': '纸杯蛋糕', 'tartlets': '小挞', 'bacon burger': '培根汉堡',
 'empanadas': '阿根廷馅饼', 'rump steak': '西冷牛排', 'manakish': '黎巴嫩薄饼 Manakish', 'porridge': '燕麦粥', 'broasted chicken': '压力炸鸡', 'fruit salad': '水果沙拉', 'mandu': '韩式饺子',
 'herrencreme': '朗姆奶油布丁 Herrencreme', 'mashed potatoes': '土豆泥', 'curries': '咖喱', 'jjamppong': '韩式海鲜辣汤面', 'menemen': '土耳其炒蛋', 'beef fillet': '牛里脊',
 'eggdrop sandwich': 'Eggdrop 鸡蛋三明治', 'töttchen': '明斯特炖小牛肉 Töttchen', 'pizza rolls': '披萨卷', 'bingsu': '韩式刨冰', 'garlic fries': '蒜香薯条', 'veggie burger': '素汉堡',
 'vegan sushi': '纯素寿司', 'baguettes': '法棍', 'house-brewed beer': '自酿啤酒', 'mead': '蜂蜜酒', 'beer tasting': '啤酒品鉴', 'country bread': '乡村面包', 'dips': None, 'aioli': None,
 'conveyor belt sushi': '回转寿司', 'super burger': None, 'tasting': None})
TRANS.update({'brisket': '烟熏牛胸肉', 'iskender kebab': '土耳其酸奶烤肉 İskender', 'burek': '巴尔干肉馅酥饼 Burek', 'beef döner': '牛肉 Döner', 'vegan doner': '纯素 Döner', 'pulled pork': '手撕猪肉',
 'dapanji': '大盘鸡', 'dürüm': '土耳其卷饼 Dürüm', 'burritos': '墨西哥卷', 'donuts': '甜甜圈', 'beef broth': '牛骨汤', 'pulled beef': '手撕牛肉', 'handmade noodles': '手工面', 'baked baozi': '烤包子',
 'fufu': '西非富富', 'coleslaw': '卷心菜沙拉', 'kunafa': '库纳法甜点', 'vegan pizza': '纯素披萨', 'adana': '阿达纳烤串', 'authentic ramen': '拉面', 'homemade bread': '自制面包',
 'biang biang noodles with chicken and tofu': 'Biangbiang 面', 'seafood boil': '海鲜大餐 Seafood Boil', 'fried noodles': '炒面', 'hot stone': '石板烤肉', 'applesauce': None, 'soups': '汤',
 'kerala food': '喀拉拉菜', 'south indian food': '南印度菜', 'uyghur food': '新疆菜', 'peruvian cuisine': '秘鲁菜', 'chinese food': None, 'turkish food': None})
KIND.update({'döner': 'Döner 烤肉', 'arab restaurant': '阿拉伯菜', 'authentic japanese restaurant': '日料', 'barbecue restaurant': '烧烤', 'conveyor belt sushi restaurant': '回转寿司',
 'fast food restaurant': '快餐', 'mandarin restaurant': '中餐', 'creperie': '可丽饼', 'eastern european restaurant': '东欧菜', 'pizza takeaway': '披萨外卖', 'soup restaurant': '汤品',
 'burrito restaurant': '墨西哥卷', 'coffee roastery': '咖啡烘焙', 'hookah bar': '水烟吧', 'chinese takeaway': '中餐外卖', 'polish restaurant': '波兰菜', 'sushi takeaway': '寿司外卖',
 'takeout restaurant': '外卖小店', 'tibetan restaurant': '藏餐', 'argentinian restaurant': '阿根廷菜', 'palestinian restaurant': '巴勒斯坦菜', 'shawarma restaurant': '沙威玛',
 'swabian restaurant': '施瓦本菜', 'sweets and dessert buffet': '甜品', 'egyptian restaurant': '埃及菜', 'eritrean restaurant': '厄立特里亚菜', 'fruit parlor': '水果甜品',
 'japanized western restaurant': '日式洋食', 'brazilian restaurant': '巴西菜', 'chinese noodle restaurant': '中式面馆', 'hunan restaurant': '湘菜', 'eclectic restaurant': '创意料理',
 'halal restaurant': '清真餐厅', 'modern indian restaurant': '现代印度菜', 'african restaurant': '非洲菜', 'sicilian restaurant': '西西里菜', 'fine dining': 'Fine Dining',
 'korean restaurant': '韩餐', 'chinese restaurant': '中餐'})
KIND_EN.update({v: k.title() for k, v in KIND.items() if v not in KIND_EN and not any(ch in k for ch in 'äöüß')})
KIND.update({'indian muslim restaurant': '印度清真菜', 'south indian restaurant': '南印度菜', 'yemeni restaurant': '也门菜', 'french steakhouse restaurant': '法式牛排馆',
 'uzbeki restaurant': '乌兹别克菜', 'açaí shop': '巴西莓碗 Açaí', 'chicken restaurant': '炸鸡 · 烤鸡', 'venezuelan restaurant': '委内瑞拉菜'})
KIND.update({'fine dining': '精致料理', 'franconian restaurant': '法兰克地区菜', 'tapas': '西班牙 Tapas', 'baden restaurant': '巴登菜', 'hong kong style fast food restaurant': '港式快餐', 'distillery': '酿酒坊 · 酒吧', 'live music venue': '现场音乐酒吧', 'falafel': '中东 Falafel'})
KIND_EN.update({v: k.title() for k, v in KIND.items() if v not in KIND_EN and not any(ch in k for ch in 'äöüß')})
# more countries (IT/ES/NL/BE/CH/AT)
KIND.update({'roman restaurant': '罗马菜', 'tuscan restaurant': '托斯卡纳菜', 'venetian restaurant': '威尼斯菜', 'basque restaurant': '巴斯克菜', 'catalan restaurant': '加泰罗尼亚菜',
 'andalusian restaurant': '安达卢西亚菜', 'dutch restaurant': '荷兰菜', 'belgian restaurant': '比利时菜', 'swiss restaurant': '瑞士菜', 'pancake restaurant': '荷兰松饼',
 'fondue restaurant': '奶酪火锅', 'gelato shop': '意式冰淇淋', 'paella restaurant': '海鲜饭', 'galician restaurant': '加利西亚菜', 'piedmontese restaurant': '皮埃蒙特菜',
 'emilian restaurant': '艾米利亚菜', 'lombard restaurant': '伦巴第菜', 'surinamese restaurant': '苏里南菜', 'haute french restaurant': '高级法餐', 'heuriger': '新酒酒馆 Heuriger',
 'coffee house': '咖啡馆', 'wine cellar': '酒窖', 'fish & chips restaurant': '炸鱼薯条', 'chophouse restaurant': '牛排馆', 'oyster bar restaurant': '生蚝吧',
 'raclette restaurant': '烤奶酪 Raclette', 'tyrolean restaurant': '蒂罗尔菜', 'viennese restaurant': '维也纳菜', 'styrian restaurant': '施蒂利亚菜', 'enoteca': '意式酒馆 Enoteca',
 'trattoria': '意式小馆 Trattoria', 'osteria': '意式小馆 Osteria', 'delicatessen': '熟食店', 'ligurian restaurant': '利古里亚菜', 'sardinian restaurant': '撒丁岛菜',
 'apulian restaurant': '普利亚菜', 'calabrian restaurant': '卡拉布里亚菜', 'asturian restaurant': '阿斯图里亚斯菜', 'valencian restaurant': '瓦伦西亚菜', 'castilian restaurant': '卡斯蒂利亚菜',
 'canarian restaurant': '加那利菜', 'flemish restaurant': '佛兰德菜', 'friterie': '薯条店', 'fry shop': '薯条店', 'brown cafe': '荷兰棕色咖啡馆', 'eetcafe': '荷兰小馆 Eetcafé',
 'herring stand': '鲱鱼摊', 'piadineria': '意式卷饼 Piadina', 'focacceria': '佛卡夏', 'pasta shop': '手工意面', 'churreria': '吉事果', 'cider bar': '苹果酒吧', 'bodega': '小酒馆 Bodega',
 'pintxo bar': '巴斯克小吃 Pintxos', 'beisl': '维也纳小馆 Beisl', 'wine tavern': '葡萄酒馆', 'konditorei': '甜点店', 'neapolitan pizza restaurant': '那不勒斯披萨',
 'emilia-romagna restaurant': '艾米利亚菜', 'sicilian pastry shop': '西西里甜点', 'arepa restaurant': '委内瑞拉玉米饼'})
KIND_EN.update({v: k.title() for k, v in KIND.items() if v not in KIND_EN and not any(ch in k for ch in 'äöüß')})
# PT/CZ/HU/DK
KIND.update({'portuguese restaurant': '葡萄牙菜', 'czech restaurant': '捷克菜', 'hungarian restaurant': '匈牙利菜', 'danish restaurant': '丹麦菜', 'scandinavian restaurant': '北欧菜',
 'nordic restaurant': '北欧菜', 'tasca': '葡式小馆 Tasca', 'marisqueira': '葡式海鲜馆', 'churrasqueira': '葡式烤鸡 · 烤肉', 'pastelaria': '葡式甜点店', 'bohemian restaurant': '波希米亚菜',
 'pub': '酒馆', 'csárda': '匈牙利乡村小馆 Csárda', 'smørrebrød restaurant': '丹麦开放三明治', 'new nordic restaurant': '新北欧料理', 'brazilian restaurant': '巴西菜',
 'mozambican restaurant': '莫桑比克菜', 'goan restaurant': '果阿菜', 'georgian restaurant': '格鲁吉亚菜', 'ukrainian restaurant': '乌克兰菜'})
KIND_EN.update({v: k.title() for k, v in KIND.items() if v not in KIND_EN and not any(ch in k for ch in 'äöüß')})
# GB/IE
KIND.update({'british restaurant': '英国菜', 'modern british restaurant': '现代英国菜', 'gastropub': '美食酒馆 Gastropub', 'fish and chips takeaway': '炸鱼薯条',
 'fish & chips restaurant': '炸鱼薯条', 'irish restaurant': '爱尔兰菜', 'irish pub': '爱尔兰酒馆', 'scottish restaurant': '苏格兰菜', 'english restaurant': '英格兰菜',
 'tea house': '茶室', 'pie shop': '英式肉派', 'caribbean restaurant': '加勒比菜'})
KIND_EN.update({v: k.title() for k, v in KIND.items() if v not in KIND_EN and not any(ch in k for ch in 'äöüß')})
# EE/LU/IS/RS
KIND.update({'maltese restaurant': '马耳他菜', 'pastizzeria': '马耳他酥饼店 Pastizzeria'})
KIND.update({'estonian restaurant': '爱沙尼亚菜', 'luxembourgish restaurant': '卢森堡菜', 'icelandic restaurant': '冰岛菜', 'serbian restaurant': '塞尔维亚菜',
 'kafana': '塞尔维亚小酒馆 Kafana', 'hot dog stand': '热狗摊'})
KIND_EN.update({v: k.title() for k, v in KIND.items() if v not in KIND_EN and not any(ch in k for ch in 'äöüß')})
# HR/FI/TR/SI
KIND.update({'croatian restaurant': '克罗地亚菜', 'dalmatian restaurant': '达尔马提亚菜', 'konoba': '达尔马提亚小酒馆 Konoba', 'balkan restaurant': '巴尔干菜',
 'finnish restaurant': '芬兰菜', 'turkish restaurant': '土耳其菜', 'kebab shop': '土耳其烤肉', 'meyhane': '土耳其酒馆 Meyhane', 'lokanta': '土耳其家常馆 Lokanta',
 'anatolian restaurant': '安纳托利亚菜', 'ottoman restaurant': '奥斯曼宫廷菜', 'turkish breakfast restaurant': '土耳其早餐', 'pide restaurant': '土耳其船饼 Pide',
 'slovenian restaurant': '斯洛文尼亚菜', 'gostilna': '斯洛文尼亚小馆 Gostilna', 'istrian restaurant': '伊斯特拉菜'})
KIND_EN.update({v: k.title() for k, v in KIND.items() if v not in KIND_EN and not any(ch in k for ch in 'äöüß')})
# SK/LV/LT/BG/RO
KIND.update({'slovak restaurant': '斯洛伐克菜', 'latvian restaurant': '拉脱维亚菜', 'lithuanian restaurant': '立陶宛菜', 'bulgarian restaurant': '保加利亚菜',
 'romanian restaurant': '罗马尼亚菜', 'mehana': '保加利亚小酒馆 Mehana', 'eastern european restaurant': '东欧菜', 'georgian restaurant': '格鲁吉亚菜'})
KIND_EN.update({v: k.title() for k, v in KIND.items() if v not in KIND_EN and not any(ch in k for ch in 'äöüß')})
# MK/GE/AM/MD
KIND.update({'macedonian restaurant': '北马其顿菜', 'georgian restaurant': '格鲁吉亚菜', 'armenian restaurant': '亚美尼亚菜', 'moldovan restaurant': '摩尔多瓦菜', 'caucasian restaurant': '高加索菜'})
KIND_EN.update({v: k.title() for k, v in KIND.items() if v not in KIND_EN and not any(ch in k for ch in 'äöüß')})
KIND.update({'kosovar restaurant': '科索沃菜'})
# BA/ME/AL/CY
KIND.update({'bosnian restaurant': '波黑菜', 'montenegrin restaurant': '黑山菜', 'albanian restaurant': '阿尔巴尼亚菜', 'cypriot restaurant': '塞浦路斯菜',
 'cevabdzinica': '烤肉肠店 Ćevabdžinica', 'aščinica': '波黑家常馆 Aščinica'})
KIND_EN.update({v: k.title() for k, v in KIND.items() if v not in KIND_EN and not any(ch in k for ch in 'äöüß')})
# SE/NO/PL/GR
KIND.update({'swedish restaurant': '瑞典菜', 'norwegian restaurant': '挪威菜', 'polish restaurant': '波兰菜', 'greek restaurant': '希腊菜', 'taverna': '希腊小酒馆 Taverna',
 'pierogi restaurant': '波兰饺子 Pierogi', 'milk bar': '波兰牛奶吧', 'ouzeri': '希腊茴香酒馆 Ouzeri', 'souvlaki restaurant': '希腊烤肉串 Souvlaki', 'gyro restaurant': '希腊烤肉 Gyros',
 'cretan restaurant': '克里特菜', 'husmanskost restaurant': '瑞典家常菜', 'konditori': '瑞典甜点店'})
KIND_EN.update({v: k.title() for k, v in KIND.items() if v not in KIND_EN and not any(ch in k for ch in 'äöüß')})
