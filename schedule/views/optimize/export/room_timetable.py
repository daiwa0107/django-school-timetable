import pandas as pd

from schedule.views.optimize.variables import InputLoader
from schedule.constants import WEEK, CLASS_LABELS


def export_room_timetable(writer, solution_vars, input_data):

    lesson = solution_vars["lesson"]
    room = solution_vars["room"]

    week = WEEK
    input_data = InputLoader.load()

    time_slots = input_data.time_slots
    sp_room = input_data.sp_room
    major_slots = input_data.major_slots
    s_d_cred_r_slot = input_data.s_d_cred_r_slot
    gcd_t_dict = input_data.gcd_t_dict
    gcd_r_dict = input_data.gcd_r_dict

    def export_room_sheet(r):
        timetable_df = pd.DataFrame(index=CLASS_LABELS, columns=week)
        for w, p in time_slots:
            for g, c, m in major_slots:
                for _, d, _, _ in s_d_cred_r_slot[(g, m)]:
                    if (
                        r == gcd_r_dict.get((g, c, d), None)
                        and room[w, p, r].value() == 1.0
                        and lesson[w, p, g, c, d].value() == 1.0
                    ):
                        r = r[0]
                        try:
                            timetable_df.loc[f"{p}限", w] = d
                            timetable_df.loc[f"{p}限_担当", w] = gcd_t_dict.get(
                                (g, c, d)
                            )
                        except KeyError as e:
                            raise KeyError(
                                f"時間割（特別教室）のExcel出力中に不正なキーが見つかりました: {e}"
                            )

        sheet_name = f"{r}"
        timetable_df.to_excel(writer, sheet_name=sheet_name)

    for r in sp_room:
        export_room_sheet(r)
    return


if __name__ == "__main__":
    export_room_timetable()
