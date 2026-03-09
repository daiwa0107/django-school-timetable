from schedule.constants import GENERAL_SUBJECTS_DICT,SPECIALITY_SUBJECTS_DICT
from schedule.models.base_model import *
from schedule.models.class_model import *
from schedule.models.teacher_model import *

MODEL_MAP = {
    # 教員の勤務形態
    "fulltime": {
        "model": Fulltime,
        'page_title': '教諭・常勤講師',
    },
    "shorttime": {
        "model": Shorttime,
        'page_title': '時短講師',
    },
    "parttime": {
        "model": Parttime,
        'page_title': '非常勤講師',
    },

    # 学年別クラス情報
    "grade1_class": {
        "model": Grade1_Class,
        "course_model": Grade1_Course,
        'page_title': '１年履修 ',
        "grade": 1,
    },
    "grade2_class": {
        "model": Grade2_Class,
        "course_model": Grade2_Course,
        'page_title': '２年履修 ',
        "grade": 2,
    },
    "grade3_class": {
        "model": Grade3_Class,
        "course_model": Grade3_Course,
        'page_title': '３年履修 ',
        "grade": 3,
    },
    "teacher_class": {
        "model": Teacher_Class,
        'page_title': '教員履修',
        "grade": 0,
    },

    # 学年別課程情報
    'teacher_course': {
        'model': Teacher_Course,
        'page_title': '教員課程',
        'grade': 0,
    },
    'grade1_course': {
        'model': Grade1_Course,
        'page_title': '１年課程',
        'grade': 1,
    },
    'grade2_course': {
        'model': Grade2_Course,
        'page_title': '２年課程',
        'grade': 2,
    },
    'grade3_course': {
        'model': Grade3_Course,
        'page_title': '３年課程',
        'grade': 3,
    },

    # 校務分掌関連
    'duties': {
        'model': Duties,
        'page_title': '校務分掌',
        'management_detail': 'duties',
        "placeholders": ["教務部", "進路部", "生活指導部", "図書部"],
    },
        'timetable': {
        'model': Timetable,
        'page_title': '時限',
        'management_detail': 'timetable',
        
    },
    'chief': {
        'model': Chief,
        'page_title': '主任',
        'management_detail': 'chief',
        "placeholders": ["教頭", "科主任", "分掌主任", "学年主任"],

    },
    'sp_room': {
        'model': SpecialRoom,
        'page_title': '特別教室',
        'management_detail': 'sp_room',
        "placeholders": ["大教室１", "大教室２", "理科室", "社会科室"],
    },
    'meeting': {
        'model': Meeting_Member,
        'page_title': '会議',
    },
    'team': {
        'model': Team_Member,
        'page_title': 'チーム   ',
        'management_detail': 'team',
    },
    'combined_class': {
        'model': Combined_Class,
        'page_title': '複数組合同授業',
        'management_detail': 'combined',
    },
        'general_subject': {
        'model': Subject,
        'page_title': '普通教科',
        'management_detail': 'general_subject',
        'subjects_dict': GENERAL_SUBJECTS_DICT,
        'course_type': '普通教科',
    },
        'speciality_subject': {
        'model': Subject,
        'page_title': '特別教科',
        'management_detail': 'speciality_subject',
        'subjects_dict': SPECIALITY_SUBJECTS_DICT,
        'course_type': '特別教科',
    },
}