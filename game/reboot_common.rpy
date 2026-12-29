# ============================================================
# 《可堡灵之校 · 六面之校》重启版 — 通用定义与数据表
# 复用原仓库全部立绘 / 场景 / 音效 / GUI
# ============================================================

init python:
    import renpy.store as store

    # ---- 存档限制（噩梦难度禁止存档读档）----
    def can_save_load():
        return getattr(store, "difficulty", "normal") != "nightmare"

    def apply_save_restrictions():
        nightmare = getattr(store, "difficulty", "normal") == "nightmare"
        config.has_autosave = not nightmare
        config.has_quicksave = not nightmare
        if nightmare:
            renpy.block_rollback()

    config.after_load_callbacks.append(apply_save_restrictions)

    # ---- 六名学生代表 ----
    CHARACTERS = {
        "lv":  {"name": "吕闻强", "ability": "无 · 漏登", "short": "临时学籍未入归档名单，不会被登记，记得被抹去的事",
                "color": "#66BB6A", "sprite": "lv normal"},
        "zwh": {"name": "章文汇", "ability": "瘦小 · 钻缝", "short": "从通风百叶与锈蚀窗栓钻进锁闭教室",
                "color": "#42A5F5", "sprite": "zwh sneaky"},
        "xhh": {"name": "徐宏浩", "ability": "体育生 · 省力", "short": "田径队体能，行动精力消耗 -2",
                "color": "#FFA726", "sprite": "xhh happy"},
        "yjc": {"name": "颜嘉辰", "ability": "档案癖 · 读痕", "short": "认得旧校务倒写红批与管理委员会代号",
                "color": "#AB47BC", "sprite": "yjc normal"},
        "wjy": {"name": "吴基岩", "ability": "会修电 · 断电", "short": "用螺丝刀和短线拉闸、恢复供电",
                "color": "#EF5350", "sprite": "wjy normal"},
        "ld":  {"name": "劳答", "ability": "低存在感 · 隐没", "short": "贴墙走且熟悉监控盲区，警戒增幅 -30%",
                "color": "#8D6E63", "sprite": "ld normal"},
    }

    # ---- 难度参数 ----
    DIFFICULTY = {
        "easy":      {"label": "简单", "cost": 0.8,  "alert": 0.6, "mask": 0.6, "save": True},
        "normal":    {"label": "困难", "cost": 1.0,  "alert": 1.0, "mask": 1.0, "save": True},
        "nightmare": {"label": "噩梦", "cost": 1.25, "alert": 1.4, "mask": 1.4, "save": False},
    }

    # ---- 线索档案 ----
    CLUES = {
        "doc_newspaper":    ("旧报纸剪报", "十五年前《城东中学集体失踪案告破——警方不予立案》，批注：同样的地方，同样的事。"),
        "student_list":     ("学生名单", "六人按顺序列出，底部红字：顺序已定，不可更改。"),
        "doc_contract":     ("烧焦的合同", "献出六名学生的生命力，换取力量。落款有校长签名与一个「吴」字。"),
        "broadcast_log":    ("广播站工作日志", "Day1~3：没有人注意到。面具大人的力量是真的。字迹属于班主任。"),
        "security_archive": ("2011 特殊事件档案", "春游事件·全员失联·三日后半数返回·无记忆·档案封锁。"),
        "school_map":       ("手绘平面图", "冷藏室旁有一个无编号入口，红笔圈出：通往底下。"),
        "carved_help":      ("旗杆刻字", "「救我。」下方是十五年前的今天。"),
        "old_photo":        ("十五年前的六人照片", "老款校服，中间的人握着面具吊坠。六个人像在等待什么。"),
        "seventh_blank":    ("名单第七位", "2011 年原件第七栏留白。你认出栏边那半张脸——是你自己。"),
        "remembered_gap":   ("被抹去的一分钟", "3:44 时你记得全校消失的那一分钟，而协议忘了把你抹干净。"),
        "contract_truth":   ("倒写红批", "颜嘉辰按旧校务速记译出：六合为一，第七为残；残者不收，唯其能改。"),
        "wu_confession":    ("吴旋吉的自白", "他是 2011 年唯一带着记忆回来的人，一直在阻止下一个人按下红色按钮。"),
    }

    CORE_CLUES = ("seventh_blank", "remembered_gap", "contract_truth", "wu_confession",
                  "broadcast_log", "security_archive", "school_map")

    # ---- 道具 ----
    ITEMS = {
        "ration":      ("压缩饼干", "精力 +18"),
        "mint":        ("薄荷糖", "追逐中额外获得一次脱身机会"),
        "locker_key":  ("储物柜钥匙", "可打开食堂冷藏室铁柜与保安室文件柜"),
        "admin_key":   ("行政楼钥匙", "可进入校长办公室"),
        "short_wire":  ("自制短线", "吴基岩制作，可临时绕过一处门禁或监控"),
    }

    MARKET = [
        ("ration",     3,  "压缩饼干（精力 +18）"),
        ("mint",       4,  "薄荷糖（追逐脱身 +1）"),
        ("locker_key", 5,  "储物柜钥匙（开铁柜 / 文件柜）"),
        ("admin_key",  6,  "行政楼钥匙（进校长室）"),
        ("clue:broadcast_log",    9,  "档案抄本：广播站工作日志"),
        ("clue:security_archive", 9,  "档案抄本：2011 特殊事件档案"),
    ]

    # ---- 地点数据 ----
    # gate: None / 角色 id / 道具 id / flag id；gate_text 为不满足时的提示
    LOCATIONS = {
        "classroom": {
            "name": "本班教室", "zone": "教学楼区", "image": "classroom_day",
            "cost": 4, "alert": 5, "gate": None, "clue": "doc_newspaper", "coin": 2,
            "flavor": "课桌夹层里压着一份泛黄的剪报。黑板上「距高考还有」后面的数字被擦掉了，只剩一道白痕。",
        },
        "classroom_2f": {
            "name": "二楼锁闭教室", "zone": "教学楼区", "image": "classroom_after",
            "cost": 6, "alert": 10, "gate": "zwh", "gate_text": "门从里面反锁，只有通风百叶没锁死、窗栓锈住了。得请瘦小的章文汇钻进去。",
            "clue": "student_list", "coin": 1,
            "flavor": "章文汇拧开锈死的窗栓，从百叶窗钻进去开了门。碎纸机旁躺着一张名单，顺序已定。",
        },
        "broadcast": {
            "name": "校园广播室", "zone": "教学楼区", "image": "broadcast_room",
            "cost": 5, "alert": 12, "gate": None, "clue": "broadcast_log", "coin": 0,
            "flavor": "调音台的红色指示灯还亮着。桌上的日志记着三天里发生的一切，字迹是班主任的。",
        },
        "security": {
            "name": "保安室", "zone": "前院", "image": "security_room",
            "cost": 5, "alert": 8, "gate": None, "clue": "security_archive", "coin": 2,
            "flavor": "签到簿停在两天前的早八点。文件柜锁着，监控主机仍在空转，全部摄像头离线。",
        },
        "canteen": {
            "name": "食堂后厨", "zone": "生活区", "image": "canteen_day",
            "cost": 4, "alert": 5, "gate": None, "clue": None, "coin": 2, "stamina": 12,
            "flavor": "储物柜里还剩压缩饼干和矿泉水。灶台底下压着一张油渍纸条：「别吃食堂的肉。」",
        },
        "cooler": {
            "name": "冷藏室铁柜", "zone": "生活区", "image": "canteen_light",
            "cost": 5, "alert": 10, "gate": "locker_key",
            "gate_text": "铁柜锁着。柜门缝隙里能看见一份烧焦的文件，你需要储物柜钥匙。",
            "clue": "doc_contract", "coin": 0,
            "flavor": "铁柜里是一份烧了一半的合同。冰柜忽然响了一声，像有什么东西在里面动了一下。",
        },
        "playground": {
            "name": "操场旗杆", "zone": "运动区", "image": "playground",
            "cost": 6, "alert": 6, "gate": None, "clue": "carved_help", "coin": 1,
            "flavor": "水泥基座侧面用钥匙尖刻着两个字：「救我。」下面是十五年前的今天。",
        },
        "stands": {
            "name": "看台下方", "zone": "运动区", "image": "playground",
            "cost": 5, "alert": 6, "gate": None, "clue": "old_photo", "coin": 1,
            "flavor": "旧垫子底下压着一只灰蓝色书包。信封里是十五年前六名学生的合影，中间的人握着面具吊坠。",
        },
        "dorm": {
            "name": "宿舍楼", "zone": "生活区", "image": "dorm_day",
            "cost": 3, "alert": 2, "gate": None, "clue": None, "coin": 1, "stamina": 8,
            "flavor": "床铺叠得整整齐齐，像从没人睡过。你在抽屉里翻到几枚可利币和一封没寄出的信。",
        },
        "office": {
            "name": "校长办公室", "zone": "教学楼区", "image": "office_principal",
            "cost": 6, "alert": 15, "gate": "admin_key",
            "gate_text": "校长办公室锁死了，门缝下透出一丝光。你需要行政楼钥匙。",
            "clue": None, "coin": 3, "flag": "entered_office",
            "flavor": "檀香味没散。办公桌上的名单被翻到最后一页，第七栏空着，旁边搁着白色面具。",
        },
        "underground": {
            "name": "地下广播台", "zone": "地下", "image": "broadcast_room",
            "cost": 8, "alert": 18, "gate": "underground_open",
            "gate_text": "冷藏室旁那扇无编号铁门是电子锁，门缝封死又断了电。得让吴基岩接电短接。",
            "clue": "seventh_blank", "coin": 0, "flag": "visited_underground",
            "flavor": "地下广播台的时间停在 2011 年。名单原件第七栏留白——栏边那半张脸，是你。",
        },
    }

    # ---- 氛围地点（轻量随机收益，替代原版空转存根）----
    AMBIENT = [
        ("实验楼", "building_day", "试剂味里混着一点甜腻。你在台阶缝里捡到两枚可利币。", 2),
        ("篮球场", "playground", "一颗气很足的篮球躺在场边，像刚被人放下。口袋里多了一枚可利币。", 1),
        ("后花园", "dorm_moon", "花坛泥土是湿的，刚浇过水。脚印不止一组，而且很新。", 1),
        ("集合广场", "gate_morning", "广场干净得像今早刚被扫过。主席台上的麦克风开关还亮着。", 1),
        ("后门", "gate_night", "大锁纹丝不动。铁门缝里塞着一张被雨泡软的可利币。", 1),
    ]

    # ---- 工具函数 ----
    def char_name(cid):
        return CHARACTERS.get(cid, {}).get("name", cid)

    def has_clue(cid):
        return cid in getattr(store, "clues", [])

    def add_clue(cid):
        if cid not in store.clues and cid in CLUES:
            store.clues.append(cid)
            return True
        return False

    def has_item(iid):
        return iid in getattr(store, "items", [])

    def add_item(iid):
        if iid not in store.items and iid in ITEMS:
            store.items.append(iid)
            return True
        return False

    def set_flag(flag):
        if flag not in store.flags:
            store.flags.append(flag)

    def has_flag(flag):
        return flag in getattr(store, "flags", [])

    def alive_count():
        return sum(1 for v in store.alive.values() if v)

    def gate_ok(loc_id):
        g = LOCATIONS[loc_id]["gate"]
        if g is None:
            return True, ""
        if g in CHARACTERS:
            if store.current_char == g and store.alive.get(g, False):
                return True, ""
            return False, LOCATIONS[loc_id].get("gate_text", "这件事需要别的代表来做。")
        if g in ITEMS:
            if has_item(g) or g in store.keys_inv:
                return True, ""
            return False, LOCATIONS[loc_id].get("gate_text", "你缺少对应的道具。")
        if has_flag(g):
            return True, ""
        return False, LOCATIONS[loc_id].get("gate_text", "条件尚不具备。")

    def eff_mult(key):
        d = DIFFICULTY.get(getattr(store, "difficulty", "normal"), DIFFICULTY["normal"])
        return d[key]

    def action_cost(base):
        c = base * eff_mult("cost")
        if store.current_char == "xhh":
            c -= 2
        return max(1, int(round(c)))

    def alert_delta(base):
        v = base * eff_mult("alert")
        if store.current_char == "ld":
            v *= 0.7
        if getattr(store, "phase", 0) == 3:
            v *= 1.4
        return int(round(v))

    def mask_delta(base):
        if store.current_char == "lv":
            return 0
        return int(round(base * eff_mult("mask")))

    def phase_from_ap(ap):
        return {3: 0, 2: 1, 1: 2, 0: 3}.get(ap, 3)

    def phase_name():
        return ("清晨", "上午", "黄昏", "深夜")[min(3, max(0, store.phase))]

    def day_name():
        return ("星期一", "星期二", "星期三", "星期四", "星期五", "星期六", "星期日")[min(6, max(0, store.day - 1))]

    def core_clue_count():
        return sum(1 for c in CORE_CLUES if has_clue(c))


