# ============================================================
# 《可堡灵之校 · 六面之校》重启版 — 序章 D1 / D2
# 覆盖原 script_w1d1.rpy / script_w1d2.rpy
# 人称统一为「你」；六人本事全部为现实向，不设超能力
# ============================================================

label start:
    jump start_reboot

label start_reboot:
    scene black
    with dissolve

    "本游戏纯属虚构。如有雷同，纯属巧合。"

    if getattr(persistent, "reboot_clues", None):
        $ run = max(2, getattr(persistent, "reboot_run", 2))
        $ inherited_clues = list(persistent.reboot_clues)
        "【第 [run] 周目】你带着上轮记住的 [len(inherited_clues)] 条档案重新开始。"
        python:
            for _cid in inherited_clues:
                add_clue(_cid)
            keli_coins += 3

    menu:
        "选择难度："
        "简单（消耗与警戒较低，允许存档）":
            $ difficulty = "easy"
        "困难（标准体验，允许存档）":
            $ difficulty = "normal"
        "噩梦（消耗与警戒大幅提高，禁止存档读档与回退）":
            $ difficulty = "nightmare"

    $ apply_save_restrictions()

    if difficulty == "nightmare":
        "噩梦难度。没有存档，没有回退。一口气走到底。"
    elif difficulty == "normal":
        "困难模式。每一步都会留下记录，谨慎一些。"
    else:
        "简单模式。尽情体验故事吧。"

    scene black with dissolve
    "故事开始……"
    jump d1_morning

# ============================================================
# D1 · 位移
# ============================================================
label d1_morning:
    $ day = 1
    $ phase = 0
    $ ap = 3

    scene dorm_day
    play music "suhuan1.mp3" fadein 3.0 loop
    with fade
    show screen game_hud_reboot

    "清晨的阳光从宿舍楼之间漏下来，在地面投下一道狭长的光带。光带正好落在你脚边。"
    "闹钟还没响，你已经醒了。宿舍楼下还留着昨夜的闷热，早起的人影寥寥。"

    show lv normal at sprite_center with dissolve
    lv "……又是普通的一天。"

    "你站在宿舍楼前的台阶上，目光扫过手里的书。"
    "水杯在右边。"
    "你愣了一下——你记得昨晚明明放在左边。"

    lv "……记错了吧。"

    "笔记本的折角方向也不对。你把它按回原样，没再多想。"

    scene classroom_day with fade
    "教室里有粉笔灰和旧纸张的味道。前排有人在补昨天的作业，后排有人趴着睡。"
    "你在座位上坐下，翻开课本。"
    "某一页折了角。"

    show lv normal at sprite_center with dissolve
    lv "我没有折书页的习惯。"

    "你扫了一眼周围。没人注意你。同桌笔尖飞快，天花板上那块水渍像一只眯着的眼。"
    "你把书翻到昨天讲过的那页。笔记是你的字迹，可你完全不记得写过那一段。"

    "一种很轻的违和感，像一根刺扎在意识里。"
    $ has_noticed = True

    # ---- 食堂 ----
    scene canteen_day with fade
    "食堂照例吵闹。今天的菜是西红柿炒蛋和青椒肉丝，和昨天一样，和前天也一样。"
    "角落那桌的对话飘过来。"

    classmate_a "哎，你听说了吗？这次春游，校长要选六个学生代表。"
    classmate_b "六个？以前不都是两个吗？"
    classmate_a "不知道。听说是协助组织，具体得等通知。反正轮不到我们。"

    "「六个」这个词在你脑子里打了个转。"
    lv "（六个……好像在哪儿见过这个数字。）"

    # ---- 下午宣布 ----
    scene classroom_after with fade
    "下午第一节课，班主任踩着铃声走进来，表情比平时严肃，眼角却带着一点笑。"

    head "同学们，安静一下。学校决定——下周组织春游。"

    "沉默半秒，欢呼声炸开。"
    show lv happy at sprite_center
    "你也跟着鼓掌。上了高中以后，校外活动早就被砍光了。"

    head "安静、安静。这次规模比较大，需要选拔学生代表协助组织，各班先上报推荐名单。"

    "学生代表。又是这个词。"
    classmate_b "老师，代表要做什么啊？"
    head "一些组织和协调工作，到时候统一安排。"

    "她答得太流利了，像提前背过这个答案。"

    # ---- 傍晚 ----
    scene dorm_dusk with fade
    "傍晚，宿舍楼下聚着讨论春游的人。"
    roommate_1 "我听说去郊区森林公园！"
    roommate_2 "单程两个半小时吧？所以才要选代表提前踩点嘛。"

    "你靠在宿舍楼前的栏杆上，翻着那本被折过角的课本。"
    "折角的那一页是一张校园俯瞰图。你盯了很久——"
    "图纸的某个角落，画了一扇不该存在的门。"
    "揉揉眼再看，又只剩普通的建筑示意图。"

    lv "……眼花了。"

    # ---- 夜晚 ----
    scene dorm_night with fade
    "夜深了。月光很亮，宿舍楼外的树影里有白色的东西一闪而过。"
    "你缩了缩肩膀，把外套拉紧。"
    $ has_noticed = True

    scene black with fade
    "—— 第 1 天结束 ——"
    jump d2_morning

