from django.db import models
from schedule.constants import WEEK, PERIOD, TABLE_STATUS, ALL_GRADES, STUDENT_CLASS
from schedule.models.class_model import GradeSubject
from schedule.utils import (
    convert_class_to_subject,
    gcd_to_assigned_teacher,
    gcd_to_assigned_room,
)


class Timetable(models.Model):
    day = models.CharField(max_length=1, choices=[(d, d) for d in WEEK])
    period = models.PositiveSmallIntegerField(choices=[(p, p) for p in PERIOD])
    status = models.CharField(max_length=1, choices=[(s, s) for s in TABLE_STATUS])

    @property
    def slot(self):
        return (self.day, self.period)

    class Meta:
        db_table = "timetable"


class Duties(models.Model):
    duties = models.CharField(max_length=15, unique=True, blank=True)

    class Meta:
        db_table = "duties"


class Chief(models.Model):
    chief = models.CharField(max_length=15, unique=True, blank=True)

    class Meta:
        db_table = "chief"


class SpecialRoom(models.Model):
    sp_room = models.CharField(max_length=15, unique=True, blank=True)

    class Meta:
        db_table = "sp_room"


class Subject(models.Model):
    subject = models.CharField(max_length=15)
    discipline = models.CharField(max_length=15)
    course = models.CharField(max_length=15)
    is_custom = models.BooleanField(default=False)

    class Meta:
        db_table = "subject"


class BaseCourse(models.Model):
    grade = models.PositiveSmallIntegerField(choices=[(g, g) for g in ALL_GRADES])
    class_no = models.PositiveSmallIntegerField(choices=[(c, c) for c in STUDENT_CLASS])
    course = models.CharField(max_length=15, blank=False, null=False)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=["grade", "class_no", "course"], name="unique_grade_class_course"
            )
        ]

    @staticmethod
    def get_class_and_subject_slots(cls_list):
        """
        cls_list: [Grade1_Course, Grade2_Course, Grade3_Course, Teacher_Course]
        return:
            major_slots: [(all_grade, class_no, course)]
            s_d_cred_r_slot: {(all_grade, course): [(subject, discipline, credit, sp_room), ...]}
        """

        major_slots = [
            (getattr(obj, "grade", 0), getattr(obj, "class_no", None), obj.course)
            for cls in cls_list
            for obj in cls.objects.all().order_by("class_no")
        ]

        s_d_cred_r_slot = {}

        convert_class_to_subject()
        gcd_to_assigned_teacher()
        gcd_to_assigned_room()

        for all_grade, class_no, course in major_slots:
            subjects = GradeSubject.objects.filter(
                grade=all_grade, course=course
            ).values_list("subject", "discipline", "credit", "sp_room")

            key = (all_grade, course)
            if key not in s_d_cred_r_slot:
                s_d_cred_r_slot[key] = []

            for s in subjects:
                if s not in s_d_cred_r_slot[key]:
                    s_d_cred_r_slot[key].append(s)

        return major_slots, s_d_cred_r_slot


class Grade1_Course(BaseCourse):
    class Meta:
        db_table = "grade1_course"
        managed = True


class Grade2_Course(BaseCourse):
    class Meta:
        db_table = "grade2_course"
        managed = True


class Grade3_Course(BaseCourse):
    class Meta:
        db_table = "grade3_course"
        managed = True


class Teacher_Course(BaseCourse):
    class Meta:
        db_table = "teacher_course"
        managed = True
