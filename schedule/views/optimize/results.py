import pulp

from schedule.views.optimize.variables import InputLoader


def check_results(vars, model):
    input_data = InputLoader.load()

    # 変数は input_data.xxx で参照
    time_slots = input_data.time_slots
    sp_room = input_data.sp_room
    major_slots = input_data.major_slots
    s_d_cred_r_slot = input_data.s_d_cred_r_slot
    all_teachers = input_data.all_teachers
    lesson = vars["lesson"]
    teach = vars["teach"]
    room = vars["room"]

    has_lesson = True
    has_teach = True
    has_room = True

    def is_binary_variable(var):
        return var.value() in {0, 1, None}

    for w, p in time_slots:
        # lesson の不備チェック
        for g, cls, crs in major_slots:
            for _, disc, _, _ in s_d_cred_r_slot[(g, crs)]:
                has_lesson &= is_binary_variable(lesson[w, p, g, cls, disc])

        # teach の不備チェック
        for t in all_teachers:
            has_teach &= is_binary_variable(teach[w, p, t])

        # room の不備チェック
        for r in sp_room:
            has_room &= is_binary_variable(room[w, p, r])

    if has_lesson and has_teach and has_room:
        pass
    else:
        if not has_lesson:
            error_type = "曜日、時限、学年、組、授業"
        elif not has_teach:
            error_type = "曜日、時限、教員"
        elif not has_room:
            error_type = "曜日、時限、特別教室"

        hints = [
            "Hint:合同授業、チーム、会議の制約が強すぎると編成が難しくなります",
            "→最初は合同授業、チーム、会議の制約を弱めて正しく通るか試してみてください",
            "Hint:会議の参加者を確認してください。特に時短講師が教科会、分掌会に参加すると強い制約が課されることになります",
            "→会議において時短講師は赤いセルで出力されます。それを参考に制約を弱めてみましょう。",
            "Hint:教諭・常勤講師のコマ数は一日に２以上５以下で設定してます",
            "→教諭・常勤で各教員のコマ数を確認してください",
            "Hint:時短講師、非常勤講師の休み数が総コマ数より多いと正しく最適化できません",
            "→時短講師、非常勤講師で休み数が総コマ数より多くないか確認してください。",
        ]

        msg = (
            "整合性に問題が見つかりました。\n"
            f"【不備箇所】{error_type}\n\n"
            "以下の Hint を参考に Excel を再編成してください。\n\n" + "\n".join(hints)
        )
        raise ValueError(msg)

    if pulp.LpStatus[model.status] != "Optimal":
        msg = (
            "時間割の最適化に失敗しました。\n"
            "制約条件が厳しすぎる可能性があります。\n"
            "教員配置・教科数・時間数を確認してください。"
        )
        raise ValueError(msg)