# ============================================================
# D2 · 点名
# ============================================================
label d2_morning:
    $ day = 2
    $ phase = 0
    $ ap = 3

    scene dorm_day
    play music "suhuan1.mp3" fadein 3.0 loop
    with fade
    show screen game_hud_reboot

    "第二天。宿舍楼里的人起得格外早，有人哼歌，有人拖着行李箱下楼。"
    "春游让整栋宿舍楼活了过来。只有你心里那根弦还绷着。"

    scene classroom_day with fade
    "早自习铃刚响不久，班主任站在门口。"
    head "吕闻强，跟我出来一下。"

    scene corridor_day with fade
    head "你被选为本次春游的学生代表之一。六个人里，你是最后一个通知到的。"

    menu:
        "你的反应："
        "「为什么是我？」":
            lv "……为什么是我？"
            head "你的综合表现不错，老师们一致推荐。"
        "「代表具体要做什么？」":
            lv "学生代表……要做什么？"
            head "一些组织和协调工作。别担心，不复杂。"
        "沉默":
            "你点了点头。班主任似乎对你的平静有些意外。"

    head "其他五位代表已经在校长办公室等着了。大集合之前，校长要先见你们。"
    jump d2_office

label d2_office:
    scene office_hall with fade
    "行政楼比教学楼安静得多。校长办公室的门虚掩着。"

    scene office_principal with fade
    "办公室比想象中大。深红色木地板，深棕色办公桌，空气里有一股淡淡的檀香。"
    "六个人站在房间里，彼此保持着微妙的距离。你推门进来，五道目光同时落在你身上。"

    show zwh sneaky at sprite_center with dissolve
    zwh "哦——第六个来了。"
    "靠窗的瘦高个儿，校服外套敞着，嘴角挂着一点似笑非笑。"
    "章文汇。后来你才知道，老校舍哪扇百叶松了、哪段窗栓锈了，他闭着眼都能数出来。"
    hide zwh with dissolve

    show yjc normal at sprite_center with dissolve
    yjc "人到齐了。校长呢？"
    "戴眼镜的短发女生，说话很平静。颜嘉辰。她祖父是学校的老校工，家里留着几箱子旧档案，"
    "她认得那些老式倒写红批和内部代号。"
    yjc "约定时间过了五分钟。"
    hide yjc with dissolve

    show xhh happy at sprite_center with dissolve
    xhh "别紧张嘛，说不定临时被叫走了。你好，哪个班的？"
    "徐宏浩，校田径队的，短寸头，皮肤偏黑，靠在沙发扶手上像来串门。"
    menu:
        "告诉他班级":
            lv "三班。"
            xhh "三班啊，张老师带的那班吧？她至少不拖堂。"
        "反问":
            lv "你呢？"
            xhh "六班。不过这不重要——咱们六个人被挑出来，肯定有原因。"
    hide xhh with dissolve

    show wjy normal at sprite_center with dissolve
    "书架旁一直没说话的男生，手指在不自觉地敲大腿外侧。一下，两下，三下。"
    "吴基岩。校服口袋里露出半截螺丝刀，物理课代表，教学楼老配电箱的线路他比后勤还熟。"
    hide wjy with dissolve

    show ld normal at sprite_center with dissolve
    "角落里那个大块头双臂抱胸，靠墙站着，脸上没有任何表情。"
    "劳答。大家叫他「老大」，但他从不主动搭话，走路几乎没声音，总贴着墙根走。"
    "他和你的目光短暂相遇，又移开了。不是在回避，是在确认什么。"
    hide ld with dissolve

    # ---- 等待中的张力 ----
    scene office_principal with fade
    "墙上的钟发出沉闷的滴答声。徐宏浩开始不耐烦。"

    show xhh angry at sprite_center with dissolve
    xhh "十五分钟了，人呢？"
    hide xhh with dissolve
    show yjc normal at sprite_center with dissolve
    yjc "也许临时有急事。"
    hide yjc with dissolve
    show zwh sneaky at sprite_center with dissolve
    zwh "你们有没有想过——也许校长根本不会来。"
    yjc "你什么意思？"
    zwh "六个学生被叫到校长办公室，校长不见了，外面安安静静。"
    "他停顿了一下。"
    zwh "这像不像——一个局？"
    hide zwh with dissolve

    "所有人的目光转向你。"

    menu:
        "——你的选择："
        "「我出去看看」":
            $ has_noticed = True
            lv "我出去看看。"
            zwh "有胆量。"
            jump d2_look_outside
        "「再等等，别冲动」":
            lv "再等等吧。"
            zwh "呵，随便你。"
            "又过了五分钟。还是没有动静。"
            lv "……好吧，我去看看。"
            jump d2_look_outside
        "「你话太多了，章文汇」":
            lv "你话太多了。"
            show zwh angry
            zwh "……你说什么？"
            show yjc normal at sprite_center
            yjc "够了。吵没有用。既然校长不来，我们自己去看。"
            yjc "吕闻强，你跟我来。"
            jump d2_look_outside

