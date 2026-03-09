MIN_ROWS_DISPLAY = 5  # テンプレート表示用の最低行数

WEEK = ["月", "火", "水", "木", "金"]
PERIOD = [1, 2, 3, 4, 5, 6, 7]
TABLE_STATUS = ["〇", "×", "H"]
TEACHER_STATUS = ["〇", "×"]
VALID_STATUS = ["〇", "H"]
ALL_GRADES = [1, 2, 3, 0]
STUDENT_GRADES = [1, 2, 3]
STUDENT_CLASS = [1, 2, 3, 4, 5, 6, 7, 8, 9]
CREDIT = [1, 2, 3]
ASSIGNMENT = ["１担", "２担", "３担"]

GENERAL_SUBJECTS_DICT = {
    "国語": ["現代の国語", "言語文化", "論理国語", "文学国語", "国語表現", "古典探究"],
    "社会": [
        "地理総合",
        "地理探究",
        "歴史総合",
        "日本史探究",
        "世界史探究",
        "公共",
        "倫理",
        "政治・経済",
    ],
    "数学": [
        "数学１",
        "数学２",
        "数学３",
        "数学A",
        "数学B",
        "数学C",
        "数学演習１",
        "数学演習２",
    ],
    "理科": [
        "科学と人間生活",
        "物理基礎",
        "物理",
        "化学基礎",
        "化学",
        "生物基礎",
        "生物",
        "地学基礎",
        "地学",
    ],
    "保健体育": ["体育", "保健"],
    "芸術": [
        "音楽１",
        "音楽２",
        "音楽３",
        "美術１",
        "美術２",
        "美術３",
        "工芸１",
        "工芸２",
        "工芸３",
        "書道１",
        "書道２",
        "書道３",
    ],
    "外国語": [
        "英語コミュ１",
        "英語コミュ２",
        "英語コミュ３",
        "論理・表現１",
        "論理・表現２",
        "論理・表現３",
    ],
    "家庭科": ["家庭基礎", "家庭総合"],
    "情報": ["情報１", "情報２"],
    "学級活動": ["学級活動１", "学級活動２", "学級活動３"],
    "総合": ["総合的な探究１", "総合的な探究２", "総合的な探究３"],
}

SPECIALITY_SUBJECTS_DICT = {
    "１年複数科目": [],
    "２年複数科目": [],
    "３年複数科目": [],
    "その他１": [],
    "その他２": [],
    "その他３": [],
}

ALL_SUBJECTS_DICT = {
    **GENERAL_SUBJECTS_DICT,
    **SPECIALITY_SUBJECTS_DICT,
}

ALL_SUBJECTS = list(GENERAL_SUBJECTS_DICT.keys()) + list(
    SPECIALITY_SUBJECTS_DICT.keys()
)

CLASS_LABELS = []
TEACHER_LABELS = []

for p in PERIOD:
    CLASS_LABELS.append(f"{p}限")
    CLASS_LABELS.append(f"{p}限_担当")
    TEACHER_LABELS.append(f"{p}限")
    TEACHER_LABELS.append(f"{p}限_クラス")