# ============================================================
# 统一状态变量
# ============================================================
default difficulty = "normal"
default day = 1
default phase = 0
default ap = 3
default stamina = 50
default stamina_max = 50
default keli_coins = 10
default alert = 0
default mask_progress = 0
default current_char = "lv"
default roster_used = False
default alive = {"lv": True, "zwh": True, "xhh": True, "yjc": True, "wjy": True, "ld": True}
default trust = {"lv": 0, "zwh": 0, "xhh": 0, "yjc": 0, "wjy": 0, "ld": 0}
default clues = []
default items = []
default keys_inv = []
default docs_found = []
default flags = []
default visited = {}
default run = 1
default ending = ""
default last_event = ""

# 兼容原 screens.rpy 中旧背包屏幕的字段名
default classroom_search_done = False
default classroom_upstairs_done = False
default canteen_kitchen_done = False
default canteen_cooler_done = False
default admin_floor1_done = False
default admin_floor2_done = False
default wxj_met_admin = False
default playground_done = False
default broadcast_room_done = False
default security_room_done = False
default w1d3_phase = 0
default hide_cooldown = 0
default wxj_alert = 0


# ============================================================
# 角色定义（沿用原仓库）
# ============================================================
define lv = Character("吕闻强", who_color="#66BB6A")
define zwh = Character("章文汇", who_color="#42A5F5")
define xhh = Character("徐宏浩", who_color="#FFA726")
define yjc = Character("颜嘉辰", who_color="#AB47BC")
define wjy = Character("吴基岩", who_color="#EF5350")
define ld = Character("劳答", who_color="#8D6E63")
define head = Character("班主任", who_color="#78909C")
define unknown = Character("???", who_color="#AAAAAA")
define mask = Character("面具", who_color="#E0E0E0")
define kelibao = Character("可利宝", who_color="#CC3333")
define blackman = Character("黑衣人", who_color="#37474F")
define wxj = Character("吴旋吉", who_color="#993300")
define classmate_a = Character("同学A", who_color="#99BB99")
define classmate_b = Character("同学B", who_color="#99BB99")
define roommate_1 = Character("室友甲", who_color="#99BB99")
define roommate_2 = Character("室友乙", who_color="#99BB99")