label d2_look_outside:
    scene corridor_day with fade
    "走廊空荡荡的，日光灯平稳地嗡嗡响。两侧的门全关着。"
    "你走到尽头，望向窗外。"

    scene playground with fade
    "操场上什么都没有。"
    "不，应该说——没有任何人。没有人影，没有声音，连风都停了。"
    "从刚才到现在，你没有听到上课铃，没有听到学生的喧哗。什么都没有。"

    show lv fright at sprite_center with dissolve
    lv "……喂。"

    "没人回答。连回声都显得孤单。"

    menu:
        "你决定："
        "去校门看看能不能离开":
            jump d2_try_leave
        "去教师办公室找手机":
            jump d2_get_phone
        "回校长办公室告诉其他人":
            jump d2_back_to_office

label d2_try_leave:
    scene gate_day with fade
    "校门近在咫尺，几乎能看见外面的马路。"
    show blackman_default at sprite_center with vpunch
    blackman "站住。学生不允许离开校园。"
    "两个穿黑西装的男人拦在门前，脸上没有任何表情。"

    menu:
        "强硬冲过去":
            $ stamina -= action_cost(15)
            "你甩开他的手往前冲，指尖几乎够到门把手——后领被猛地拽住。"
            "双脚离地，后脑勺撞上什么硬东西。"
            scene black with dissolve
            mask "六个……少一个也没关系。"
            $ set_flag("tried_gate")
            "你被拖回办公室一侧，醒来时额角青了一块。（精力大幅消耗，警戒上升）"
            $ alert = min(100, alert + 28)
            jump d2_broadcast
        "后退，但记住哨位":
            "你举手示意没有敌意，后退了一步。黑衣人没有追。"
            "你记下了他们换岗的间隔、校门锁舌的位置。"
            $ set_flag("tried_gate")
            jump d2_broadcast

label d2_get_phone:
    scene corridor_day with fade
    "教室门上小窗里，桌椅还在原位，板书还在，人却全没了。"
    "教师办公室锁着。"

    menu:
        "用肩膀撞开":
            $ stamina -= action_cost(10)
            "砰！砰！！锁舌弹开。你推门进去。"
        "先找钥匙，不行再撞":
            $ stamina -= action_cost(5)
            "窗台花盆下、门框顶上都摸过了，没有钥匙。你还是用肩膀撞开了门。"
            $ stamina -= action_cost(10)
        "算了，回去":
            jump d2_back_to_office

    scene classroom_day with fade
    "办公室一片狼藉。茶杯翻在卷子上，墨迹已经干透。"
    "讲台上放着一部手机。按亮——无信号。拨号——只有忙音。"
    "地上还有一张从本子上撕下来的纸条，字迹潦草："
    "「不要相信广播。」"

    show lv fright at sprite_center
    lv "……开什么玩笑。"
    $ set_flag("found_warning_note")
    jump d2_broadcast

label d2_back_to_office:
    scene office_principal with fade
    "五个人都看着你。"
    menu:
        "你告诉他们："
        "「操场上一个人都没有」":
            lv "操场上……没人。全校都没人。"
            zwh "什么意思？"
            $ has_noticed = True
        "「校门被黑衣人封了」":
            lv "有穿黑西装的人拦着，不让出去。"
            ld "……果然。"
            "劳答开口了。这是他说的第一句话。"
            $ has_noticed = True

    play sound "classbell.mp3"
    "广播突然响了。"
    jump d2_broadcast

