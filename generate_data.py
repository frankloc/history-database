import json

data = {
    "source": "二十四史",
    "note": "年号制度始于西汉武帝建元元年（前140年）。此前帝王无年号，以在位年数纪年。本表收录二十四史所载正统王朝年号、帝王在位时间及王朝起止时间。",
    "dynasties": [
        {
            "name": "西汉",
            "start_year": -206,
            "end_year": 8,
            "emperors": [
                {"name": "汉高祖刘邦", "reign_start": -206, "reign_end": -195, "era_names": [{"name": None, "start": -206, "end": -195}]},
                {"name": "汉惠帝刘盈", "reign_start": -195, "reign_end": -188, "era_names": [{"name": None, "start": -195, "end": -188}]},
                {"name": "前少帝刘恭", "reign_start": -188, "reign_end": -184, "era_names": [{"name": None, "start": -188, "end": -184}]},
                {"name": "后少帝刘弘", "reign_start": -184, "reign_end": -180, "era_names": [{"name": None, "start": -184, "end": -180}]},
                {"name": "汉文帝刘恒", "reign_start": -180, "reign_end": -157, "era_names": [{"name": "前元", "start": -179, "end": -164}, {"name": "后元", "start": -163, "end": -157}]},
                {"name": "汉景帝刘启", "reign_start": -157, "reign_end": -141, "era_names": [{"name": "前元", "start": -156, "end": -150}, {"name": "中元", "start": -149, "end": -144}, {"name": "后元", "start": -143, "end": -141}]},
                {"name": "汉武帝刘彻", "reign_start": -141, "reign_end": -87, "era_names": [{"name": "建元", "start": -140, "end": -135}, {"name": "元光", "start": -134, "end": -129}, {"name": "元朔", "start": -128, "end": -123}, {"name": "元狩", "start": -122, "end": -117}, {"name": "元鼎", "start": -116, "end": -111}, {"name": "元封", "start": -110, "end": -105}, {"name": "太初", "start": -104, "end": -101}, {"name": "天汉", "start": -100, "end": -97}, {"name": "太始", "start": -96, "end": -93}, {"name": "征和", "start": -92, "end": -89}, {"name": "后元", "start": -88, "end": -87}]},
                {"name": "汉昭帝刘弗陵", "reign_start": -87, "reign_end": -74, "era_names": [{"name": "始元", "start": -86, "end": -80}, {"name": "元凤", "start": -80, "end": -75}, {"name": "元平", "start": -74, "end": -74}]},
                {"name": "汉宣帝刘询", "reign_start": -74, "reign_end": -49, "era_names": [{"name": "本始", "start": -73, "end": -70}, {"name": "地节", "start": -69, "end": -66}, {"name": "元康", "start": -65, "end": -61}, {"name": "神爵", "start": -61, "end": -58}, {"name": "五凤", "start": -57, "end": -54}, {"name": "甘露", "start": -53, "end": -50}, {"name": "黄龙", "start": -49, "end": -49}]},
                {"name": "汉元帝刘奭", "reign_start": -49, "reign_end": -33, "era_names": [{"name": "初元", "start": -48, "end": -44}, {"name": "永光", "start": -43, "end": -39}, {"name": "建昭", "start": -38, "end": -34}, {"name": "竟宁", "start": -33, "end": -33}]},
                {"name": "汉成帝刘骜", "reign_start": -33, "reign_end": -7, "era_names": [{"name": "建始", "start": -32, "end": -28}, {"name": "河平", "start": -28, "end": -25}, {"name": "阳朔", "start": -24, "end": -21}, {"name": "鸿嘉", "start": -20, "end": -17}, {"name": "永始", "start": -16, "end": -13}, {"name": "元延", "start": -12, "end": -9}, {"name": "绥和", "start": -8, "end": -7}]},
                {"name": "汉哀帝刘欣", "reign_start": -7, "reign_end": -1, "era_names": [{"name": "建平", "start": -6, "end": -3}, {"name": "元寿", "start": -2, "end": -1}]},
                {"name": "汉平帝刘衎", "reign_start": -1, "reign_end": 5, "era_names": [{"name": "元始", "start": 1, "end": 5}]},
                {"name": "孺子婴刘婴", "reign_start": 6, "reign_end": 8, "era_names": [{"name": "居摄", "start": 6, "end": 8}, {"name": "初始", "start": 8, "end": 8}]}
            ]
        },
        {
            "name": "新",
            "start_year": 9,
            "end_year": 23,
            "emperors": [
                {"name": "王莽", "reign_start": 9, "reign_end": 23, "era_names": [{"name": "始建国", "start": 9, "end": 13}, {"name": "天凤", "start": 14, "end": 19}, {"name": "地皇", "start": 20, "end": 23}]}
            ]
        },
        {
            "name": "更始",
            "start_year": 23,
            "end_year": 25,
            "emperors": [
                {"name": "更始帝刘玄", "reign_start": 23, "reign_end": 25, "era_names": [{"name": "更始", "start": 23, "end": 25}]}
            ]
        },
        {
            "name": "东汉",
            "start_year": 25,
            "end_year": 220,
            "emperors": [
                {"name": "汉光武帝刘秀", "reign_start": 25, "reign_end": 57, "era_names": [{"name": "建武", "start": 25, "end": 56}, {"name": "建武中元", "start": 56, "end": 57}]},
                {"name": "汉明帝刘庄", "reign_start": 57, "reign_end": 75, "era_names": [{"name": "永平", "start": 58, "end": 75}]},
                {"name": "汉章帝刘炟", "reign_start": 75, "reign_end": 88, "era_names": [{"name": "建初", "start": 76, "end": 84}, {"name": "元和", "start": 84, "end": 87}, {"name": "章和", "start": 87, "end": 88}]},
                {"name": "汉和帝刘肇", "reign_start": 88, "reign_end": 105, "era_names": [{"name": "永元", "start": 89, "end": 105}, {"name": "元兴", "start": 105, "end": 105}]},
                {"name": "汉殇帝刘隆", "reign_start": 105, "reign_end": 106, "era_names": [{"name": "延平", "start": 106, "end": 106}]},
                {"name": "汉安帝刘祜", "reign_start": 106, "reign_end": 125, "era_names": [{"name": "永初", "start": 107, "end": 113}, {"name": "元初", "start": 114, "end": 120}, {"name": "永宁", "start": 120, "end": 121}, {"name": "建光", "start": 121, "end": 122}, {"name": "延光", "start": 122, "end": 125}]},
                {"name": "北乡侯刘懿", "reign_start": 125, "reign_end": 125, "era_names": [{"name": "延光", "start": 125, "end": 125}]},
                {"name": "汉顺帝刘保", "reign_start": 125, "reign_end": 144, "era_names": [{"name": "永建", "start": 126, "end": 132}, {"name": "阳嘉", "start": 132, "end": 135}, {"name": "永和", "start": 136, "end": 141}, {"name": "汉安", "start": 142, "end": 144}, {"name": "建康", "start": 144, "end": 144}]},
                {"name": "汉冲帝刘炳", "reign_start": 144, "reign_end": 145, "era_names": [{"name": "永熹", "start": 145, "end": 145}]},
                {"name": "汉质帝刘缵", "reign_start": 145, "reign_end": 146, "era_names": [{"name": "本初", "start": 146, "end": 146}]},
                {"name": "汉桓帝刘志", "reign_start": 146, "reign_end": 167, "era_names": [{"name": "建和", "start": 147, "end": 149}, {"name": "和平", "start": 150, "end": 150}, {"name": "元嘉", "start": 151, "end": 153}, {"name": "永兴", "start": 153, "end": 154}, {"name": "永寿", "start": 155, "end": 158}, {"name": "延熹", "start": 158, "end": 167}, {"name": "永康", "start": 167, "end": 167}]},
                {"name": "汉灵帝刘宏", "reign_start": 168, "reign_end": 189, "era_names": [{"name": "建宁", "start": 168, "end": 172}, {"name": "熹平", "start": 172, "end": 178}, {"name": "光和", "start": 178, "end": 184}, {"name": "中平", "start": 184, "end": 189}]},
                {"name": "汉少帝刘辩", "reign_start": 189, "reign_end": 189, "era_names": [{"name": "光熹", "start": 189, "end": 189}, {"name": "昭宁", "start": 189, "end": 189}]},
                {"name": "汉献帝刘协", "reign_start": 189, "reign_end": 220, "era_names": [{"name": "永汉", "start": 189, "end": 189}, {"name": "初平", "start": 190, "end": 193}, {"name": "兴平", "start": 194, "end": 195}, {"name": "建安", "start": 196, "end": 220}, {"name": "延康", "start": 220, "end": 220}]}
            ]
        },
        {
            "name": "魏",
            "start_year": 220,
            "end_year": 265,
            "emperors": [
                {"name": "魏文帝曹丕", "reign_start": 220, "reign_end": 226, "era_names": [{"name": "黄初", "start": 220, "end": 226}]},
                {"name": "魏明帝曹叡", "reign_start": 226, "reign_end": 239, "era_names": [{"name": "太和", "start": 227, "end": 233}, {"name": "青龙", "start": 233, "end": 237}, {"name": "景初", "start": 237, "end": 239}]},
                {"name": "魏齐王曹芳", "reign_start": 239, "reign_end": 254, "era_names": [{"name": "正始", "start": 240, "end": 249}, {"name": "嘉平", "start": 249, "end": 254}]},
                {"name": "魏高贵乡公曹髦", "reign_start": 254, "reign_end": 260, "era_names": [{"name": "正元", "start": 254, "end": 256}, {"name": "甘露", "start": 256, "end": 260}]},
                {"name": "魏元帝曹奂", "reign_start": 260, "reign_end": 265, "era_names": [{"name": "景元", "start": 260, "end": 264}, {"name": "咸熙", "start": 264, "end": 265}]}
            ]
        },
        {
            "name": "蜀汉",
            "start_year": 221,
            "end_year": 263,
            "emperors": [
                {"name": "汉昭烈帝刘备", "reign_start": 221, "reign_end": 223, "era_names": [{"name": "章武", "start": 221, "end": 223}]},
                {"name": "汉后主刘禅", "reign_start": 223, "reign_end": 263, "era_names": [{"name": "建兴", "start": 223, "end": 237}, {"name": "延熙", "start": 238, "end": 257}, {"name": "景耀", "start": 258, "end": 263}, {"name": "炎兴", "start": 263, "end": 263}]}
            ]
        },
        {
            "name": "吴",
            "start_year": 222,
            "end_year": 280,
            "emperors": [
                {"name": "吴大帝孙权", "reign_start": 222, "reign_end": 252, "era_names": [{"name": "黄武", "start": 222, "end": 229}, {"name": "黄龙", "start": 229, "end": 231}, {"name": "嘉禾", "start": 232, "end": 238}, {"name": "赤乌", "start": 238, "end": 251}, {"name": "太元", "start": 251, "end": 252}, {"name": "神凤", "start": 252, "end": 252}]},
                {"name": "吴会稽王孙亮", "reign_start": 252, "reign_end": 258, "era_names": [{"name": "建兴", "start": 252, "end": 253}, {"name": "五凤", "start": 254, "end": 256}, {"name": "太平", "start": 256, "end": 258}]},
                {"name": "吴景帝孙休", "reign_start": 258, "reign_end": 264, "era_names": [{"name": "永安", "start": 258, "end": 264}]},
                {"name": "吴乌程侯孙皓", "reign_start": 264, "reign_end": 280, "era_names": [{"name": "元兴", "start": 264, "end": 265}, {"name": "甘露", "start": 265, "end": 266}, {"name": "宝鼎", "start": 266, "end": 269}, {"name": "建衡", "start": 269, "end": 271}, {"name": "凤凰", "start": 272, "end": 274}, {"name": "天册", "start": 275, "end": 276}, {"name": "天玺", "start": 276, "end": 277}, {"name": "天纪", "start": 277, "end": 280}]}
            ]
        },
        {
            "name": "西晋",
            "start_year": 265,
            "end_year": 316,
            "emperors": [
                {"name": "晋武帝司马炎", "reign_start": 265, "reign_end": 290, "era_names": [{"name": "泰始", "start": 265, "end": 274}, {"name": "咸宁", "start": 275, "end": 280}, {"name": "太康", "start": 280, "end": 289}, {"name": "太熙", "start": 290, "end": 290}]},
                {"name": "晋惠帝司马衷", "reign_start": 290, "reign_end": 307, "era_names": [{"name": "永熙", "start": 290, "end": 291}, {"name": "永平", "start": 291, "end": 291}, {"name": "元康", "start": 291, "end": 299}, {"name": "永康", "start": 300, "end": 301}, {"name": "永宁", "start": 301, "end": 302}, {"name": "太安", "start": 302, "end": 303}, {"name": "永安", "start": 304, "end": 304}, {"name": "建武", "start": 304, "end": 304}, {"name": "永兴", "start": 304, "end": 306}, {"name": "光熙", "start": 306, "end": 307}]},
                {"name": "晋怀帝司马炽", "reign_start": 307, "reign_end": 313, "era_names": [{"name": "永嘉", "start": 307, "end": 313}]},
                {"name": "晋愍帝司马邺", "reign_start": 313, "reign_end": 316, "era_names": [{"name": "建兴", "start": 313, "end": 316}]}
            ]
        },
        {
            "name": "东晋",
            "start_year": 317,
            "end_year": 420,
            "emperors": [
                {"name": "晋元帝司马睿", "reign_start": 317, "reign_end": 323, "era_names": [{"name": "建武", "start": 317, "end": 318}, {"name": "大兴", "start": 318, "end": 321}, {"name": "永昌", "start": 322, "end": 323}]},
                {"name": "晋明帝司马绍", "reign_start": 323, "reign_end": 326, "era_names": [{"name": "太宁", "start": 323, "end": 326}]},
                {"name": "晋成帝司马衍", "reign_start": 326, "reign_end": 342, "era_names": [{"name": "咸和", "start": 326, "end": 334}, {"name": "咸康", "start": 335, "end": 342}]},
                {"name": "晋康帝司马岳", "reign_start": 342, "reign_end": 344, "era_names": [{"name": "建元", "start": 343, "end": 344}]},
                {"name": "晋穆帝司马聃", "reign_start": 344, "reign_end": 361, "era_names": [{"name": "永和", "start": 345, "end": 356}, {"name": "升平", "start": 357, "end": 361}]},
                {"name": "晋哀帝司马丕", "reign_start": 361, "reign_end": 365, "era_names": [{"name": "隆和", "start": 362, "end": 363}, {"name": "兴宁", "start": 363, "end": 365}]},
                {"name": "晋废帝司马奕", "reign_start": 365, "reign_end": 371, "era_names": [{"name": "太和", "start": 366, "end": 371}]},
                {"name": "晋简文帝司马昱", "reign_start": 371, "reign_end": 373, "era_names": [{"name": "咸安", "start": 371, "end": 373}]},
                {"name": "晋孝武帝司马曜", "reign_start": 373, "reign_end": 397, "era_names": [{"name": "宁康", "start": 373, "end": 375}, {"name": "太元", "start": 376, "end": 397}]},
                {"name": "晋安帝司马德宗", "reign_start": 397, "reign_end": 419, "era_names": [{"name": "隆安", "start": 397, "end": 401}, {"name": "元兴", "start": 402, "end": 404}, {"name": "义熙", "start": 405, "end": 419}]},
                {"name": "晋恭帝司马德文", "reign_start": 419, "reign_end": 420, "era_names": [{"name": "元熙", "start": 419, "end": 420}]}
            ]
        },
        {
            "name": "南朝宋",
            "start_year": 420,
            "end_year": 479,
            "emperors": [
                {"name": "宋武帝刘裕", "reign_start": 420, "reign_end": 422, "era_names": [{"name": "永初", "start": 420, "end": 422}]},
                {"name": "宋少帝刘义符", "reign_start": 422, "reign_end": 424, "era_names": [{"name": "景平", "start": 423, "end": 424}]},
                {"name": "宋文帝刘义隆", "reign_start": 424, "reign_end": 453, "era_names": [{"name": "元嘉", "start": 424, "end": 453}]},
                {"name": "宋孝武帝刘骏", "reign_start": 453, "reign_end": 464, "era_names": [{"name": "孝建", "start": 454, "end": 456}, {"name": "大明", "start": 457, "end": 464}]},
                {"name": "宋前废帝刘子业", "reign_start": 464, "reign_end": 465, "era_names": [{"name": "永光", "start": 465, "end": 465}, {"name": "景和", "start": 465, "end": 465}]},
                {"name": "宋明帝刘彧", "reign_start": 465, "reign_end": 472, "era_names": [{"name": "泰始", "start": 465, "end": 471}, {"name": "泰豫", "start": 472, "end": 472}]},
                {"name": "宋后废帝刘昱", "reign_start": 472, "reign_end": 477, "era_names": [{"name": "元徽", "start": 473, "end": 477}]},
                {"name": "宋顺帝刘准", "reign_start": 477, "reign_end": 479, "era_names": [{"name": "昇明", "start": 477, "end": 479}]}
            ]
        },
        {
            "name": "南朝齐",
            "start_year": 479,
            "end_year": 502,
            "emperors": [
                {"name": "齐高帝萧道成", "reign_start": 479, "reign_end": 482, "era_names": [{"name": "建元", "start": 479, "end": 482}]},
                {"name": "齐武帝萧赜", "reign_start": 482, "reign_end": 493, "era_names": [{"name": "永明", "start": 483, "end": 493}]},
                {"name": "齐鬱林王萧昭业", "reign_start": 493, "reign_end": 494, "era_names": [{"name": "隆昌", "start": 494, "end": 494}]},
                {"name": "齐海陵王萧昭文", "reign_start": 494, "reign_end": 494, "era_names": [{"name": "延兴", "start": 494, "end": 494}]},
                {"name": "齐明帝萧鸾", "reign_start": 494, "reign_end": 498, "era_names": [{"name": "建武", "start": 494, "end": 498}, {"name": "永泰", "start": 498, "end": 498}]},
                {"name": "齐东昏侯萧宝卷", "reign_start": 498, "reign_end": 501, "era_names": [{"name": "永元", "start": 499, "end": 501}]},
                {"name": "齐和帝萧宝融", "reign_start": 501, "reign_end": 502, "era_names": [{"name": "中兴", "start": 501, "end": 502}]}
            ]
        },
        {
            "name": "南朝梁",
            "start_year": 502,
            "end_year": 557,
            "emperors": [
                {"name": "梁武帝萧衍", "reign_start": 502, "reign_end": 549, "era_names": [{"name": "天监", "start": 502, "end": 519}, {"name": "普通", "start": 520, "end": 527}, {"name": "大通", "start": 527, "end": 529}, {"name": "中大通", "start": 529, "end": 534}, {"name": "大同", "start": 535, "end": 546}, {"name": "中大同", "start": 546, "end": 547}, {"name": "太清", "start": 547, "end": 549}]},
                {"name": "梁简文帝萧纲", "reign_start": 549, "reign_end": 551, "era_names": [{"name": "大宝", "start": 550, "end": 551}]},
                {"name": "梁豫章王萧栋", "reign_start": 551, "reign_end": 551, "era_names": [{"name": "天正", "start": 551, "end": 551}]},
                {"name": "梁武陵王萧纪", "reign_start": 552, "reign_end": 553, "era_names": [{"name": "天正", "start": 552, "end": 553}]},
                {"name": "梁元帝萧绎", "reign_start": 552, "reign_end": 555, "era_names": [{"name": "承圣", "start": 552, "end": 555}]},
                {"name": "梁敬帝萧方智", "reign_start": 555, "reign_end": 557, "era_names": [{"name": "绍泰", "start": 555, "end": 556}, {"name": "太平", "start": 556, "end": 557}]}
            ]
        },
        {
            "name": "南朝陈",
            "start_year": 557,
            "end_year": 589,
            "emperors": [
                {"name": "陈武帝陈霸先", "reign_start": 557, "reign_end": 559, "era_names": [{"name": "永定", "start": 557, "end": 559}]},
                {"name": "陈文帝陈蒨", "reign_start": 559, "reign_end": 566, "era_names": [{"name": "天嘉", "start": 560, "end": 566}, {"name": "天康", "start": 566, "end": 566}]},
                {"name": "陈废帝陈伯宗", "reign_start": 566, "reign_end": 568, "era_names": [{"name": "光大", "start": 567, "end": 568}]},
                {"name": "陈宣帝陈顼", "reign_start": 568, "reign_end": 582, "era_names": [{"name": "太建", "start": 569, "end": 582}]},
                {"name": "陈后主陈叔宝", "reign_start": 582, "reign_end": 589, "era_names": [{"name": "至德", "start": 583, "end": 587}, {"name": "祯明", "start": 587, "end": 589}]}
            ]
        },
        {
            "name": "北魏",
            "start_year": 386,
            "end_year": 534,
            "emperors": [
                {"name": "道武帝拓跋珪", "reign_start": 386, "reign_end": 409, "era_names": [{"name": "登国", "start": 386, "end": 396}, {"name": "皇始", "start": 396, "end": 398}, {"name": "天兴", "start": 398, "end": 404}, {"name": "天赐", "start": 404, "end": 409}]},
                {"name": "明元帝拓跋嗣", "reign_start": 409, "reign_end": 423, "era_names": [{"name": "永兴", "start": 409, "end": 413}, {"name": "神瑞", "start": 414, "end": 416}, {"name": "泰常", "start": 416, "end": 423}]},
                {"name": "太武帝拓跋焘", "reign_start": 423, "reign_end": 452, "era_names": [{"name": "始光", "start": 424, "end": 428}, {"name": "神䴥", "start": 428, "end": 431}, {"name": "延和", "start": 432, "end": 435}, {"name": "太延", "start": 435, "end": 440}, {"name": "太平真君", "start": 440, "end": 451}, {"name": "正平", "start": 451, "end": 452}]},
                {"name": "南安王拓跋余", "reign_start": 452, "reign_end": 452, "era_names": [{"name": "承平", "start": 452, "end": 452}]},
                {"name": "文成帝拓跋濬", "reign_start": 452, "reign_end": 465, "era_names": [{"name": "兴安", "start": 452, "end": 454}, {"name": "兴光", "start": 454, "end": 455}, {"name": "太安", "start": 455, "end": 459}, {"name": "和平", "start": 460, "end": 465}]},
                {"name": "献文帝拓跋弘", "reign_start": 465, "reign_end": 471, "era_names": [{"name": "天安", "start": 466, "end": 467}, {"name": "皇兴", "start": 467, "end": 471}]},
                {"name": "孝文帝元宏", "reign_start": 471, "reign_end": 499, "era_names": [{"name": "延兴", "start": 471, "end": 476}, {"name": "承明", "start": 476, "end": 476}, {"name": "太和", "start": 477, "end": 499}]},
                {"name": "宣武帝元恪", "reign_start": 499, "reign_end": 515, "era_names": [{"name": "景明", "start": 500, "end": 503}, {"name": "正始", "start": 504, "end": 508}, {"name": "永平", "start": 508, "end": 512}, {"name": "延昌", "start": 512, "end": 515}]},
                {"name": "孝明帝元诩", "reign_start": 515, "reign_end": 528, "era_names": [{"name": "熙平", "start": 516, "end": 518}, {"name": "神龟", "start": 518, "end": 520}, {"name": "正光", "start": 520, "end": 525}, {"name": "孝昌", "start": 525, "end": 527}, {"name": "武泰", "start": 528, "end": 528}]},
                {"name": "孝庄帝元子攸", "reign_start": 528, "reign_end": 530, "era_names": [{"name": "建义", "start": 528, "end": 528}, {"name": "永安", "start": 528, "end": 530}]},
                {"name": "长广王元晔", "reign_start": 530, "reign_end": 531, "era_names": [{"name": "建明", "start": 530, "end": 531}]},
                {"name": "节闵帝元恭", "reign_start": 531, "reign_end": 532, "era_names": [{"name": "普泰", "start": 531, "end": 531}]},
                {"name": "安定王元朗", "reign_start": 531, "reign_end": 532, "era_names": [{"name": "中兴", "start": 531, "end": 532}]},
                {"name": "孝武帝元修", "reign_start": 532, "reign_end": 534, "era_names": [{"name": "太昌", "start": 532, "end": 532}, {"name": "永兴", "start": 532, "end": 532}, {"name": "永熙", "start": 532, "end": 534}]}
            ]
        },
        {
            "name": "东魏",
            "start_year": 534,
            "end_year": 550,
            "emperors": [
                {"name": "孝静帝元善见", "reign_start": 534, "reign_end": 550, "era_names": [{"name": "天平", "start": 534, "end": 537}, {"name": "元象", "start": 538, "end": 539}, {"name": "兴和", "start": 539, "end": 542}, {"name": "武定", "start": 543, "end": 550}]}
            ]
        },
        {
            "name": "西魏",
            "start_year": 535,
            "end_year": 557,
            "emperors": [
                {"name": "文帝元宝炬", "reign_start": 535, "reign_end": 551, "era_names": [{"name": "大统", "start": 535, "end": 551}]},
                {"name": "废帝元钦", "reign_start": 551, "reign_end": 554, "era_names": [{"name": None, "start": 551, "end": 554}]},
                {"name": "恭帝拓跋廓", "reign_start": 554, "reign_end": 557, "era_names": [{"name": None, "start": 554, "end": 557}]}
            ]
        },
        {
            "name": "北齐",
            "start_year": 550,
            "end_year": 577,
            "emperors": [
                {"name": "文宣帝高洋", "reign_start": 550, "reign_end": 559, "era_names": [{"name": "天保", "start": 550, "end": 559}]},
                {"name": "废帝高殷", "reign_start": 559, "reign_end": 560, "era_names": [{"name": "乾明", "start": 560, "end": 560}]},
                {"name": "孝昭帝高演", "reign_start": 560, "reign_end": 561, "era_names": [{"name": "皇建", "start": 560, "end": 561}]},
                {"name": "武成帝高湛", "reign_start": 561, "reign_end": 565, "era_names": [{"name": "太宁", "start": 561, "end": 561}, {"name": "河清", "start": 562, "end": 565}]},
                {"name": "后主高纬", "reign_start": 565, "reign_end": 577, "era_names": [{"name": "天统", "start": 565, "end": 569}, {"name": "武平", "start": 570, "end": 576}, {"name": "隆化", "start": 576, "end": 576}]},
                {"name": "幼主高恒", "reign_start": 577, "reign_end": 577, "era_names": [{"name": "承光", "start": 577, "end": 577}]}
            ]
        },
        {
            "name": "北周",
            "start_year": 557,
            "end_year": 581,
            "emperors": [
                {"name": "孝闵帝宇文觉", "reign_start": 557, "reign_end": 557, "era_names": [{"name": None, "start": 557, "end": 557}]},
                {"name": "明帝宇文毓", "reign_start": 557, "reign_end": 560, "era_names": [{"name": "武成", "start": 559, "end": 560}]},
                {"name": "武帝宇文邕", "reign_start": 560, "reign_end": 578, "era_names": [{"name": "保定", "start": 561, "end": 565}, {"name": "天和", "start": 566, "end": 572}, {"name": "建德", "start": 572, "end": 578}, {"name": "宣政", "start": 578, "end": 578}]},
                {"name": "宣帝宇文赟", "reign_start": 578, "reign_end": 579, "era_names": [{"name": "大成", "start": 579, "end": 579}]},
                {"name": "静帝宇文阐", "reign_start": 579, "reign_end": 581, "era_names": [{"name": "大象", "start": 579, "end": 581}, {"name": "大定", "start": 581, "end": 581}]}
            ]
        },
        {
            "name": "隋",
            "start_year": 581,
            "end_year": 618,
            "emperors": [
                {"name": "隋文帝杨坚", "reign_start": 581, "reign_end": 604, "era_names": [{"name": "开皇", "start": 581, "end": 600}, {"name": "仁寿", "start": 601, "end": 604}]},
                {"name": "隋炀帝杨广", "reign_start": 604, "reign_end": 618, "era_names": [{"name": "大业", "start": 605, "end": 618}]},
                {"name": "隋恭帝杨侑", "reign_start": 617, "reign_end": 618, "era_names": [{"name": "义宁", "start": 617, "end": 618}]}
            ]
        },
        {
            "name": "唐",
            "start_year": 618,
            "end_year": 907,
            "emperors": [
                {"name": "唐高祖李渊", "reign_start": 618, "reign_end": 626, "era_names": [{"name": "武德", "start": 618, "end": 626}]},
                {"name": "唐太宗李世民", "reign_start": 626, "reign_end": 649, "era_names": [{"name": "贞观", "start": 627, "end": 649}]},
                {"name": "唐高宗李治", "reign_start": 649, "reign_end": 683, "era_names": [{"name": "永徽", "start": 650, "end": 655}, {"name": "显庆", "start": 656, "end": 661}, {"name": "龙朔", "start": 661, "end": 663}, {"name": "麟德", "start": 664, "end": 665}, {"name": "乾封", "start": 666, "end": 668}, {"name": "总章", "start": 668, "end": 670}, {"name": "咸亨", "start": 670, "end": 674}, {"name": "上元", "start": 674, "end": 676}, {"name": "仪凤", "start": 676, "end": 679}, {"name": "调露", "start": 679, "end": 680}, {"name": "永隆", "start": 680, "end": 681}, {"name": "开耀", "start": 681, "end": 682}, {"name": "永淳", "start": 682, "end": 683}, {"name": "弘道", "start": 683, "end": 683}]},
                {"name": "唐中宗李显", "reign_start": 683, "reign_end": 710, "era_names": [{"name": "嗣圣", "start": 684, "end": 684}, {"name": "神龙", "start": 705, "end": 707}, {"name": "景龙", "start": 707, "end": 710}]},
                {"name": "唐睿宗李旦", "reign_start": 684, "reign_end": 712, "era_names": [{"name": "文明", "start": 684, "end": 684}, {"name": "光宅", "start": 684, "end": 684}, {"name": "垂拱", "start": 685, "end": 688}, {"name": "永昌", "start": 689, "end": 689}, {"name": "载初", "start": 689, "end": 690}, {"name": "景云", "start": 710, "end": 712}, {"name": "太极", "start": 712, "end": 712}, {"name": "延和", "start": 712, "end": 712}]},
                {"name": "武则天武曌", "reign_start": 690, "reign_end": 705, "era_names": [{"name": "天授", "start": 690, "end": 692}, {"name": "如意", "start": 692, "end": 692}, {"name": "长寿", "start": 692, "end": 694}, {"name": "延载", "start": 694, "end": 694}, {"name": "证圣", "start": 695, "end": 695}, {"name": "天册万岁", "start": 695, "end": 696}, {"name": "万岁登封", "start": 696, "end": 696}, {"name": "万岁通天", "start": 696, "end": 697}, {"name": "神功", "start": 697, "end": 697}, {"name": "圣历", "start": 698, "end": 700}, {"name": "久视", "start": 700, "end": 701}, {"name": "大足", "start": 701, "end": 701}, {"name": "长安", "start": 701, "end": 705}]},
                {"name": "唐玄宗李隆基", "reign_start": 712, "reign_end": 756, "era_names": [{"name": "先天", "start": 712, "end": 713}, {"name": "开元", "start": 713, "end": 741}, {"name": "天宝", "start": 742, "end": 756}]},
                {"name": "唐肃宗李亨", "reign_start": 756, "reign_end": 762, "era_names": [{"name": "至德", "start": 756, "end": 758}, {"name": "乾元", "start": 758, "end": 760}, {"name": "上元", "start": 760, "end": 761}, {"name": "宝应", "start": 762, "end": 762}]},
                {"name": "唐代宗李豫", "reign_start": 762, "reign_end": 779, "era_names": [{"name": "广德", "start": 763, "end": 764}, {"name": "永泰", "start": 765, "end": 766}, {"name": "大历", "start": 766, "end": 779}]},
                {"name": "唐德宗李适", "reign_start": 779, "reign_end": 805, "era_names": [{"name": "建中", "start": 780, "end": 783}, {"name": "兴元", "start": 784, "end": 784}, {"name": "贞元", "start": 785, "end": 805}]},
                {"name": "唐顺宗李诵", "reign_start": 805, "reign_end": 805, "era_names": [{"name": "永贞", "start": 805, "end": 805}]},
                {"name": "唐宪宗李纯", "reign_start": 805, "reign_end": 820, "era_names": [{"name": "元和", "start": 806, "end": 820}]},
                {"name": "唐穆宗李恒", "reign_start": 820, "reign_end": 824, "era_names": [{"name": "长庆", "start": 821, "end": 824}]},
                {"name": "唐敬宗李湛", "reign_start": 824, "reign_end": 827, "era_names": [{"name": "宝历", "start": 825, "end": 827}]},
                {"name": "唐文宗李昂", "reign_start": 827, "reign_end": 840, "era_names": [{"name": "大和", "start": 827, "end": 835}, {"name": "开成", "start": 836, "end": 840}]},
                {"name": "唐武宗李炎", "reign_start": 840, "reign_end": 846, "era_names": [{"name": "会昌", "start": 841, "end": 846}]},
                {"name": "唐宣宗李忱", "reign_start": 846, "reign_end": 859, "era_names": [{"name": "大中", "start": 847, "end": 859}]},
                {"name": "唐懿宗李漼", "reign_start": 859, "reign_end": 873, "era_names": [{"name": "咸通", "start": 860, "end": 873}]},
                {"name": "唐僖宗李儇", "reign_start": 873, "reign_end": 888, "era_names": [{"name": "乾符", "start": 874, "end": 879}, {"name": "广明", "start": 880, "end": 881}, {"name": "中和", "start": 881, "end": 885}, {"name": "光启", "start": 885, "end": 888}, {"name": "文德", "start": 888, "end": 888}]},
                {"name": "唐昭宗李晔", "reign_start": 888, "reign_end": 904, "era_names": [{"name": "龙纪", "start": 889, "end": 889}, {"name": "大顺", "start": 890, "end": 891}, {"name": "景福", "start": 892, "end": 893}, {"name": "乾宁", "start": 894, "end": 898}, {"name": "光化", "start": 898, "end": 901}, {"name": "天复", "start": 901, "end": 904}, {"name": "天佑", "start": 904, "end": 904}]},
                {"name": "唐哀帝李柷", "reign_start": 904, "reign_end": 907, "era_names": [{"name": "天佑", "start": 904, "end": 907}]}
            ]
        },
        {
            "name": "后梁",
            "start_year": 907,
            "end_year": 923,
            "emperors": [
                {"name": "太祖朱温", "reign_start": 907, "reign_end": 912, "era_names": [{"name": "开平", "start": 907, "end": 911}, {"name": "乾化", "start": 911, "end": 912}]},
                {"name": "郢王朱友珪", "reign_start": 912, "reign_end": 913, "era_names": [{"name": "凤历", "start": 913, "end": 913}]},
                {"name": "末帝朱友贞", "reign_start": 913, "reign_end": 923, "era_names": [{"name": "乾化", "start": 913, "end": 915}, {"name": "贞明", "start": 915, "end": 921}, {"name": "龙德", "start": 921, "end": 923}]}
            ]
        },
        {
            "name": "后唐",
            "start_year": 923,
            "end_year": 936,
            "emperors": [
                {"name": "庄宗李存勖", "reign_start": 923, "reign_end": 926, "era_names": [{"name": "同光", "start": 923, "end": 926}]},
                {"name": "明宗李嗣源", "reign_start": 926, "reign_end": 933, "era_names": [{"name": "天成", "start": 926, "end": 930}, {"name": "长兴", "start": 930, "end": 933}]},
                {"name": "闵帝李从厚", "reign_start": 933, "reign_end": 934, "era_names": [{"name": "应顺", "start": 934, "end": 934}]},
                {"name": "末帝李从珂", "reign_start": 934, "reign_end": 936, "era_names": [{"name": "清泰", "start": 934, "end": 936}]}
            ]
        },
        {
            "name": "后晋",
            "start_year": 936,
            "end_year": 947,
            "emperors": [
                {"name": "高祖石敬瑭", "reign_start": 936, "reign_end": 942, "era_names": [{"name": "天福", "start": 936, "end": 942}]},
                {"name": "出帝石重贵", "reign_start": 942, "reign_end": 947, "era_names": [{"name": "天福", "start": 942, "end": 944}, {"name": "开运", "start": 944, "end": 947}]}
            ]
        },
        {
            "name": "后汉",
            "start_year": 947,
            "end_year": 951,
            "emperors": [
                {"name": "高祖刘知远", "reign_start": 947, "reign_end": 948, "era_names": [{"name": "天福", "start": 947, "end": 947}, {"name": "乾佑", "start": 948, "end": 948}]},
                {"name": "隐帝刘承祐", "reign_start": 948, "reign_end": 951, "era_names": [{"name": "乾佑", "start": 948, "end": 951}]}
            ]
        },
        {
            "name": "后周",
            "start_year": 951,
            "end_year": 960,
            "emperors": [
                {"name": "太祖郭威", "reign_start": 951, "reign_end": 954, "era_names": [{"name": "广顺", "start": 951, "end": 954}, {"name": "显德", "start": 954, "end": 954}]},
                {"name": "世宗柴荣", "reign_start": 954, "reign_end": 959, "era_names": [{"name": "显德", "start": 954, "end": 959}]},
                {"name": "恭帝柴宗训", "reign_start": 959, "reign_end": 960, "era_names": [{"name": "显德", "start": 959, "end": 960}]}
            ]
        },
        {
            "name": "北宋",
            "start_year": 960,
            "end_year": 1127,
            "emperors": [
                {"name": "宋太祖赵匡胤", "reign_start": 960, "reign_end": 976, "era_names": [{"name": "建隆", "start": 960, "end": 963}, {"name": "乾德", "start": 963, "end": 968}, {"name": "开宝", "start": 968, "end": 976}]},
                {"name": "宋太宗赵光义", "reign_start": 976, "reign_end": 997, "era_names": [{"name": "太平兴国", "start": 976, "end": 984}, {"name": "雍熙", "start": 984, "end": 987}, {"name": "端拱", "start": 988, "end": 989}, {"name": "淳化", "start": 990, "end": 994}, {"name": "至道", "start": 995, "end": 997}]},
                {"name": "宋真宗赵恒", "reign_start": 997, "reign_end": 1022, "era_names": [{"name": "咸平", "start": 998, "end": 1003}, {"name": "景德", "start": 1004, "end": 1007}, {"name": "大中祥符", "start": 1008, "end": 1016}, {"name": "天禧", "start": 1017, "end": 1021}, {"name": "乾兴", "start": 1022, "end": 1022}]},
                {"name": "宋仁宗赵祯", "reign_start": 1022, "reign_end": 1063, "era_names": [{"name": "天圣", "start": 1023, "end": 1032}, {"name": "明道", "start": 1032, "end": 1033}, {"name": "景祐", "start": 1034, "end": 1038}, {"name": "宝元", "start": 1038, "end": 1040}, {"name": "康定", "start": 1040, "end": 1041}, {"name": "庆历", "start": 1041, "end": 1048}, {"name": "皇祐", "start": 1049, "end": 1054}, {"name": "至和", "start": 1054, "end": 1056}, {"name": "嘉祐", "start": 1056, "end": 1063}]},
                {"name": "宋英宗赵曙", "reign_start": 1063, "reign_end": 1067, "era_names": [{"name": "治平", "start": 1064, "end": 1067}]},
                {"name": "宋神宗赵顼", "reign_start": 1067, "reign_end": 1085, "era_names": [{"name": "熙宁", "start": 1068, "end": 1077}, {"name": "元丰", "start": 1078, "end": 1085}]},
                {"name": "宋哲宗赵煦", "reign_start": 1085, "reign_end": 1100, "era_names": [{"name": "元祐", "start": 1086, "end": 1094}, {"name": "绍圣", "start": 1094, "end": 1098}, {"name": "元符", "start": 1098, "end": 1100}]},
                {"name": "宋徽宗赵佶", "reign_start": 1100, "reign_end": 1125, "era_names": [{"name": "建中靖国", "start": 1101, "end": 1101}, {"name": "崇宁", "start": 1102, "end": 1106}, {"name": "大观", "start": 1107, "end": 1110}, {"name": "政和", "start": 1111, "end": 1118}, {"name": "重和", "start": 1118, "end": 1119}, {"name": "宣和", "start": 1119, "end": 1125}]},
                {"name": "宋钦宗赵桓", "reign_start": 1125, "reign_end": 1127, "era_names": [{"name": "靖康", "start": 1126, "end": 1127}]}
            ]
        },
        {
            "name": "南宋",
            "start_year": 1127,
            "end_year": 1279,
            "emperors": [
                {"name": "宋高宗赵构", "reign_start": 1127, "reign_end": 1162, "era_names": [{"name": "建炎", "start": 1127, "end": 1130}, {"name": "绍兴", "start": 1131, "end": 1162}]},
                {"name": "宋孝宗赵昚", "reign_start": 1162, "reign_end": 1189, "era_names": [{"name": "隆兴", "start": 1163, "end": 1164}, {"name": "乾道", "start": 1165, "end": 1173}, {"name": "淳熙", "start": 1174, "end": 1189}]},
                {"name": "宋光宗赵惇", "reign_start": 1189, "reign_end": 1194, "era_names": [{"name": "绍熙", "start": 1190, "end": 1194}]},
                {"name": "宋宁宗赵扩", "reign_start": 1194, "reign_end": 1224, "era_names": [{"name": "庆元", "start": 1195, "end": 1200}, {"name": "嘉泰", "start": 1201, "end": 1204}, {"name": "开禧", "start": 1205, "end": 1207}, {"name": "嘉定", "start": 1208, "end": 1224}]},
                {"name": "宋理宗赵昀", "reign_start": 1224, "reign_end": 1264, "era_names": [{"name": "宝庆", "start": 1225, "end": 1227}, {"name": "绍定", "start": 1228, "end": 1233}, {"name": "端平", "start": 1234, "end": 1236}, {"name": "嘉熙", "start": 1237, "end": 1240}, {"name": "淳祐", "start": 1241, "end": 1252}, {"name": "宝祐", "start": 1253, "end": 1258}, {"name": "开庆", "start": 1259, "end": 1259}, {"name": "景定", "start": 1260, "end": 1264}]},
                {"name": "宋度宗赵禥", "reign_start": 1264, "reign_end": 1274, "era_names": [{"name": "咸淳", "start": 1265, "end": 1274}]},
                {"name": "宋恭帝赵㬎", "reign_start": 1274, "reign_end": 1276, "era_names": [{"name": "德祐", "start": 1275, "end": 1276}]},
                {"name": "宋端宗赵昰", "reign_start": 1276, "reign_end": 1278, "era_names": [{"name": "景炎", "start": 1276, "end": 1278}]},
                {"name": "少帝赵昺", "reign_start": 1278, "reign_end": 1279, "era_names": [{"name": "祥兴", "start": 1278, "end": 1279}]}
            ]
        },
        {
            "name": "辽",
            "start_year": 916,
            "end_year": 1125,
            "emperors": [
                {"name": "太祖耶律阿保机", "reign_start": 916, "reign_end": 926, "era_names": [{"name": "神册", "start": 916, "end": 922}, {"name": "天赞", "start": 922, "end": 926}, {"name": "天显", "start": 926, "end": 926}]},
                {"name": "太宗耶律德光", "reign_start": 926, "reign_end": 947, "era_names": [{"name": "天显", "start": 927, "end": 938}, {"name": "会同", "start": 938, "end": 947}, {"name": "大同", "start": 947, "end": 947}]},
                {"name": "世宗耶律阮", "reign_start": 947, "reign_end": 951, "era_names": [{"name": "天禄", "start": 947, "end": 951}]},
                {"name": "穆宗耶律璟", "reign_start": 951, "reign_end": 969, "era_names": [{"name": "应历", "start": 951, "end": 969}]},
                {"name": "景宗耶律贤", "reign_start": 969, "reign_end": 982, "era_names": [{"name": "保宁", "start": 969, "end": 979}, {"name": "乾亨", "start": 979, "end": 982}]},
                {"name": "圣宗耶律隆绪", "reign_start": 982, "reign_end": 1031, "era_names": [{"name": "统和", "start": 983, "end": 1012}, {"name": "开泰", "start": 1012, "end": 1021}, {"name": "太平", "start": 1021, "end": 1031}]},
                {"name": "兴宗耶律宗真", "reign_start": 1031, "reign_end": 1055, "era_names": [{"name": "景福", "start": 1031, "end": 1032}, {"name": "重熙", "start": 1032, "end": 1055}]},
                {"name": "道宗耶律洪基", "reign_start": 1055, "reign_end": 1101, "era_names": [{"name": "清宁", "start": 1055, "end": 1064}, {"name": "咸雍", "start": 1065, "end": 1074}, {"name": "大康", "start": 1075, "end": 1084}, {"name": "大安", "start": 1085, "end": 1094}, {"name": "寿昌", "start": 1095, "end": 1101}]},
                {"name": "天祚帝耶律延禧", "reign_start": 1101, "reign_end": 1125, "era_names": [{"name": "乾统", "start": 1101, "end": 1110}, {"name": "天庆", "start": 1111, "end": 1120}, {"name": "保大", "start": 1121, "end": 1125}]}
            ]
        },
        {
            "name": "金",
            "start_year": 1115,
            "end_year": 1234,
            "emperors": [
                {"name": "太祖完颜阿骨打", "reign_start": 1115, "reign_end": 1123, "era_names": [{"name": "收国", "start": 1115, "end": 1116}, {"name": "天辅", "start": 1117, "end": 1123}]},
                {"name": "太宗完颜晟", "reign_start": 1123, "reign_end": 1135, "era_names": [{"name": "天会", "start": 1123, "end": 1135}]},
                {"name": "熙宗完颜亶", "reign_start": 1135, "reign_end": 1149, "era_names": [{"name": "天会", "start": 1135, "end": 1137}, {"name": "天眷", "start": 1138, "end": 1140}, {"name": "皇统", "start": 1141, "end": 1149}]},
                {"name": "海陵王完颜亮", "reign_start": 1149, "reign_end": 1161, "era_names": [{"name": "天德", "start": 1149, "end": 1153}, {"name": "贞元", "start": 1153, "end": 1156}, {"name": "正隆", "start": 1156, "end": 1161}]},
                {"name": "世宗完颜雍", "reign_start": 1161, "reign_end": 1189, "era_names": [{"name": "大定", "start": 1161, "end": 1189}]},
                {"name": "章宗完颜璟", "reign_start": 1189, "reign_end": 1208, "era_names": [{"name": "明昌", "start": 1190, "end": 1196}, {"name": "承安", "start": 1196, "end": 1200}, {"name": "泰和", "start": 1201, "end": 1208}]},
                {"name": "卫绍王完颜永济", "reign_start": 1208, "reign_end": 1213, "era_names": [{"name": "大安", "start": 1209, "end": 1211}, {"name": "崇庆", "start": 1212, "end": 1213}, {"name": "至宁", "start": 1213, "end": 1213}]},
                {"name": "宣宗完颜珣", "reign_start": 1213, "reign_end": 1223, "era_names": [{"name": "贞祐", "start": 1213, "end": 1217}, {"name": "兴定", "start": 1217, "end": 1222}, {"name": "元光", "start": 1222, "end": 1223}]},
                {"name": "哀宗完颜守绪", "reign_start": 1223, "reign_end": 1234, "era_names": [{"name": "正大", "start": 1224, "end": 1231}, {"name": "开兴", "start": 1232, "end": 1232}, {"name": "天兴", "start": 1232, "end": 1234}]},
                {"name": "末帝完颜承麟", "reign_start": 1234, "reign_end": 1234, "era_names": [{"name": None, "start": 1234, "end": 1234}]}
            ]
        },
        {
            "name": "元",
            "start_year": 1271,
            "end_year": 1368,
            "emperors": [
                {"name": "世祖忽必烈", "reign_start": 1260, "reign_end": 1294, "era_names": [{"name": "中统", "start": 1260, "end": 1264}, {"name": "至元", "start": 1264, "end": 1294}]},
                {"name": "成宗铁穆耳", "reign_start": 1294, "reign_end": 1307, "era_names": [{"name": "元贞", "start": 1295, "end": 1297}, {"name": "大德", "start": 1297, "end": 1307}]},
                {"name": "武宗海山", "reign_start": 1307, "reign_end": 1311, "era_names": [{"name": "至大", "start": 1308, "end": 1311}]},
                {"name": "仁宗爱育黎拔力八达", "reign_start": 1311, "reign_end": 1320, "era_names": [{"name": "皇庆", "start": 1312, "end": 1313}, {"name": "延祐", "start": 1314, "end": 1320}]},
                {"name": "英宗硕德八剌", "reign_start": 1320, "reign_end": 1323, "era_names": [{"name": "至治", "start": 1321, "end": 1323}]},
                {"name": "泰定帝也孙铁木儿", "reign_start": 1323, "reign_end": 1328, "era_names": [{"name": "泰定", "start": 1324, "end": 1328}, {"name": "致和", "start": 1328, "end": 1328}]},
                {"name": "天顺帝阿速吉八", "reign_start": 1328, "reign_end": 1328, "era_names": [{"name": "天顺", "start": 1328, "end": 1328}]},
                {"name": "文宗图帖睦尔", "reign_start": 1328, "reign_end": 1332, "era_names": [{"name": "天历", "start": 1328, "end": 1330}, {"name": "至顺", "start": 1330, "end": 1332}]},
                {"name": "明宗和世㻋", "reign_start": 1329, "reign_end": 1329, "era_names": [{"name": "天历", "start": 1329, "end": 1329}]},
                {"name": "宁宗懿璘质班", "reign_start": 1332, "reign_end": 1332, "era_names": [{"name": "至顺", "start": 1332, "end": 1332}]},
                {"name": "惠宗妥懽帖睦尔", "reign_start": 1333, "reign_end": 1368, "era_names": [{"name": "元统", "start": 1333, "end": 1335}, {"name": "至元", "start": 1335, "end": 1340}, {"name": "至正", "start": 1341, "end": 1368}]}
            ]
        },
        {
            "name": "明",
            "start_year": 1368,
            "end_year": 1644,
            "emperors": [
                {"name": "明太祖朱元璋", "reign_start": 1368, "reign_end": 1398, "era_names": [{"name": "洪武", "start": 1368, "end": 1398}]},
                {"name": "明惠帝朱允炆", "reign_start": 1398, "reign_end": 1402, "era_names": [{"name": "建文", "start": 1399, "end": 1402}]},
                {"name": "明成祖朱棣", "reign_start": 1402, "reign_end": 1424, "era_names": [{"name": "永乐", "start": 1403, "end": 1424}]},
                {"name": "明仁宗朱高炽", "reign_start": 1424, "reign_end": 1425, "era_names": [{"name": "洪熙", "start": 1425, "end": 1425}]},
                {"name": "明宣宗朱瞻基", "reign_start": 1425, "reign_end": 1435, "era_names": [{"name": "宣德", "start": 1426, "end": 1435}]},
                {"name": "明英宗朱祁镇", "reign_start": 1435, "reign_end": 1464, "era_names": [{"name": "正统", "start": 1436, "end": 1449}, {"name": "天顺", "start": 1457, "end": 1464}]},
                {"name": "明代宗朱祁钰", "reign_start": 1449, "reign_end": 1457, "era_names": [{"name": "景泰", "start": 1450, "end": 1457}]},
                {"name": "明宪宗朱见深", "reign_start": 1464, "reign_end": 1487, "era_names": [{"name": "成化", "start": 1465, "end": 1487}]},
                {"name": "明孝宗朱祐樘", "reign_start": 1487, "reign_end": 1505, "era_names": [{"name": "弘治", "start": 1488, "end": 1505}]},
                {"name": "明武宗朱厚照", "reign_start": 1505, "reign_end": 1521, "era_names": [{"name": "正德", "start": 1506, "end": 1521}]},
                {"name": "明世宗朱厚熜", "reign_start": 1521, "reign_end": 1566, "era_names": [{"name": "嘉靖", "start": 1522, "end": 1566}]},
                {"name": "明穆宗朱载坖", "reign_start": 1566, "reign_end": 1572, "era_names": [{"name": "隆庆", "start": 1567, "end": 1572}]},
                {"name": "明神宗朱翊钧", "reign_start": 1572, "reign_end": 1620, "era_names": [{"name": "万历", "start": 1573, "end": 1620}]},
                {"name": "明光宗朱常洛", "reign_start": 1620, "reign_end": 1620, "era_names": [{"name": "泰昌", "start": 1620, "end": 1620}]},
                {"name": "明熹宗朱由校", "reign_start": 1620, "reign_end": 1627, "era_names": [{"name": "天启", "start": 1621, "end": 1627}]},
                {"name": "明思宗朱由检", "reign_start": 1627, "reign_end": 1644, "era_names": [{"name": "崇祯", "start": 1628, "end": 1644}]}
            ]
        }
    ]
}

with open('/workspace/二十四史年号帝王数据.json', 'w', encoding='utf-8') as f:
    json.dump(data, f, ensure_ascii=False, indent=2)

print("JSON文件已生成")