# ============================================================
# 场景与立绘（全部复用原素材）
# ============================================================
image classroom_day = "jiaoshi_1.jpg"
image classroom_after = "jiaoshi_2.jpg"
image classroom_eve = "jiaoshi_3.jpg"
image classroom_night = "jiaoshi_4.jpg"
image dorm_day = "dorm_day.webp"
image dorm_dusk = "dorm_dusk.webp"
image dorm_night = "dorm_night.webp"
image dorm_moon = "dorm_moon.webp"
image corridor_day = "corridor_day.webp"
image corridor_dusk = "corridor_dusk.webp"
image corridor_night = "corridor_night.webp"
image gate_day = "gate_day.webp"
image gate_dusk = "gate_dusk.webp"
image gate_night = "gate_night.webp"
image gate_morning = "gate_morning.webp"
image gameover = "gameover.webp"
image building_day = "building_day.webp"
image building_night = "building_night.webp"
image canteen_day = "canteen_day.webp"
image canteen_dusk = "canteen_dusk.webp"
image canteen_light = "canteen_light.webp"
image playground = Transform("playground.webp", size=(1920, 1080), fit="cover")
image office_hall = Transform("office_hall.webp", size=(1920, 1080), fit="cover")
image office_principal = Transform("office_principal.webp", size=(1920, 1080), fit="cover")
image school_gate_closeup = Transform("school_gate_closeup.webp", size=(1920, 1080), fit="cover")
image broadcast_room = Transform("broadcast_room.webp", size=(1920, 1080), fit="cover")
image security_room = Transform("security_room.webp", size=(1920, 1080), fit="cover")
image cg_empty_playground = "cg_empty_playground.webp"
image cg_mask_broadcast = "cg_mask_broadcast.webp"
image cg_six_in_office = "cg_six_in_office.webp"
image mask_principal = "mask_principal.webp"

