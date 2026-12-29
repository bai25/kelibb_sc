# ============================================================
# 《可堡灵之校 · 六面之校》重启版 — D4 ~ D7 与结局
# ============================================================

# ============================================================
# D4 · 记忆集市与代价
# ============================================================
label day4_morning:
    $ day = 4
    $ phase = 0
    $ ap = 3
    $ set_flag("market_open")

    scene canteen_dusk
    play music "suhuan1.mp3" fadein 2.0 loop
    with fade
    show screen game_hud_reboot

    "第四天清晨，食堂门口多了一张折叠桌。"
    "桌后坐着个穿校服外套的人，胸口别着「可利宝」的旧名牌，面前摊着一本厚厚的登记簿。"
    show kelibao_normal at sprite_center with dissolve
    kelibao "记名代金票兑换点，今日开张。票从哪儿来的不用问，花出去要登记。"
    kelibao "饼干、糖、钥匙、旧档案抄本，都有。你花一张票，本子上就多一行你的名字。"
    "你低头看了一眼自己的可利币：[keli_coins] 枚。"
    "吕闻强把票递过去时，柜台翻遍登记本也没找到他的学籍条目。"
    "可利宝抬眼看了你一下，没多问。"
    $ set_flag("met_kelibao")

    show lv normal at sprite_center
    "劳答靠在门框上，贴着墙，几乎没人会注意到他。"
    ld "……别一次买太多。"
    lv "你也看出来了？"
    ld "昨晚清点的人念名单，念到一半停了。他念不出你，就把笔搁下了。"
    "你把那枚没登记成功的票收回口袋。"

    jump day_loop

label night_d4:
    show screen game_hud_reboot
    scene corridor_night with fade
    "夜里，你在行政楼走廊撞见吴旋吉。"
    show wxj normal at sprite_center with dissolve
    wxj "还没学会怕吗。"
    lv "你说过，2011 年你是那六个人之一。"
    wxj "我不是「之一」。我是唯一一个被放回来的。"
    "他把那张泛黄的粉色推荐表摊开给你看。背面有六行名字，最后一行被水泡烂了。"
    wxj "那年春游前一天，我们六个也被叫进校长办公室。校长没来，广播响了。"
    wxj "三日后我醒在校门外，全校都记得春游照常举行、什么都没发生。"
    wxj "只有我记得旗杆上刻了「救我」，记得 3:44，记得名单第七栏是空的。"
    show wxj angry
    wxj "我花十五年想明白：这不是谁发疯，是一套按名单运转的东西。"
    wxj "它把人归档成六种模板。顺从的去上课，警觉的去看门，体能的去追，求知的去读，"
    wxj "技艺的去修，沉默的被划掉。凑齐六栏，就能拼出一个「不会再消失的大人」。"
    wxj "我当年想拆它，结果被它登记成了清点人。"
    "他顿了顿。"
    wxj "而现在它卡住了。第六栏一直缺一个「什么都不是」的人，"
    wxj "而唯一不在名单上的你，偏偏记得所有被抹掉的事。"
    wxj "别以为这是好事。它迟早会专门为你开一栏。"

    $ add_clue("wu_confession")
    "（获得线索「吴旋吉的自白」）"
    wxj "冷藏室旁边那扇门，2011 年就在了。里面有原件。"
    "他转身没入楼梯间的暗处，脚步声很快消失。"

    scene black with fade
    "—— 第 4 天结束 ——"
    jump next_day

# ============================================================
# D5 · 底下
# ============================================================
label day5_morning:
    $ day = 5
    $ phase = 0
    $ ap = 3

    scene canteen_light
    play music "suhuan1.mp3" fadein 2.0 loop
    with fade
    show screen game_hud_reboot

    "第五天。冷藏室旁边的无编号铁门亮着待机的绿灯。"
    if has_clue("school_map") and has_flag("underground_open"):
        "手绘平面图上的红圈正对着这里，吴基岩接的电还通着。"
        "门后是一段向下的水泥台阶，墙上的白灰写着 2011。"
    else:
        "门锁着，门缝封死，电子锁没有电。"
        "吴基岩说过：得先有平面图确认位置，再由他短接配电箱，这扇门才会开。"
        "（若想进入地下，需先备齐「手绘平面图」并让吴基岩恢复地下供电。）"

    jump day_loop

