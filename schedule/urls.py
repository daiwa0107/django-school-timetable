from django.urls import path
# main
from .views.main import main, curriculum, start, teacher, school_management
# school_management
from .views.school_management.timetable import timetable
from .views.school_management.role_room import role_room
from .views.school_management.subject import subject
from .views.school_management.course import course
# teacher
from .views.teacher.single_teacher import single_teacher
from .views.teacher.multiple_teacher import multiple_teacher
from .views.upload_excel.upload_excel import excel_upload_form, upload_excel
# curriculum
from .views.curriculum.single_class import single_class
from .views.curriculum.combined_class import combined_class
#optimize
from .views.optimize.main import optimizer,progress_api

urlpatterns = [
    # start画面
    path('', start, name='start'),
    # main画面
    path('main/', main, name='main'),
    path("optimizer/", optimizer, name="optimizer"),
    path("progress/", progress_api, name="progress_api"),
    # base画面
    path('school_management/', school_management, name='school_management'),
    path('school_management/timetable/<str:page_type>', timetable, name='timetable'),
    path('school_management/subject/<str:page_type>/', subject, name='subject'),
    path('school_management/role_room/<str:page_type>/', role_room, name='role_room'),
    # course画面
    path('school_management/course/<str:page_type>/', course, name='course'),
    # teacher画面
    path('teacher/', teacher, name='teacher'),
    path("teacher/single_teacher/<str:page_type>/", single_teacher, name="single_teacher"),
    path('teacher/multiple_teacher/<str:page_type>/', multiple_teacher, name='multiple_teacher'),
    # curriculum画面
    path('curriculum/', curriculum, name='curriculum'),
    path("curriculum/combined_class/combined_class", combined_class, name="combined_class"),
    path('combined_class/<str:page_type>/', combined_class, name='combined_class'),
    path('curriculum/single_class/<str:page_type>/', single_class, name='single_class'),
    # excel操作
    path("import_ex/form/<str:page_type>/", excel_upload_form, name="excel_upload_form"),
    path('import_ex/upload/', upload_excel, name='upload_excel'),
    # calc操作
    path('calc/', optimizer, name='timetable_make'),

]