image lv normal = "lx/lx_normal.webp"
image lv happy = "lx/lx_happy.webp"
image lv angry = "lx/lx_angry.webp"
image lv fright = "lx/lx_fright.webp"
image zwh normal = "zwh_normal.webp"
image zwh happy = "zwh_happy.webp"
image zwh angry = "zwh_angry.webp"
image zwh fright = "zwh_fright.webp"
image zwh sneaky = "zwh_sneaky.webp"
image xhh normal = "xhh_normal.webp"
image xhh happy = "xhh_happy.webp"
image xhh angry = "xhh_angry.webp"
image xhh fright = "xhh_fright.webp"
image yjc normal = "yjc_normal.webp"
image yjc happy = "yjc_happy.webp"
image yjc angry = "yjc_angry.webp"
image yjc fright = "yjc_fright.webp"
image wjy normal = "wjy_normal.webp"
image wjy happy = "wjy_happy.webp"
image wjy angry = "wjy_angry.webp"
image wjy fright = "wjy_fright.webp"
image ld normal = "ld_normal.webp"
image ld happy = "ld_happy.webp"
image ld angry = "ld_angry.webp"
image ld fright = "ld_fright.webp"
image kelibao_normal = "gbl/gbl_normal.webp"
image kelibao_happy = "gbl/gbl_happy.webp"
image kelibao_angry = "gbl/gbl_angry.webp"
image kelibao_fright = "gbl/gbl_fright.webp"
image blackman_default = "blackman.webp"
image wxj normal = "blackman.webp"
image wxj angry = "blackman.webp"
image wxj happy = "blackman.webp"

transform sprite_stand:
    zoom 0.85

transform sprite_left:
    xalign 0.25 yalign 1.0 zoom 0.85

transform sprite_center:
    xalign 0.5 yalign 1.0 zoom 0.85

transform sprite_right:
    xalign 0.75 yalign 1.0 zoom 0.85