label d2_broadcast:
    scene corridor_day with fade
    mask "各位同学，上午好。"
    "广播里的声音……不是校长。"
    mask "原定于下周的春游活动，暂时取消。"
    mask "请各位同学回到教室，正常上课。重复——春游取消，正常上课。"
    "广播切断。"

    # ---- 广播后：归档的教室 ----
    scene classroom_day with fade
    "不到十分钟，学生们陆续回到教室。但一切不太对。"
    "同桌坐下来时动作比平时慢了一拍。翻开课本，翻到指定页码，拿笔，抄笔记。"
    "每个动作都标准得像教科书插图。"
    lv "喂——刚才广播你听到了吗？"
    classmate_a "什么广播？"
    lv "就是……春游取消的那个。"
    classmate_a "哦。那好好上课吧。"
    "他低下头继续抄。教室里有且只有笔尖划过纸面的沙沙声。"
    "没有人说话，没有人交头接耳，没有人开小差。"
    "所有人都在学习。工整得让人发冷。"

    "你回头看教室后门的小窗——一张脸一闪而过。"
    "猛地站起来，窗外只剩空荡荡的走廊。"

    show lv fright at sprite_center
    "你意识到，这所学校已经不是你认识的那所学校了。"
    jump d2_rooftop

# ---- 新增关键场景：天台六人汇合 ----
label d2_rooftop:
    scene building_night with fade
    stop music
    "傍晚。教学楼天台。"
    "六个人都在这里。没有一个人回过教室。"

    show zwh sneaky at sprite_left with dissolve
    zwh "我也觉得不对劲。回到教室的那帮人，连眨眼都一个节奏。"
    show xhh normal at sprite_right with dissolve
    xhh "我跑去找器材室的门，锁着。走廊里连个鬼影都没有，可旗杆那边明明有脚步声。"
    show yjc normal at sprite_center with dissolve
    yjc "广播说「回教室，正常上课」。那是一条指令，不是通知。"
    yjc "我们六个当时待在校长办公室，没进教室，所以没被归进去。"
    show wjy normal at sprite_left with dissolve
    wjy "我拆了走廊的监控盒。线是被人剪断的，断口很新。配电箱上还挂了一把新锁。"
    show ld normal at sprite_right with dissolve
    ld "后门有人守着。我贴墙走了一圈，没被看见。他们只盯着登记名单上的人。"

    show lv normal at sprite_center
    lv "……登记名单？"
    yjc "校长办公室桌上那份。六个人，按顺序列着，底部写着「顺序已定，不可更改」。"
    zwh "而且我翻了旧照片。十五年前，也是六个人，春游前夕，也是这样。"
    "风从天台边缘刮过来。你把这几天的违和一件件摆出来：杯子、折角、俯瞰图上多出来的门、窗台的白影子。"

    show lv fright at sprite_center
    lv "我昨晚……在名单上见过自己的名字。但我不记得以前填过什么代表推荐表。"
    yjc "你是两年前转来的吧？临时学籍编号。"
    "颜嘉辰翻了翻手里的抄本，语气第一次沉下来。"
    yjc "2011 年那份归档名单里，没有你的条目。广播按名单叫人，叫不到你；"
    yjc "登记处也就没给你建过需要清除的记录。"
    "一瞬间，天台安静了。"

    xhh "所以……全校都忘了今天发生过什么，只有我们六个还记得？"
    ld "我们五个是被单独点名的，流程还没走完。午夜一过，就该轮到我们了。"
    wjy "那就别让它走完。"
    "吴基岩从口袋里掏出一截缠着绝缘胶布的铜线，递给你。"
    wjy "自制短线。我备了两根。配电箱、电子锁、断掉的监控，都能临时接一下——"
    wjy "但得我本人在场，而且会惊动走廊尽头那个清点的人。"
    $ add_item("short_wire")

    show lv normal at sprite_center
    "你把短线收进兜里。"
    lv "明天开始，分头找证据。谁擅长什么就干什么，别硬撑。"
    zwh "二楼那间锁死的教室，百叶没锁，我进得去。"
    xhh "长距离跑腿交给我，我体力比你们经折腾。"
    yjc "旧档案和红批字我认得，别指望你们能看懂。"
    wjy "电和监控我来。有人动闸，我大概能听见。"
    ld "我贴墙走，帮你们探哨。"
    "最后所有人的目光落在你身上。"
    lv "我没什么本事。但我记得住——谁被抹掉了，抹掉之前是什么样。"
    "那天傍晚，六个人在天台上定了个很朴素的约定：天亮以后，把学校翻一遍，把名单找出来。"

    $ set_flag("ally_formed")
    scene black with fade
    "—— 第 2 天结束 ——"
    "午夜 3:44，走廊尽头传来清点脚步声。广播没有响，但全校的灯，一齐灭了。"
    jump day3_morning
