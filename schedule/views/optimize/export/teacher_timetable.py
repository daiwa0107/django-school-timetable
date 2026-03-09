import pandas as pd

from schedule.constants import WEEK, TEACHER_LABELS


def export_teacher_timetable(writer, vars, input_data):

    lesson = vars["lesson"]
    teach = vars["teach"]

    week = WEEK

    time_slots = input_data.time_slots
    meeting_dict = input_data.meeting_dict
    meeting_list = input_data.meeting_list
    team_dict = input_data.team_dict
    team_list = input_data.team_list
    all_teachers = input_data.all_teachers
    major_slots = input_data.major_slots
    s_d_cred_r_slot = input_data.s_d_cred_r_slot
    combined_class_slots = input_data.combined_class_slots
    gcd_t_dict = input_data.gcd_t_dict

    def update_timetable(t, timetable_df, w, p, g, c, d, dup_count):
        if dup_count >= 2:
            is_duplicate = False
            for _, d_piv, g_piv, comb_head, comb_lst in combined_class_slots:
                for c_piv in comb_head + comb_lst:
                    if g == g_piv and c == c_piv and d == d_piv:
                        is_duplicate = True
                        break
                if is_duplicate:
                    break

            if is_duplicate:
                msg = (
                    "教員の担当が重複しています。\n"
                    f"【教員】{t}先生\n"
                    f"【曜日】{w}\n"
                    f"【時限】{p}限\n"
                    f"【重複内容】\n"
                    f"  - {g_piv}年{c_piv}組：{d_piv}\n"
                    f"  - {g}年{c}組：{d}\n\n"
                    "インポートした Excel の設定を確認してください。"
                )
                raise ValueError(msg)

        timetable_df.loc[f"{p}限", w] = d
        timetable_df.loc[f"{p}限_クラス", w] = f"{g}-{c}"

        dup_count += 1
        return timetable_df, dup_count

    def export_teacher_sheet(t):
        timetable_df = pd.DataFrame(index=TEACHER_LABELS, columns=week)
        for w, p in time_slots:
            dup_count = 0
            for g, c, crs in major_slots:
                for _, d, _, _ in s_d_cred_r_slot[(g, crs)]:
                    if lesson[w, p, g, c, d].value() == 1.0:
                        try:
                            # 単独担当の確認
                            t_assigned = gcd_t_dict.get((g, c, d), None)
                            t_assigned = t_assigned[0]
                            if t == t_assigned and teach[w, p, t].value() == 1.0:
                                timetable_df, dup_count = update_timetable(
                                    t, timetable_df, w, p, g, c, d, dup_count
                                )
                                continue

                            # 会議とチームをまとめて処理
                            check_dicts = [
                                (meeting_list, meeting_dict),
                                (team_list, team_dict),
                            ]
                            for key_list, key_dict in check_dicts:
                                for key in key_list:
                                    if key == t_assigned and t in key_dict.get(key, []):
                                        timetable_df, dup_count = update_timetable(
                                            t,
                                            timetable_df,
                                            w,
                                            p,
                                            g,
                                            c,
                                            d,
                                            dup_count,
                                        )
                                        continue

                            # 合同クラスの出力名を処理
                            for (
                                _,
                                d_piv,
                                g_piv,
                                comb_head,
                                comb_lst,
                            ) in combined_class_slots:
                                for c_piv in comb_head + comb_lst:
                                    if g == g_piv and c == c_piv and d == d_piv:
                                        # 学年組を入れる
                                        timetable_df.loc[f"{p}限", w] = (
                                            f"{g}-"
                                            + "/".join(
                                                map(
                                                    lambda x: (
                                                        str(int(x))
                                                        if isinstance(x, float)
                                                        else str(x)
                                                    ),
                                                    comb_lst,
                                                )
                                            )
                                        )
                                        continue

                        except KeyError as e:
                            raise KeyError(
                                f"時間割（教員用）のExcel出力中に不正なキーが見つかりました: {e}"
                            )

        sheet_name = f"{t}先生"
        timetable_df.to_excel(writer, sheet_name=sheet_name)

    for t in all_teachers:
        export_teacher_sheet(t)
    return


if __name__ == "__main__":
    export_teacher_timetable()
