# ============================================================
# 《可堡灵之校 · 六面之校》重启版 — 玩法引擎
# 数据驱动行动循环 / 能力门槛 / 警戒追逐 / 记忆集市 / 归类度 / 结局
# ============================================================

init python:

    # ---- 统一行动结算：地点探索 ----
    def resolve_location(loc_id):
        global stamina, alert, mask_progress, keli_coins, last_event
        global clues, items, keys_inv, flags, visited

        loc = LOCATIONS[loc_id]
        ok, msg = gate_ok(loc_id)
        if not ok:
            last_event = msg
            return ("blocked", msg)

        cost = action_cost(loc["cost"])
        stamina -= cost
        alert = min(100, alert + alert_delta(loc["alert"]))
        # 协议类地点会推高归类度；食物/宿舍/操场等日常地点不会
        if loc_id in ("broadcast", "office", "underground", "security"):
            mask_progress = min(100, mask_progress + mask_delta(6))

        visited[loc_id] = visited.get(loc_id, 0) + 1
        gained = []
        cid = loc.get("clue")
        if cid and add_clue(cid):
            gained.append("线索「" + CLUES[cid][0] + "」")
            if cid == "doc_contract":
                docs_found.append("doc_contract")
        if loc.get("flag"):
            set_flag(loc["flag"])

        coin = loc.get("coin", 0)
        if coin and visited[loc_id] == 1:
            keli_coins += coin
            gained.append("可利币 +%d" % coin)
        if loc.get("stamina"):
            stamina = min(stamina_max, stamina + loc["stamina"])
            gained.append("精力 +%d" % loc["stamina"])
        if loc_id in ("cooler", "security"):
            if add_item("locker_key") and "locker_key" not in keys_inv:
                keys_inv.append("locker_key")
        if loc_id == "office":
            if add_item("admin_key") and "admin_key" not in keys_inv:
                keys_inv.append("admin_key")

        tail = ("　获得：" + "、".join(gained)) if gained else ""
        last_event = "精力 -%d%s" % (cost, tail)
        return ("ok", loc["flavor"] + tail)

    # ---- 轻量氛围探索 ----
    def resolve_ambient(idx):
        global stamina, alert, keli_coins, last_event
        name, img, text, coin = AMBIENT[idx]
        cost = action_cost(3)
        stamina -= cost
        alert = min(100, alert + alert_delta(4))
        keli_coins += coin
        last_event = "%s：可利币 +%d，精力 -%d" % (name, coin, cost)
        return text + "（可利币 +%d）" % coin

    # ---- 记忆集市交易 ----
    def resolve_buy(entry):
        global keli_coins, mask_progress, clues, items, keys_inv, last_event
        key, price, label = entry
        if keli_coins < price:
            return False, "可利币不够。"
        keli_coins -= price
        if key.startswith("clue:"):
            cid = key.split(":", 1)[1]
            add_clue(cid)
            result = "你买下了一份盖过章的档案抄本：「%s」。柜台在登记本上添了一行。" % CLUES[cid][0]
        else:
            add_item(key)
            if key.endswith("_key") and key not in keys_inv:
                keys_inv.append(key)
            result = "你领到了「%s」，登记本上多了一个名字。" % ITEMS[key][0]
        delta = mask_delta(10)
        mask_progress = min(100, mask_progress + delta)
        warn = ("登记在册，归类度 +%d" % delta) if delta else "（账本上没有吕闻强的条目）"
        last_event = "交易完成：%s" % warn
        return True, result + "　" + warn

    # ---- 角色能力专用行动 ----
    def resolve_decode():
        global alert, mask_progress, last_event
        if not has_clue("doc_contract"):
            return "你还没找到那份烧焦的合同。"
        if store.current_char == "yjc":
            add_clue("contract_truth")
            alert = min(100, alert + alert_delta(8))
            last_event = "颜嘉辰译出了旧校务倒写红批"
            return "颜嘉辰把纸举到灯下，认出这是祖父那辈校务用的倒写红批，念出来：「六合为一，第七为残；残者不收，唯其能改。」"
        return "纸上只剩焦痕。颜嘉辰不在的时候，没人认得这种老式速记。"

    def resolve_restore_power():
        global alert, mask_progress, last_event
        if store.current_char == "wjy":
            set_flag("underground_open")
            set_flag("cameras_off")
            last_event = "地下供电恢复 / 监控已切断"
            return "吴基岩从口袋摸出螺丝刀和自制短线，拆开配电箱、短接了断电保护器。冷藏室旁那扇无编号铁门亮起绿灯，走廊的监控画面一齐黑了下去。"
        return "配电箱上了铅封，线也被剪断过。没有吴基岩的工具和手艺，没人敢碰。"

    def resolve_use_ration():
        global stamina, items, last_event
        if not has_item("ration"):
            return "没有压缩饼干了。"
        items.remove("ration")
        stamina = min(stamina_max, stamina + 18)
        last_event = "食用压缩饼干：精力 +18"
        return "你咽下几块干硬的压缩饼干，力气回来了一些。（精力 +18）"

    # ---- 追逐判定 ----
    def resolve_chase(option):
        global stamina, alert, mask_progress, keli_coins, clues, items, last_event
        ch = store.current_char
        chance = 60
        cost = 6
        text = ""
        if option == "dash":
            chance, cost = 78, 12
            text = "你压低重心冲过走廊。"
        elif option == "slit":
            chance, cost = 85, 8
            text = "你侧身闪进墙体与柜子之间的狭缝。"
        elif option == "hide":
            chance, cost = 88, 5
            text = "你的存在感像被折起来一样淡了下去。"
        elif option == "blackout":
            chance, cost = 92, 6
            text = "你拉下配电箱的闸，走廊瞬间陷入黑暗。"
        elif option == "stare":
            chance, cost = 95, 4
            text = "你没有跑，也没有报出编号，只是站在原地让他核对名单。"
        elif option == "decode":
            chance, cost = 80, 6
            text = "你认出墙牌背面用红笔倒写的「退」字，反方向绕开。"
        elif option == "mint":
            chance, cost = 90, 0
            if has_item("mint"):
                items.remove("mint")
            text = "薄荷糖的凉意压住了呼吸声。"

        stamina -= cost
        roll = renpy.random.randint(1, 100)
        bonus = 8 if store.difficulty == "easy" else (-8 if store.difficulty == "nightmare" else 0)
        success = roll <= (chance + bonus)

        if success:
            alert = max(0, alert - 45)
            gain = min(4, max(0, (100 - keli_coins) // 5))
            keli_coins += gain
            if option == "stare":
                set_flag("stared_down_wxj")
            last_event = "脱身成功，警戒 -45"
            if option == "stare":
                return True, text + "他低头翻名单，没找到你的编号，带人往另一侧去了。"
            return True, text + "脚步声从身侧掠过，渐渐远去。" + ("（拾得可利币 +%d）" % gain if gain else "")
        else:
            lost = min(keli_coins, 4)
            keli_coins -= lost
            dp = mask_delta(10)
            mask_progress = min(100, mask_progress + dp)
            if clues:
                drop = clues.pop()
                lost_text = "，还弄丢了线索「%s」" % CLUES[drop][0]
            else:
                lost_text = ""
            last_event = "追逐失败：警戒 -20，归类度 +%d" % dp
            alert = max(0, alert - 20)
            return False, text + "但这一次慢了半拍。你被逼进死角，挣脱时丢了 %d 枚可利币%s。归类度 +%d。" % (lost, lost_text, dp)

    def final_ending():
        if has_flag("put_on_mask") or mask_progress >= 100:
            return "replace"
        if has_flag("rewrite_list") and core_clue_count() >= 5 and mask_progress < 60 and alive_count() == 6 and has_clue("remembered_gap") and has_clue("seventh_blank"):
            return "truth"
        if has_flag("invert_broadcast") and len(clues) >= 5 and mask_progress < 70 and alive_count() >= 4:
            return "awaken"
        if has_flag("leave_gate"):
            return "oblivion"
        return "drift"


# ============================================================
# 行动推进与每日循环
# ============================================================
label advance_action:
    $ ap -= 1
    $ phase = phase_from_ap(ap)
    $ wxj_alert = alert
    $ w1d3_phase = phase
    if alert >= 100:
        jump chase_event
    if stamina <= 0:
        jump exhausted_event
    if ap <= 0:
        jump night_event
    jump day_loop

label day_loop:
    show screen game_hud_reboot
    scene black
    with dissolve
    $ cur_short = CHARACTERS[current_char]["short"]
    "[day_name()] · [phase_name()]　剩余行动 [ap]/3"
    "[char_name(current_char)]「[cur_short]」主导中。"
    menu:
        "今天要做什么？"

        "🏫 教学楼区":
            jump zone_academic
        "🏠 生活区":
            jump zone_living
        "⚽ 运动区":
            jump zone_sports
        "🏁 前院与校门":
            jump zone_front
        "🌳 后庭与氛围地点":
            jump zone_ambient

        "🔍 查阅线索档案":
            call screen clue_archive_screen
            jump day_loop

        "🎭 编排当日主导" if (day >= 2 and not roster_used and alive_count() > 1):
            jump roster_select

        "🛒 前往记忆集市" if day >= 4 and has_flag("market_open"):
            jump market_loop

        "📖 解读合同红字（颜嘉辰）" if (has_clue("doc_contract") and not has_clue("contract_truth")):
            $ last_event = resolve_decode()
            "[last_event]"
            jump advance_action

        "⚡ 恢复地下供电 / 切断监控（吴基岩）" if (not has_flag("underground_open") and has_item("short_wire")):
            $ last_event = resolve_restore_power()
            "[last_event]"
            jump advance_action

        "🍪 吃压缩饼干" if has_item("ration"):
            $ last_event = resolve_use_ration()
            "[last_event]"
            jump day_loop

        "🛏 结束今天，回宿舍":
            $ ap = 0
            jump night_event

# ---- 区域菜单 ----
label zone_academic:
    menu:
        "教学楼区 — 去哪儿？"
        "📚 本班教室（剪报）" if not has_clue("doc_newspaper"):
            jump do_classroom
        "🚪 二楼锁闭教室（需章文汇）" if not has_clue("student_list"):
            jump do_classroom_2f
        "📻 校园广播室（工作日志）" if not has_clue("broadcast_log"):
            jump do_broadcast
        "🏢 校长办公室（需行政楼钥匙）":
            jump do_office
        "🔙 返回":
            jump day_loop

label do_classroom:
    scene classroom_day
    with fade
    $ r = resolve_location("classroom")
    "[r[1]]"
    jump advance_action

label do_classroom_2f:
    scene classroom_after
    with fade
    $ r = resolve_location("classroom_2f")
    "[r[1]]"
    jump advance_action

label do_broadcast:
    scene broadcast_room
    with fade
    $ r = resolve_location("broadcast")
    "[r[1]]"
    if has_clue("broadcast_log") and day >= 4:
        menu:
            "调音台上的红色按钮罩着塑料盖。备注写着「面具模式：长按三秒」。"
            "记下操作备注并离开":
                "你把这行字背了下来。"
            "立刻长按红色按钮":
                jump red_button_press
    jump advance_action

label do_office:
    scene office_principal
    with fade
    $ r = resolve_location("office")
    "[r[1]]"
    jump advance_action

label zone_living:
    menu:
        "生活区 — 去哪儿？"
        "🍜 食堂后厨（干粮 / 纸条）":
            jump do_canteen
        "🧊 冷藏室铁柜（需储物柜钥匙）" if not has_clue("doc_contract"):
            jump do_cooler
        "🛏 宿舍楼（休息 / 拾遗）":
            jump do_dorm
        "🔙 返回":
            jump day_loop

label do_canteen:
    scene canteen_day
    with fade
    $ r = resolve_location("canteen")
    "[r[1]]"
    if not has_flag("underground_open"):
        menu:
            "冷藏室旁边有一扇没有编号的铁门，门缝里一丝蓝光。"
            "让吴基岩接电打开它" if current_char == "wjy":
                $ last_event = resolve_restore_power()
                "[last_event]"
            "先记下位置":
                "你把红圈的位置记在心里。"
    jump advance_action

label do_cooler:
    scene canteen_light
    with fade
    $ r = resolve_location("cooler")
    "[r[1]]"
    jump advance_action

label do_dorm:
    scene dorm_day
    with fade
    $ r = resolve_location("dorm")
    "[r[1]]"
    jump advance_action

label zone_sports:
    menu:
        "运动区 — 去哪儿？"
        "🚩 操场旗杆（刻字）" if not has_clue("carved_help"):
            jump do_playground
        "🎒 看台下方（旧书包 / 照片）" if not has_clue("old_photo"):
            jump do_stands
        "🔙 返回":
            jump day_loop

label do_playground:
    scene playground
    with fade
    $ r = resolve_location("playground")
    "[r[1]]"
    jump advance_action

label do_stands:
    scene playground
    with fade
    $ r = resolve_location("stands")
    "[r[1]]"
    jump advance_action

label zone_front:
    menu:
        "前院 — 去哪儿？"
        "🚔 保安室（2011 档案）" if not has_clue("security_archive"):
            jump do_security
        "🗺 保安室抽屉 / 手绘平面图" if not has_clue("school_map"):
            jump do_security_map
        "🚪 校门（观察封锁）":
            jump do_gate
        "🕳 地下广播台（需供电+平面图）":
            jump do_underground
        "🔙 返回":
            jump day_loop

label do_security:
    scene security_room
    with fade
    $ r = resolve_location("security")
    "[r[1]]"
    jump advance_action

label do_security_map:
    scene security_room
    with fade
    $ r = resolve_location("security")
    if not has_clue("school_map"):
        $ add_clue("school_map")
        "你拉开桌面抽屉，展开手绘平面图。冷藏室旁被红笔圈出一处无编号入口：「通往底下」。（获得线索「手绘平面图」）"
    "[r[1]]"
    jump advance_action

label do_gate:
    scene gate_day
    with fade
    $ cost = action_cost(5)
    $ stamina -= cost
    $ alert = min(100, alert + alert_delta(12))
    "铁栅栏外是灰蒙蒙的马路。两个黑衣人站在门内，像两尊雕塑。「学生不允许离开校园。」"
    "你记住了哨位轮换的间隙。（精力 -[cost]，警戒上升）"
    jump advance_action

label do_underground:
    scene broadcast_room
    with fade
    $ r = resolve_location("underground")
    "[r[1]]"
    jump advance_action

label zone_ambient:
    menu:
        "后庭与校园角落 — 去哪儿？"
        "🔬 实验楼":
            jump do_ambient_0
        "🏀 篮球场":
            jump do_ambient_1
        "🌸 后花园":
            jump do_ambient_2
        "🏁 集合广场":
            jump do_ambient_3
        "🚪 后门":
            jump do_ambient_4
        "🔙 返回":
            jump day_loop

label do_ambient_0:
    scene building_day with fade
    $ last_event = resolve_ambient(0)
    "[last_event]"
    jump advance_action

label do_ambient_1:
    scene playground with fade
    $ last_event = resolve_ambient(1)
    "[last_event]"
    jump advance_action

label do_ambient_2:
    scene dorm_moon with fade
    $ last_event = resolve_ambient(2)
    "[last_event]"
    jump advance_action

label do_ambient_3:
    scene gate_morning with fade
    $ last_event = resolve_ambient(3)
    "[last_event]"
    jump advance_action

label do_ambient_4:
    scene gate_night with fade
    $ last_event = resolve_ambient(4)
    "[last_event]"
    jump advance_action

# ---- 角色编排 ----
label roster_select:
    scene black
    with dissolve
    "白天行动由谁主导？各人的本事不一样：有人钻得进窗缝，有人认得旧批文，有人会修电，有人走路没声音。"
    menu:
        "选择当日主导："
        "章文汇 · 瘦小钻缝（进二楼锁闭教室）" if alive["zwh"]:
            $ current_char = "zwh"
            $ trust["zwh"] += 1
        "徐宏浩 · 体育生体能（精力 -2）" if alive["xhh"]:
            $ current_char = "xhh"
            $ trust["xhh"] += 1
        "颜嘉辰 · 认得旧校务红批（读档案）" if alive["yjc"]:
            $ current_char = "yjc"
            $ trust["yjc"] += 1
        "吴基岩 · 会修电（复电 / 断监控）" if alive["wjy"]:
            $ current_char = "wjy"
            $ trust["wjy"] += 1
        "劳答 · 贴墙走（警戒增幅 -30%）" if alive["ld"]:
            $ current_char = "ld"
            $ trust["ld"] += 1
        "仍由吕闻强 · 临时学籍（不记名）主导" if alive["lv"]:
            $ current_char = "lv"
    $ roster_used = True
    "[char_name(current_char)]接过了这一天的主导权。"
    jump day_loop

# ---- 记忆集市 ----
label market_loop:
    scene canteen_dusk
    with fade
    show kelibao_normal at sprite_center
    with dissolve
    kelibao "欢迎光临。这是校务管理委员会的代金票兑换点，只认票，不认人——其实也认，每一笔都要登记。"
    kelibao "可利币：[keli_coins]　登记进度：[mask_progress]/100"
    if current_char == "lv":
        "（吕闻强递出票时，柜台翻遍登记本也没找到他的学籍条目，只好摆摆手让他拿走。）"
    else:
        "（每换一样东西，登记本上关于你的那一栏就更长一点。）"
    menu:
        "要换点什么？"
        "🍪 压缩饼干 · 3 币":
            $ ok, msg = resolve_buy(MARKET[0])
            "[msg]"
            jump market_loop
        "🍬 薄荷糖 · 4 币":
            $ ok, msg = resolve_buy(MARKET[1])
            "[msg]"
            jump market_loop
        "🔑 储物柜钥匙 · 5 币":
            $ ok, msg = resolve_buy(MARKET[2])
            "[msg]"
            jump market_loop
        "🔑 行政楼钥匙 · 6 币":
            $ ok, msg = resolve_buy(MARKET[3])
            "[msg]"
            jump market_loop
        "📄 记忆碎片：广播站日志 · 9 币":
            $ ok, msg = resolve_buy(MARKET[4])
            "[msg]"
            jump market_loop
        "📄 记忆碎片：2011 档案 · 9 币":
            $ ok, msg = resolve_buy(MARKET[5])
            "[msg]"
            jump market_loop
        "🔙 离开集市":
            "你退出了集市。柜台后的可利宝朝你挥了挥手，笑容里没有人的温度。"
            jump advance_action

# ---- 警戒满：追逐 ----
label chase_event:
    stop music
    scene corridor_night
    with vpunch
    show wxj angry at sprite_center
    wxj "[char_name(current_char)]——别跑。"
    "吴旋吉堵在走廊尽头。他的影子被应急灯拉得很长。"
    menu:
        "怎么脱身？"
        "💨 靠体能硬冲过去（徐宏浩 · 精力 -12）" if current_char == "xhh":
            $ ok, msg = resolve_chase("dash")
        "🕳 从通风百叶钻进夹缝（章文汇 · 精力 -8）" if current_char == "zwh":
            $ ok, msg = resolve_chase("slit")
        "🌑 贴墙退进监控盲区（劳答 · 精力 -5）" if current_char == "ld":
            $ ok, msg = resolve_chase("hide")
        "⚡ 拉开配电箱闸刀（吴基岩 · 精力 -6）" if current_char == "wjy":
            $ ok, msg = resolve_chase("blackout")
        "👁 站着不动，让他核对名单（吕闻强 · 精力 -4）" if current_char == "lv":
            $ ok, msg = resolve_chase("stare")
        "📖 认出墙牌背面的倒写红批（颜嘉辰 · 精力 -6）" if current_char == "yjc":
            $ ok, msg = resolve_chase("decode")
        "🍬 含住薄荷糖屏住呼吸" if has_item("mint"):
            $ ok, msg = resolve_chase("mint")
    "[msg]"
    if mask_progress >= 100:
        jump character_down
    play music "suhuan1.mp3" fadein 2.0 loop
    jump advance_action

# ---- 精力耗尽 ----
label exhausted_event:
    scene dorm_night
    with fade
    "腿像灌了铅。你跌跌撞撞回到宿舍，连鞋都没脱就倒在床上。"
    "登记表上，协议替你多记了一笔。"
    $ stamina = max(10, stamina_max // 2)
    $ keli_coins = max(0, keli_coins - 3)
    $ mask_progress = min(100, mask_progress + mask_delta(8))
    $ ap = 0
    $ alert = max(0, alert - 25)
    $ last_event = "精力耗尽：损失 3 币，归类度上升，强制结束今日"
    "（精力恢复至半满，可利币 -3，归类度 +[mask_delta(8)]）"
    if mask_progress >= 100:
        jump character_down
    jump night_event

# ---- 被协议归类 / 角色退场 ----
label character_down:
    $ down_name = char_name(current_char)
    $ alive[current_char] = False
    scene black
    with fade
    show mask_principal at sprite_center
    with vpunch
    mask "[down_name]……已归类。第六人格拼合完成度上升。"
    "床铺空了。名单上，[down_name]的名字被轻轻划去。"
    if alive_count() <= 0:
        jump end_consumed
    jump character_switch

label character_switch:
    scene black with fade
    "你还能继续。换一个人，换一种活法。"
    menu:
        "接任者："
        "章文汇 · 瘦小钻缝" if alive["zwh"]:
            $ current_char = "zwh"
        "徐宏浩 · 体育生体能" if alive["xhh"]:
            $ current_char = "xhh"
        "颜嘉辰 · 旧校务红批" if alive["yjc"]:
            $ current_char = "yjc"
        "吴基岩 · 会修电" if alive["wjy"]:
            $ current_char = "wjy"
        "劳答 · 贴墙走" if alive["ld"]:
            $ current_char = "ld"
        "吕闻强 · 临时学籍" if alive["lv"]:
            $ current_char = "lv"
    $ alert = 20
    $ mask_progress = min(80, mask_progress - 15)
    $ stamina = stamina_max
    "[char_name(current_char)]接过了你的位置。线索还在，故事换个视角继续。"
    jump night_event

# ---- 夜间事件分派 ----
label night_event:
    show screen game_hud_reboot
    if day == 3:
        jump night_d3
    elif day == 4:
        jump night_d4
    elif day == 5:
        jump night_d5
    elif day == 6:
        jump night_d6
    elif day >= 7:
        jump day7_finale
    else:
        jump next_day

label next_day:
    scene black
    with fade
    $ day += 1
    $ ap = 3
    $ phase = 0
    $ roster_used = False
    $ stamina = stamina_max
    $ alert = max(0, alert - 20)
    $ wxj_alert = alert
    $ w1d3_phase = 0
    "—— 第 [day] 天 ——"
    if day == 3:
        jump day3_morning
    elif day == 4:
        jump day4_morning
    elif day == 5:
        jump day5_morning
    elif day == 6:
        jump day6_morning
    elif day >= 7:
        jump day7_morning
    return

# ---- 红色按钮（关键高危操作）----
label red_button_press:
    scene broadcast_room
    with vpunch
    "你按住红色按钮。三秒。全校喇叭同时发出一声尖锐的电流啸叫。"
    if current_char == "wjy" and has_flag("cameras_off") and (has_clue("broadcast_log") or has_clue("contract_truth")):
        $ set_flag("invert_broadcast")
        $ mask_progress = min(99, mask_progress + mask_delta(12))
        "广播没有播报「归档」，而是倒放出了十五年前的名字。"
        "走廊尽头，吴旋吉僵在原地——喇叭里念出的，是名单上根本不该再出现的名字。（已反转广播指向）"
    else:
        $ mask_progress = min(100, mask_progress + mask_delta(30))
        $ set_flag("put_on_mask")
        "你不懂这套设备的真正顺序。喇叭里传出的不是反转，而是点名。"
        "白面具从桌子后面缓缓浮起，朝你伸出手。（归类度急剧上升）"
        if mask_progress >= 100:
            jump character_down
    jump advance_action

# ---- 结局判定 ----
label ending_route:
    hide screen game_hud_reboot
    $ ending = final_ending()
    if ending == "truth":
        jump end_truth
    elif ending == "awaken":
        jump end_awaken
    elif ending == "replace":
        jump end_replace
    elif ending == "oblivion":
        jump end_oblivion
    else:
        jump end_drift
