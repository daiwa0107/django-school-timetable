from schedule.constants import GENERAL_SUBJECTS_DICT,SPECIALITY_SUBJECTS_DICT
from schedule.models.base_model import *
from schedule.models.class_model import *
from schedule.models.teacher_model import *

GENERAL_SUBJECTS_LIST = list(GENERAL_SUBJECTS_DICT.keys())

SPECIALITY_SUBJECTS_LIST = list(SPECIALITY_SUBJECTS_DICT.keys())

EX_SHEET_CONFIG = {

    "学校運営": {
        "model": None,
        "key": None,
        "columns":  ['時限', '月', '火' ,'水' ,'木' ,'金' , 
                    '校務分掌', '主任', '特別教室', '（組＼学年）', 
                    '１年', '２年', '３年', '教員']
    },

    "普通教科": {
        "model": Subject,
        "key": "general_subject",
        "columns": GENERAL_SUBJECTS_LIST
    },

    "特別教科": {
        "model": Subject,
        "key": "speciality_subject",
        "columns": SPECIALITY_SUBJECTS_LIST
    },

    "教諭・常勤講師": {
        "model": Fulltime, 
        "key": "fulltime",
        "columns":  ["名前", "教科", "主任", "校務分掌", "担任"]
    },

    "時短講師": {
        "model": Shorttime,
        "key": "shorttime", 
        "columns":[
                "名前", "教科", "校務分掌",
                "月1" ,"月2" ,"月3" ,"月4" ,"月5" ,"月6" ,"月7" ,
                "火1" ,"火2" ,"火3" ,"火4" ,"火5" ,"火6" ,"火7" ,
                "水1" ,"水2" ,"水3" ,"水4" ,"水5" ,"水6" ,"水7" ,
                "木1" ,"木2" ,"木3" ,"木4" ,"木5" ,"木6" ,"木7" ,
                "金1" ,"金2" ,"金3" ,"金4" ,"金5" ,"金6" ,"金7" ,
            ]
    },

    "非常勤講師": {
        "model": Parttime, 
        "key": "parttime", 
        "columns": [
                "名前", "教科" ,
                "月1" ,"月2" ,"月3" ,"月4" ,"月5" ,"月6" ,"月7" ,
                "火1" ,"火2" ,"火3" ,"火4" ,"火5" ,"火6" ,"火7" ,
                "水1" ,"水2" ,"水3" ,"水4" ,"水5" ,"水6" ,"水7" ,
                "木1" ,"木2" ,"木3" ,"木4" ,"木5" ,"木6" ,"木7" ,
                "金1" ,"金2" ,"金3" ,"金4" ,"金5" ,"金6" ,"金7" ,
                ]
    },

    "チーム": {
        'model': Team_Member,
        "key": "team", 
        "columns": [
                "チーム名","教員１","教員２","教員３","教員４","教員５"
                ]
    },

    "会議": {
        'model': Meeting_Member, 
        "key": "meeting",
        "columns": [
                "会議名" ,
                "教員１" ,"教員２" ,"教員３" ,"教員４" ,"教員５" ,
                "教員６" ,"教員７" ,"教員８" ,"教員９" ,"教員１０" ,
                "教員１１" ,"教員１２" ,"教員１３" ,"教員１４" ,"教員１５" ,
                "教員１６" ,"教員１７" ,"教員１８" ,"教員１９" ,
                ]
    },

    "１年履修": {
        "model": Grade1_Class, 
        "key": "grade1_class",
        "columns": [
                "教科" , "科目" , "単位" , "特別教室１" , "特別教室２" ,
                "課程１" ,"課程２" ,"課程３" ,"課程４" ,"課程５" ,"課程６" ,
                "１組" ,"２組" ,"３組" ,"４組" ,"５組" ,
                "６組" ,"７組" ,"８組" ,"９組" ,
                ]
    },

    "２年履修": {
        "model": Grade2_Class,
        "key": "grade2_class",
        "columns": [
                "教科", "科目", "単位", "特別教室１", "特別教室２",
                "課程１","課程２","課程３","課程４","課程５","課程６",
                "１組" ,"２組" ,"３組" ,"４組" ,"５組" ,
                "６組" ,"７組" ,"８組" ,"９組" ,
                ]
    },

    "３年履修": {
        "model": Grade3_Class,
        "key": "grade3_class",
        "columns": [
                "教科", "科目", "単位", "特別教室１", "特別教室２",
                "課程１","課程２","課程３","課程４","課程５","課程６",
                "１組" ,"２組" ,"３組" ,"４組" ,"５組" ,
                "６組" ,"７組" ,"８組" ,"９組" ,
                ]
    },

    "複数組合同授業": {
        'model': Combined_Class,
        "key": "combined_class",
        "columns":["教科", "科目", "学年", 
                "合同１", "合同２", "合同３", "合同４", "合同５"]
    },
}