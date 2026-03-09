import pulp

from schedule.constants import WEEK, STUDENT_GRADES, ALL_SUBJECTS

from schedule.utils import to_zenkaku


def run_model(model, vars, input_data):
    lesson = vars["lesson"]
    teach = vars["teach"]
    room = vars["room"]

    week = WEEK
    student_grades = STUDENT_GRADES
    all_subjects = ALL_SUBJECTS

    period = input_data.period
    time_slots = input_data.time_slots
    homeroom = input_data.homeroom
    sp_room = input_data.sp_room
    meeting_dict = input_data.meeting_dict
    meeting_list = input_data.meeting_list
    team_dict = input_data.team_dict
    team_list = input_data.team_list
    major_slots = input_data.major_slots
    s_d_cred_r_slot = input_data.s_d_cred_r_slot
    fulltime_teachers = input_data.fulltime_teachers
    shorttime_teachers = input_data.shorttime_teachers
    parttime_teachers = input_data.parttime_teachers
    all_teachers = input_data.all_teachers
    combined_class_slots = input_data.combined_class_slots
    combined_subjects_list = input_data.combined_subjects_list
    disable_class_slots = input_data.disable_class_slots
    gcd_t_dict = input_data.gcd_t_dict

    #####################################授業制約#####################################

    # w曜日のp時限における第g学年c組では、必ず該当コースにあるdisc授業を1つ行う
    for w, p in time_slots:
        for g, c, m in major_slots:
            if g in student_grades:
                model += (
                    pulp.lpSum(
                        [
                            lesson[w, p, g, c, d]
                            for _, d, _, _ in s_d_cred_r_slot[(g, m)]
                        ]
                    )
                    == 1
                )
            else:
                # w曜日のp時限では、disc会議が1回以下行われる
                model += (
                    pulp.lpSum(
                        [
                            lesson[w, p, g, c, d]
                            for _, d, _, _ in s_d_cred_r_slot[(g, m)]
                        ]
                    )
                    <= 1
                )

    # 科目discは1週間のうち必要単位数だけ行う
    for g, c, m in major_slots:
        for _, d, cred, _ in s_d_cred_r_slot[(g, m)]:
            model += pulp.lpSum([lesson[w, p, g, c, d] for w, p in time_slots]) == cred

    # HRについて
    for w, p in homeroom:
        # HRの指定曜日時限で各学年でLTが行われる。
        for g, c, m in major_slots:
            if g in student_grades:
                d = f"学級活動{to_zenkaku(g)}"
                model += lesson[w, p, g, c, d] == 1
            else:
                # HRの指定曜日時限では会議は行わない。
                for _, d, _, _ in s_d_cred_r_slot[(g, m)]:
                    model += lesson[w, p, g, c, d] == 0

    # w曜日に第g学年c組で教科sの授業が行われる際

    for w in week:
        for g, c, m in major_slots:
            if g in student_grades:
                for piv_subj in all_subjects:
                    credit_sum = 0
                    disc_list = []
                    for subj, d, cred, _ in s_d_cred_r_slot[(g, m)]:
                        if piv_subj == subj:
                            credit_sum += cred
                            disc_list.append(d)
                    # 教科の総単位数が5以下なら各曜日で授業が行われる回数は1回以下である
                    if credit_sum <= 5:
                        model += (
                            pulp.lpSum(
                                [
                                    lesson[w, p, g, c, d]
                                    for d in disc_list
                                    for p in period[w]
                                ]
                            )
                            <= 1
                        )
                    # 教科の総単位数が5より大きいなら各週に必ず1つはその教科の授業があり、1つの曜日に2つその教科を行う場合は2コマ以上間隔をあける
                    else:
                        model += (
                            pulp.lpSum(
                                [
                                    lesson[w, p, g, c, d]
                                    for d in disc_list
                                    for p in period[w]
                                ]
                            )
                            >= 1
                        )
                        model += (
                            pulp.lpSum(
                                [
                                    lesson[w, p, g, c, d]
                                    for d in disc_list
                                    for p in [1, 2]
                                ]
                            )
                            <= 1
                        )
                        model += (
                            pulp.lpSum(
                                [
                                    lesson[w, p, g, c, d]
                                    for d in disc_list
                                    for p in period[w][4:]
                                ]
                            )
                            <= 1
                        )

    #####################################x→y,x→wへの関数変換#####################################

    def add_room_constraints(model, r, w, p, g, c, d, rooms):
        """
        rooms: [] | [room1] | [room1, room2]
        """
        if not rooms:
            return

        r = rooms[0]
        room[w, p, r] += lesson[w, p, g, c, d]

        for sub_r in rooms[1:]:
            model += room[w, p, r] == room[w, p, sub_r]

    for g, c, m in major_slots:
        for subj, d, _, r in s_d_cred_r_slot[(g, m)]:
            t = gcd_t_dict[(g, c, d)]
            t = t[0]
            for w, p in time_slots:
                try:
                    if g in STUDENT_GRADES:
                        if t in team_list:  # tが合同教員チームなら
                            if (
                                (g, d) in combined_subjects_list
                            ):  # 合同教員チームかつ他クラス合同科目なら
                                for slot in combined_class_slots:
                                    disc_piv = slot["discipline"]
                                    g_piv = slot["grade"]
                                    comb_h = slot["combined_class_1"]
                                    comb_l = slot["combined_class_list"]
                                    if g == g_piv and c == comb_h and d == disc_piv:
                                        for team_member in team_dict[t]:
                                            teach[w, p, team_member] += lesson[
                                                w, p, g, c, d
                                            ]
                                        for comb_rest in comb_l:
                                            model += (
                                                lesson[w, p, g, comb_h, d]
                                                == lesson[w, p, g, comb_rest, d]
                                            )
                                        add_room_constraints(
                                            model, room, w, p, g, c, d, r
                                        )
                            # 合同教員チームではあるが、他クラス合同科目ではない
                            else:
                                for team_member in team_dict[t]:
                                    teach[w, p, team_member] += lesson[w, p, g, c, d]
                                add_room_constraints(model, room, w, p, g, c, d, r)
                        else:  # tが1人の教員の場合
                            teach[w, p, t] += lesson[w, p, g, c, d]
                            add_room_constraints(model, room, w, p, g, c, d, r)
                    elif t in meeting_list:  # tが会議名なら
                        for meeting_member in meeting_dict[t]:
                            teach[w, p, meeting_member] += lesson[w, p, g, c, d]
                        add_room_constraints(model, room, w, p, g, c, d, r)
                    else:
                        raise KeyError

                except KeyError:
                    if t is None:
                        msg = f"{g}学年{c}組で{d}を授業する教員が設定されていません"
                    else:
                        msg = (
                            f"{g}学年{c}組で{d}を授業する教員"
                            f"{t}先生の設定を確認してください"
                        )

                    raise KeyError(msg)

    #####################################教員の制約#####################################

    # 1人の教員が同日同時限に行える授業は1つ
    for w, p in time_slots:
        for t in all_teachers:
            model += teach[w, p, t] <= 1

    for w in week:
        # 教諭・常勤は一日の稼働コマは2以上5以下である
        for t in fulltime_teachers:
            model += pulp.lpSum([teach[w, p, t] for p in period[w]]) <= 5
            model += pulp.lpSum([teach[w, p, t] for p in period[w]]) >= 0
            # 教諭・常勤は3限か4限のどちらかは空きコマにする
            model += teach[w, 3, t] + teach[w, 4, t] <= 1
        # 時短・非常勤は1日の稼働コマは0以上6以下である
        for t in shorttime_teachers + parttime_teachers:
            model += pulp.lpSum([teach[w, p, t] for p in period[w]]) <= 6
            model += pulp.lpSum([teach[w, p, t] for p in period[w]]) >= 0

    # 時短勤務や非常勤講師の都合の悪い$w$曜日の$p$時限は、授業を入れない
    for w, p, t in disable_class_slots:
        model += teach[w, p, t] == 0

    # ####################################特別教室の制約#####################################

    # 各特別教室は各曜日時限に1つの授業しか使えない
    for w, p in time_slots:
        for r in sp_room:
            model += room[w, p, r] <= 1

    return model