label night_d5:
    show screen game_hud_reboot
    scene broadcast_room with fade
    if has_flag("visited_underground"):
        stop music
        "夜里，你又下了一趟地下广播台。"
        "桌上摊着 2011 年的名单原件。前六栏写得工工整整，第七栏留白，"
        "栏边别着半张毕业照——正是你在教室后排捡到那半张的另一半。"
        "照片上那个背着旧书包、站在最边上的少年，眉眼和你一模一样。"
        show lv fright at sprite_center with dissolve
        lv "我十五年前……就在这儿。"
        "你终于想通了那件最不对劲的事：不是你突然被选中，"
        "而是这一轮名单在生成时，把当年漏掉的那个人又补了回来。"
        "吕闻强不是第六人，也不是第七人。他是那份名单上始终填不进去的空白。"
        $ add_clue("seventh_blank")
        "（获得线索「名单第七位」）"
        "楼梯上方传来轻微的关门声。有人不希望你在这里待太久。"
    else:
        scene corridor_night with fade
        "你没能在天黑前打开地下那扇门。"
        "午夜过后，走廊尽头的灯一盏盏灭了。明天，面具会亲自到场。"
        "你至少还记得吴旋吉的话：第六栏缺一个「什么都不是」的人。"

    scene black with fade
    "—— 第 5 天结束 ——"
    jump next_day

# ============================================================
# D6 · 六面
# ============================================================
label day6_morning:
    $ day = 6
    $ phase = 0
    $ ap = 3
    $ alert = min(100, alert + 15)

    scene office_hall with fade
    play music "suhuan1.mp3" fadein 2.0 loop
    with fade
    show screen game_hud_reboot

    "第六天。行政楼大厅的灯全亮着，地面上凌乱的脚印都朝向同一个方向——校长办公室。"
    "门开着。屋里没有校长，只有一把椅子、一份登记簿，和放在桌角的白色面具。"
    "广播从走廊的喇叭里传出来，声音平静得没有起伏。"

    scene office_principal with fade
    show mask_principal at sprite_center with dissolve
    mask "六个栏位，六种模板。你们一直以为那是本事。"
    mask "顺从：广播一响，全校回教室。警觉：黑衣人守门，清点人巡楼。"
    mask "体能：追不上也跑不出去的校门。求知：档案、日志、倒写红批。"
    mask "技艺：配电箱、监控、红色按钮。沉默：被划掉名字的人。"
    mask "十五年一次，把六个栏位填满，就能拼出一个不会再被消失的大人。"

    show zwh sneaky at sprite_left with dissolve
    zwh "所以我们不是被挑中的，是被分了栏。"
    show yjc normal at sprite_right with dissolve
    yjc "难怪每个数字都是六。"
    show wjy normal at sprite_left with dissolve
    wjy "那你今天叫我们来，是差哪一栏？"
    show mask_principal at sprite_center
    mask "不差。差的是一个不在栏位里的人。"
    "白面具转向你。"

    show lv normal at sprite_right with dissolve
    lv "我没有编号。2011 年的名单上也没有我。"
    "屋里安静了几秒。广播里传来一声极轻的电流杂音，像有人翻过了一页找不到条目的登记簿。"
    mask "……你记得被抹掉的事。"
    mask "这比任何一栏都危险。明天下午五点，操场。全校集合。"
    mask "届时，你会被补进第七栏。或者，由你自己决定这份名单怎么写。"
    "灯灭了一瞬。再亮时，面具已经不在了。"
    $ set_flag("faced_mask")

    jump day_loop

