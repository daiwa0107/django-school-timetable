from django.db import models
from schedule.constants import STUDENT_GRADES, STUDENT_CLASS, CREDIT

class BaseGradeClass(models.Model):
    subject = models.CharField("教科", max_length=15, null=True, blank=True)
    discipline = models.CharField("科目", max_length=15, null=True, blank=True)
    credit = models.PositiveSmallIntegerField(choices=[(c, c) for c in CREDIT])
    sp_room_1 = models.CharField(max_length=15, null=True, blank=True)
    sp_room_2 = models.CharField(max_length=15, null=True, blank=True)

    course_1 = models.CharField("課程１", max_length=15, null=True, blank=True)
    course_2 = models.CharField("課程２", max_length=15, null=True, blank=True)
    course_3 = models.CharField("課程３", max_length=15, null=True, blank=True)
    course_4 = models.CharField("課程４", max_length=15, null=True, blank=True)
    course_5 = models.CharField("課程５", max_length=15, null=True, blank=True)
    course_6 = models.CharField("課程６", max_length=15, null=True, blank=True)

    teacher_1 = models.CharField("１組", max_length=15, null=True, blank=True)
    teacher_2 = models.CharField("２組", max_length=15, null=True, blank=True)
    teacher_3 = models.CharField("３組", max_length=15, null=True, blank=True)
    teacher_4 = models.CharField("４組", max_length=15, null=True, blank=True)
    teacher_5 = models.CharField("５組", max_length=15, null=True, blank=True)
    teacher_6 = models.CharField("６組", max_length=15, null=True, blank=True)
    teacher_7 = models.CharField("７組", max_length=15, null=True, blank=True)
    teacher_8 = models.CharField("８組", max_length=15, null=True, blank=True)
    teacher_9 = models.CharField("９組", max_length=15, null=True, blank=True)

    class Meta:
        abstract = True

class Grade1_Class(BaseGradeClass):
    class Meta:
        db_table = "grade1_class"
        managed = True

class Grade2_Class(BaseGradeClass):
    class Meta:
        db_table = "grade2_class"
        managed = True

class Grade3_Class(BaseGradeClass):
    class Meta:
        db_table = "grade3_class"
        managed = True
    
class Combined_Class(models.Model):
    subject = models.CharField("教科", max_length=15)
    discipline = models.CharField("科目", max_length=15)
    grade = models.PositiveSmallIntegerField(choices=[(g, g) for g in STUDENT_GRADES])
    combined_class_1 = models.PositiveSmallIntegerField(choices=[(c, c) for c in STUDENT_CLASS])
    combined_class_2 = models.PositiveSmallIntegerField(choices=[(c, c) for c in STUDENT_CLASS])
    combined_class_3 = models.PositiveSmallIntegerField(choices=[(c, c) for c in STUDENT_CLASS], null=True, blank=True)
    combined_class_4 = models.PositiveSmallIntegerField(choices=[(c, c) for c in STUDENT_CLASS], null=True, blank=True)
    combined_class_5 = models.PositiveSmallIntegerField(choices=[(c, c) for c in STUDENT_CLASS], null=True, blank=True)

    @property
    def combined_class_list(self):
        return [
            c for c in [
                self.combined_class_2,
                self.combined_class_3,
                self.combined_class_4,
                self.combined_class_5
            ] if c
        ]
    
    def to_slot_dict(self):
        return {
            "subject": self.subject,
            "discipline": self.discipline,
            "grade": self.grade,
            "combined_class_1": self.combined_class_1,
            "combined_class_list": self.combined_class_list,
        }

    @classmethod
    def get_slots(cls):
        return [obj.to_slot_dict() for obj in cls.objects.all()]

    @classmethod
    def get_subject_list(cls):
        return list(cls.objects.values_list("grade", "discipline").distinct())

    class Meta:
        db_table = "combined_class"


class Teacher_Class(models.Model):
    subject = models.CharField("教科", max_length=15)
    discipline = models.CharField("科目", max_length=15)
    credit = models.PositiveSmallIntegerField(choices=[(c, c) for c in CREDIT])
    sp_room_1 = models.CharField(max_length=15, null=True, blank=True)
    sp_room_2 = models.CharField(max_length=15, null=True, blank=True)
    course_1 = models.CharField("課程", max_length=15)
    teacher_1 = models.CharField("担当教員", max_length=15)
    class Meta:
        db_table = "teacher_class"


class GradeSubject(models.Model):
    grade = models.PositiveSmallIntegerField(choices=[(g, g) for g in STUDENT_GRADES])
    course = models.CharField(max_length=15)
    subject = models.CharField(max_length=15)
    discipline = models.CharField(max_length=15)
    credit = models.PositiveSmallIntegerField(choices=[(c, c) for c in CREDIT])
    sp_room = models.JSONField(null=True, blank=True)
    class Meta:
        db_table = "course_subject"

class AssignedTeacher(models.Model):
    grade = models.PositiveSmallIntegerField(choices=[(g, g) for g in STUDENT_GRADES])
    class_no = models.PositiveSmallIntegerField(choices=[(c, c) for c in STUDENT_CLASS])
    subject = models.CharField(max_length=15)
    discipline = models.CharField(max_length=15)
    teacher = models.CharField(max_length=15)
    class Meta:
        db_table = "assigned_teacher"

class AssignedRoom(models.Model):
    grade = models.PositiveSmallIntegerField(choices=[(g, g) for g in STUDENT_GRADES])
    class_no = models.PositiveSmallIntegerField(choices=[(c, c) for c in STUDENT_CLASS])
    subject = models.CharField(max_length=15)
    discipline = models.CharField(max_length=15)
    room = models.CharField(max_length=15)
    class Meta:
        db_table = "assigned_room"