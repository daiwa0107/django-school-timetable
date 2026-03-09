from django.db import models
from schedule.constants import WEEK, PERIOD, TEACHER_STATUS, ASSIGNMENT

class Teacher(models.Model):
    name = models.CharField(max_length=15, unique=True)
    subject = models.CharField(max_length=15)
    chief = models.CharField(max_length=15, null=True, blank=True)
    duties = models.CharField(max_length=15, null=True, blank=True)
    hr_teacher = models.CharField(max_length=2, null=True, blank=True, choices=[(a, a) for a in ASSIGNMENT])
    月_1 = models.CharField(max_length=1, choices=[(s, s) for s in TEACHER_STATUS])
    月_2 = models.CharField(max_length=1, choices=[(s, s) for s in TEACHER_STATUS])
    月_3 = models.CharField(max_length=1, choices=[(s, s) for s in TEACHER_STATUS])
    月_4 = models.CharField(max_length=1, choices=[(s, s) for s in TEACHER_STATUS])
    月_5 = models.CharField(max_length=1, choices=[(s, s) for s in TEACHER_STATUS])
    月_6 = models.CharField(max_length=1, choices=[(s, s) for s in TEACHER_STATUS])
    月_7 = models.CharField(max_length=1, choices=[(s, s) for s in TEACHER_STATUS])
    火_1 = models.CharField(max_length=1, choices=[(s, s) for s in TEACHER_STATUS])
    火_2 = models.CharField(max_length=1, choices=[(s, s) for s in TEACHER_STATUS])
    火_3 = models.CharField(max_length=1, choices=[(s, s) for s in TEACHER_STATUS])
    火_4 = models.CharField(max_length=1, choices=[(s, s) for s in TEACHER_STATUS])
    火_5 = models.CharField(max_length=1, choices=[(s, s) for s in TEACHER_STATUS])
    火_6 = models.CharField(max_length=1, choices=[(s, s) for s in TEACHER_STATUS])
    火_7 = models.CharField(max_length=1, choices=[(s, s) for s in TEACHER_STATUS])
    水_1 = models.CharField(max_length=1, choices=[(s, s) for s in TEACHER_STATUS])
    水_2 = models.CharField(max_length=1, choices=[(s, s) for s in TEACHER_STATUS])
    水_3 = models.CharField(max_length=1, choices=[(s, s) for s in TEACHER_STATUS])
    水_4 = models.CharField(max_length=1, choices=[(s, s) for s in TEACHER_STATUS])
    水_5 = models.CharField(max_length=1, choices=[(s, s) for s in TEACHER_STATUS])
    水_6 = models.CharField(max_length=1, choices=[(s, s) for s in TEACHER_STATUS])
    水_7 = models.CharField(max_length=1, choices=[(s, s) for s in TEACHER_STATUS])
    木_1 = models.CharField(max_length=1, choices=[(s, s) for s in TEACHER_STATUS])
    木_2 = models.CharField(max_length=1, choices=[(s, s) for s in TEACHER_STATUS])
    木_3 = models.CharField(max_length=1, choices=[(s, s) for s in TEACHER_STATUS])
    木_4 = models.CharField(max_length=1, choices=[(s, s) for s in TEACHER_STATUS])
    木_5 = models.CharField(max_length=1, choices=[(s, s) for s in TEACHER_STATUS])
    木_6 = models.CharField(max_length=1, choices=[(s, s) for s in TEACHER_STATUS])
    木_7 = models.CharField(max_length=1, choices=[(s, s) for s in TEACHER_STATUS])
    金_1 = models.CharField(max_length=1, choices=[(s, s) for s in TEACHER_STATUS])
    金_2 = models.CharField(max_length=1, choices=[(s, s) for s in TEACHER_STATUS])
    金_3 = models.CharField(max_length=1, choices=[(s, s) for s in TEACHER_STATUS])
    金_4 = models.CharField(max_length=1, choices=[(s, s) for s in TEACHER_STATUS])
    金_5 = models.CharField(max_length=1, choices=[(s, s) for s in TEACHER_STATUS])
    金_6 = models.CharField(max_length=1, choices=[(s, s) for s in TEACHER_STATUS])
    金_7 = models.CharField(max_length=1, choices=[(s, s) for s in TEACHER_STATUS])

    class Meta:
        abstract = True