label night_d6:
    show screen game_hud_reboot
    scene dorm_dusk with fade
    "六个人在宿舍楼门口碰头。谁都没提「第七栏」那三个字，但所有人都知道明天躲不掉。"
    show xhh happy at sprite_left with dissolve
    xhh "明天五点，操场。我跑得动，断后或者传话都行。"
    show ld normal at sprite_right with dissolve
    ld "我贴墙先过去，看看讲台周围布了几个人。"
    show yjc normal at sprite_center with dissolve
    yjc "调音台的红色按钮有两套逻辑：一套归档，一套改写。"
    yjc "改写要供电、要操作备注，还要有人肯把名单念到最后一行。"
    show wjy normal at sprite_left with dissolve
    wjy "电我能接。备注得我先把线路稳住，颜嘉辰才敢读。"
    show zwh sneaky at sprite_right with dissolve
    zwh "台下那帮人还是空的。真要打起来，靠不了他们。"
    "所有目光落回你身上。"
    show lv normal at sprite_center
    lv "明天，别让别人替我们填那份名单。"
    "你把口袋里的自制短线、几枚可利币和一路找来的纸片理了一遍。"
    "（明天是第 7 天。终局的选择，取决于你查到了多少、被登记了多少、还有几个人站在你身边。）"

    scene black with fade
    "—— 第 6 天结束 ——"
    jump next_day

# ============================================================
# D7 · 终局
# ============================================================
label day7_morning:
    $ day = 7
    $ phase = 0
    $ ap = 3

    scene gate_morning
    play music "suhuan1.mp3" fadein 2.0 loop
    with fade
    show screen game_hud_reboot

    "第七天。天光白得几乎没有温度。"
    "操场集合广播定在下午五点，但校门从一早就开了半扇。"
    "两个黑衣人站在门内，没有拦你——像是在等你自己走过去。"
    "你还有 [ap] 次行动机会。可以再补一条线索，也可以提前去准备。"

    jump day_loop

label day7_finale:
    hide screen game_hud_reboot
    stop music
    scene playground with fade
    "下午五点。操场。"
    "全校师生列队站好，动作整齐，眼神隔着一层毛玻璃。主席台中央摆着一把椅子。"
    "白面具坐在椅子上，面前摊着那份名单。"

    show mask_principal at sprite_center with dissolve
    mask "吕闻强。第七栏一直为你留着。"
    mask "填上它，六面合拢，学校就能恢复正常。"
    mask "或者，走出那扇校门，忘掉这七天，也忘掉十五年前。"
    "喇叭底下的红色按钮亮着待机灯。"

    "你的选择："
    menu:
        "—— 最后一刻 ——"
        "🚪 走出校门，换一个不用记得的世界":
            $ set_flag("leave_gate")
            "你转身走向校门。黑衣人让开了路。"
        "📻 按下红色按钮，反转广播指向":
            jump finale_broadcast
        "📝 改写名单第七位（需核心线索、低登记度、六人齐全）":
            jump finale_rewrite
        "🎭 戴起桌上的白面具，成为执行面":
            $ set_flag("put_on_mask")
            "你拾起面具。登记本翻到最后一页，笔尖落下来。"
        "⏳ 先退回去，再补查一条线索":
            "你退回人群之后，趁集合前再翻一遍口袋里的纸片。"
            $ ap = 1
            $ phase = 2
            jump day_loop

    jump ending_route

label finale_broadcast:
    scene broadcast_room with vpunch
    "你冲上主席台，按住红色按钮。"
    if current_char == "wjy" or has_flag("cameras_off"):
        "吴基岩早把短线接在了电源上。供电稳住了。"
    else:
        "线路一跳，灯光闪了两下。"
    if (current_char == "yjc" or has_clue("contract_truth")) and has_clue("broadcast_log"):
        "颜嘉辰念出备注最后一行，把广播指向从「归档」拨回「回拨」。"
        $ set_flag("invert_broadcast")
        $ mask_progress = min(99, mask_progress + mask_delta(12))
        "喇叭里没有念名单，而是倒放出十五年前每一个被划掉的名字。"
        "操场上的空壳一个接一个抬起头。"
    else:
        $ mask_progress = min(100, mask_progress + mask_delta(30))
        $ set_flag("put_on_mask")
        "你按错了顺序。喇叭里传出的不是回拨，是点名。白面具朝你转过来。"
    jump ending_route

