@echo off
REM PostgreSQL DB リセット

REM パスワードを環境変数に設定
set PGPASSWORD=hogefuga

@REM DB初期化用
echo Dropping and recreating public schema...
psql -U postgres -d timetable_management_db -c "DROP SCHEMA public CASCADE; CREATE SCHEMA public;"

del /Q -f schedule/migrations/0*.py

echo Making migrations...
python manage.py makemigrations

echo Applying migrations...
python manage.py migrate

echo Starting development server...
python manage.py runserver