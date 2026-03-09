
from schedule.models.base_model import *
from schedule.models.class_model import *
from schedule.models.teacher_model import *

def base_check():
    TEACHER_MODELS = (FullTime, ShortTime, PartTime)
    # 例：最低限の初期設定があるか
    return any(model.objects.exists() for model in TEACHER_MODELS)

def teacher_check():
    # 学年のクラス数と担任数が一致しているか
    return Fulltime.objects.exists()

def class_check():
    # 各クラスの単位数が妥当か
    return True

def timetable_check():
    # 最適化が成功しているか
    return True

def check_inputs():
    progress = {
        "base_checked": False,
        "teacher_checked": False,
        "class_checked": False,
        "timetable_checked": False,
    }

    # ① base
    if not base_check():
        return progress
    progress["base_checked"] = True

    # ② teacher
    if not teacher_check():
        return progress
    progress["teacher_checked"] = True

    # ③ class
    if not class_check():
        return progress
    progress["class_checked"] = True

    # ④ timetable
    if not timetable_check():
        return progress
    progress["timetable_checked"] = True

    return progress