label finale_rewrite:
    scene office_principal with fade
    "你把找来的纸片一张张摊在登记簿旁边：2011 档案、名单原件、倒写红批、广播日志、"
    "手绘平面图、吴旋吉的自白，还有你自己记住的那一分钟。"
    if core_clue_count() >= 5 and mask_progress < 60 and alive_count() == 6 and has_clue("remembered_gap") and has_clue("seventh_blank"):
        $ set_flag("rewrite_list")
        "颜嘉辰把旧校务的速记笔递给你。"
        "你在第七栏没有写「吕闻强」，而是把十五年前和今天所有被划掉的名字，连同还站着的人，一并写了进去。"
        "名单第一次不再是六个格子。"
    else:
        "笔尖停在纸上。缺了关键证据，或登记得太深，或有人已经不在了——"
        "你写不出那一行。"
        "（条件：核心线索 ≥ 5、含「被抹去的一分钟」与「名单第七位」、登记度 < 60、六人全部存活）"
    jump ending_route

# ============================================================
# 结局
# ============================================================
label end_truth:
    scene gate_morning with fade
    "【真结局 · 留痕】"
    "名单被改写的那一刻，操场上的两段时间同时松开。"
    "旗杆下的白光收拢成一条细线，2011 年的六个人和今天的六个人在台阶上错身而过，谁也没再回头。"
    "黑衣人摘下墨镜，露出一张张普通的、疲惫的脸。吴旋吉把那张泛黄的推荐表撕成两半，"
    "第一次报出了自己的名字。"
    "你们六个人走出校门。没有失去记忆，也没有谁变成第七重人格。"
    "吕闻强口袋里那张没登记过的代金票，被风卷回了空无一人的走廊。"
    jump ending_outro

label end_awaken:
    scene playground with fade
    "【苏醒 · 抗争】"
    "倒放的名单在操场上回荡。一个个空壳抬起头，像从很长的午睡里醒来。"
    "白面具裂开一道缝，露出底下空荡荡的椅子——它从来不是某一个人，只是一叠按模板填好的表格。"
    "封锁解除时，章文汇第一个喊了声「放学了？」，徐宏浩把书包甩上肩，劳答难得笑了一下。"
    "你们没能救回所有被划掉的名字，但至少，这七天的记忆谁也没丢。"
    jump ending_outro

label end_oblivion:
    scene gate_day with fade
    "【遗忘 · 离开】"
    "你走出校门。身后的铁栅栏缓缓合上，广播声被隔在雾里。"
    "街上的车流照常，手机有了信号，天气是普通的春天。"
    "你觉得自己好像忘了什么很重要的事，想了半天，只记得春游好像取消了。"
    "书包里那半张照片，背面空白得干干净净。"
    jump ending_outro

label end_replace:
    scene office_principal with fade
    "【替代 · 潜伏】"
    "白色面具贴上脸的时候，温度比想象中低。"
    "登记本翻到新的一页：第七栏，吕闻强，已归档。"
    "第二天，校长办公室的门虚掩着。六个学生代表站在屋里等一个不会来的人。"
    "你坐在桌子后面，听见自己的声音通过广播传遍空荡荡的走廊："
    "「请各位同学回到教室，正常上课。」"
    jump ending_outro

label end_drift:
    scene gameover with fade
    "【归类 · 未完】"
    "证据不够，或登记已经太深。"
    "下午五点的操场散得悄无声息。你还在学校里，还记得一切，"
    "但名单上的墨迹一点点渗开，开始替你补上那一栏。"
    "下一次集合，也许就轮到你坐上那把椅子。"
    jump ending_outro

label end_consumed:
    scene gameover with fade
    "【全员归类】"
    "六个人，一个也没剩下。"
    "登记本合上时，发出很轻的一声响。"
    jump ending_outro

label ending_outro:
    hide screen game_hud_reboot
    scene black with fade
    "本周目结束。"
    "已收录线索：[len(clues)] 条　核心线索：[core_clue_count()]/[len(CORE_CLUES)]　归类度：[mask_progress]/100"
    menu:
        "重启计划 —— 带着本轮记住的档案再走一次？"
        "🔄 重启（继承本轮线索库）":
            $ persistent.reboot_clues = list(clues)
            $ persistent.reboot_run = getattr(persistent, "reboot_run", 1) + 1
            jump start_reboot
        "返回标题":
            $ persistent.reboot_clues = list(clues)
            $ persistent.reboot_run = getattr(persistent, "reboot_run", 1) + 1
            return
