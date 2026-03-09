import pulp

from collections import defaultdict
from schedule.models.base_model import *
from schedule.models.class_model import *
from schedule.models.teacher_model import *
from schedule.constants import WEEK, PERIOD, VALID_STATUS, STUDENT_GRADES
from dataclasses import dataclass


@dataclass
class InputData:
    period: dict
    time_slots: list
    homeroom: list
    sp_room: list
    meeting_list: list
    meeting_dict: dict
    team_list: list
    team_dict: dict
    major_slots: list
    s_d_cred_r_slot: dict
    all_teachers: list
    combined_class_slots: list
    combined_subjects_list: list
    disable_class_slots: list
    fulltime_teachers: list
    shorttime_teachers: list
    parttime_teachers: list
    gcd_t_dict: dict
    gcd_r_dict: dict


class InputLoader:
    """Djangoモデルから InputData を組み立てるクラス"""

    @staticmethod
    def load():
        # ===== 1) period の生成（曜日→コマ）=====

        period = defaultdict(list)
        time_slots = [
            (d.day, d.period) for d in Timetable.objects.filter(status__in=VALID_STATUS)
        ]
        time_slots_count = Timetable.objects.filter(status__in=VALID_STATUS).count()
        for w, p in time_slots:
            period[w].append(p)

        # ===== 2) homeroom=====
        homeroom = [(d.day, d.period) for d in Timetable.objects.filter(status="H")]
        count = len(homeroom)
        if count == 0:
            raise ValueError("ホームルーム（H）を1つ入力してください。")
        if count > 1:
            raise ValueError("ホームルーム（H）の入力は1つのみです。")

        # ===== 3) sp_room =====
        sp_room = [r.sp_room for r in SpecialRoom.objects.all().order_by("id")]
        if not sp_room:
            raise ValueError("特別教室が未入力です。入力してください。")
        if len(sp_room) != len(set(sp_room)):
            raise ValueError("特別教室に重複があります。修正してください。")

        # ===== 5) meeting_dict / team_dict =====
        meeting_dict = Meeting_Member.as_dict()
        if not meeting_dict:
            raise ValueError("会議が未入力です。入力してください。")
        meeting_list = meeting_dict.keys()

        team_dict = Team_Member.as_dict()
        if not team_dict:
            raise ValueError("チームが未入力です。入力してください。")
        team_list = team_dict.keys()

        # ===== 6) 課程・コース情報 =====
        major_slots, s_d_cred_r_slot = BaseCourse.get_class_and_subject_slots(
            [Grade1_Course, Grade2_Course, Grade3_Course, Teacher_Course]
        )

        if not major_slots:
            raise ValueError("課程情報が未入力です。入力してください。")

        if not s_d_cred_r_slot:
            raise ValueError("科目・単位・教室情報が未入力です。入力してください。")

        # ===== 7) 教員リスト =====
        fulltime_teachers = [t.name for t in Fulltime.objects.all().order_by("id")]
        if not fulltime_teachers:
            raise ValueError("教諭・常勤講師が未登録です。")
        shorttime_teachers = [t.name for t in Shorttime.objects.all().order_by("id")]
        if not shorttime_teachers:
            raise ValueError("時短講師が未登録です。")
        parttime_teachers = [t.name for t in Parttime.objects.all().order_by("id")]
        if not parttime_teachers:
            raise ValueError("非常勤講師が未登録です。")
        all_teachers = fulltime_teachers + shorttime_teachers + parttime_teachers
        # ===== 重複チェック =====
        if len(all_teachers) != len(set(all_teachers)):
            raise ValueError("教員名に重複があります。修正してください。")

        # ===== 8) 合同授業 =====
        combined_class_slots = Combined_Class.get_slots()
        combined_subjects_list = Combined_Class.get_subject_list()

        def get_all_teachers():
            return (
                list(Fulltime.objects.all())
                + list(Shorttime.objects.all())
                + list(Parttime.objects.all())
            )

        # ===== 9) disable_class =====
        def rebuild_class_disable():
            disables = []

            for teacher in get_all_teachers():
                for day in WEEK:
                    for period in PERIOD:
                        field = f"{day}_{period}"
                        value = getattr(teacher, field, None)

                        if value == "✕":
                            disables.append(
                                Class_Disable(
                                    teacher=teacher.name,
                                    day=day,
                                    period=period,
                                )
                            )
            Class_Disable.objects.all().delete()
            Class_Disable.objects.bulk_create(disables)

        rebuild_class_disable()
        disable_class_slots = {
            (d.day, d.period, d.teacher) for d in Class_Disable.objects.all()
        }

        def assigned_teacher_dict():
            result = defaultdict(list)

            for obj in AssignedTeacher.objects.all():
                key = (obj.grade, obj.class_no, obj.discipline)
                result[key].append(obj.teacher)

            return dict(result)

        gcd_t_dict = assigned_teacher_dict()

        def assigned_room_dict():
            result = defaultdict(list)

            for obj in AssignedRoom.objects.all():
                key = (obj.grade, obj.class_no, obj.discipline)
                result[key].append(obj.room)

            return dict(result)

        gcd_r_dict = assigned_room_dict()

        for g, _, crs in major_slots:
            cred_count = 0
            for _, _, cred, _ in s_d_cred_r_slot[(g, crs)]:
                cred_count += cred
            if g in STUDENT_GRADES and cred_count != time_slots_count:
                msg = f"総授業コマ数と{g}学年{crs}課程の実施単位数が一致しません\n"
                raise ValueError(msg)
            elif g == 0 and cred_count > time_slots_count:
                msg = "教員の会議実施数が総授業コマ数を超過してます\n"
                raise ValueError(msg)

        # ======= InputData を作って返す =======
        return InputData(
            period=period,
            time_slots=time_slots,
            homeroom=homeroom,
            sp_room=sp_room,
            meeting_dict=meeting_dict,
            meeting_list=meeting_list,
            team_dict=team_dict,
            gcd_t_dict=gcd_t_dict,
            gcd_r_dict=gcd_r_dict,
            team_list=team_list,
            major_slots=major_slots,
            s_d_cred_r_slot=s_d_cred_r_slot,
            fulltime_teachers=fulltime_teachers,
            shorttime_teachers=shorttime_teachers,
            parttime_teachers=parttime_teachers,
            all_teachers=all_teachers,
            combined_class_slots=combined_class_slots,
            combined_subjects_list=combined_subjects_list,
            disable_class_slots=disable_class_slots,
        )


def create_model(input_data):
    model = pulp.LpProblem("Timetable", pulp.LpMinimize)

    A = pulp.LpVariable.dicts("A", (input_data.time_slots, ...), cat="Binary")

    return model, {"A": A}