class Fulltime(Teacher):
    class Meta:
        db_table = "fulltime"
        managed = True


class Shorttime(Teacher):
    class Meta:
        db_table = "shorttime"
        managed = True


class Parttime(Teacher):
    class Meta:
        db_table = "parttime"
        managed = True

class BaseGroupMembers(models.Model):
    group = models.CharField(max_length=15, unique=True)

    class Meta:
        abstract = True


class Team_Member(BaseGroupMembers):
    teacher_1 = models.CharField(max_length=15)
    teacher_2 = models.CharField(max_length=15)
    teacher_3 = models.CharField(max_length=15, null=True, blank=True)
    teacher_4 = models.CharField(max_length=15, null=True, blank=True)
    teacher_5 = models.CharField(max_length=15, null=True, blank=True)

    @property
    def team_list(self):
        return [
            c for c in [
                self.teacher_1,
                self.teacher_2,
                self.teacher_3,
                self.teacher_4,
                self.teacher_5
            ] if c
        ]
    @classmethod
    def as_dict(cls):
        """
        { team_name: [teacher1, teacher2, ...] }
        の形で返す
        """
        result = {}
        for team in cls.objects.all():
            result[team.group] = team.team_list
        return result
    

    class Meta:
        db_table = "team"
        managed = True

class Meeting_Member(BaseGroupMembers):
    teacher_1 = models.CharField(max_length=15)
    teacher_2 = models.CharField(max_length=15)
    teacher_3 = models.CharField(max_length=15, null=True, blank=True)
    teacher_4 = models.CharField(max_length=15, null=True, blank=True)
    teacher_5 = models.CharField(max_length=15, null=True, blank=True)
    teacher_6 = models.CharField(max_length=15, null=True, blank=True)
    teacher_7 = models.CharField(max_length=15, null=True, blank=True)
    teacher_8 = models.CharField(max_length=15, null=True, blank=True)
    teacher_9 = models.CharField(max_length=15, null=True, blank=True)
    teacher_10 = models.CharField(max_length=15, null=True, blank=True)
    teacher_11 = models.CharField(max_length=15, null=True, blank=True)
    teacher_12 = models.CharField(max_length=15, null=True, blank=True)
    teacher_13 = models.CharField(max_length=15, null=True, blank=True)
    teacher_14 = models.CharField(max_length=15, null=True, blank=True)
    teacher_15 = models.CharField(max_length=15, null=True, blank=True)
    teacher_16 = models.CharField(max_length=15, null=True, blank=True)
    teacher_17 = models.CharField(max_length=15, null=True, blank=True)
    teacher_18 = models.CharField(max_length=15, null=True, blank=True)
    teacher_19 = models.CharField(max_length=15, null=True, blank=True)
    teacher_20 = models.CharField(max_length=15, null=True, blank=True)

    @property
    def meeting_list(self):
        return [
            c for c in [
                self.teacher_1,
                self.teacher_2,
                self.teacher_3,
                self.teacher_4,
                self.teacher_5,
                self.teacher_6,
                self.teacher_7,
                self.teacher_8,
                self.teacher_9,
                self.teacher_10,
                self.teacher_11,
                self.teacher_12,
                self.teacher_13,
                self.teacher_14,
                self.teacher_15,
                self.teacher_16,
                self.teacher_17,
                self.teacher_18,
                self.teacher_19,
                self.teacher_20,
            ] if c
        ]
    
    @classmethod
    def as_dict(cls):
        """
        { meeting_name: [teacher1, teacher2, ...] }
        を返す
        """
        result = {}
        for meeting in cls.objects.all():
            result[meeting.group] = meeting.meeting_list
        return result

    class Meta:
        db_table = "meeting"
        managed = True

class Class_Disable(models.Model):
    teacher = models.CharField(max_length=15)
    day = models.CharField(max_length=1, choices=[(d, d) for d in WEEK])
    period = models.PositiveSmallIntegerField(choices=[(p, p) for p in PERIOD])

    def to_slot_dict(self):
        return {
            "day": self.day,
            "period": self.period,
            "teacher": self.teacher,
        }

    class Meta:
        db_table = "class_disable"
        managed = True
        constraints = [
            models.UniqueConstraint(
                fields=['day', 'period', 'teacher'],
                name='unique_class_disable'
            )
        ]