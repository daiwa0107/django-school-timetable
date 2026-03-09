import time
from datetime import datetime

import pulp
import pandas as pd

from django.http import JsonResponse
from django.shortcuts import redirect
from django.urls import reverse

from schedule.progress import get_progress, set_progress
from schedule.views.optimize.variables import InputLoader
from schedule.views.optimize.create_model import create_model
from schedule.views.optimize.constraints import run_model
from schedule.views.optimize.results import check_results
from schedule.views.optimize.export.class_timetable import export_class_timetable
from schedule.views.optimize.export.teacher_timetable import export_teacher_timetable
from schedule.views.optimize.export.room_timetable import export_room_timetable


def progress_api(request):
    return JsonResponse(get_progress())


def optimizer(request):
    try:
        # ====== 初期化 ======
        current_step = "入力データの読み込み"
        set_progress(0, "入力データを読み込んでいます。")
        input_data = InputLoader.load()

        current_step = "数理モデルの作成"
        set_progress(10, "入力データの読み込みが完了しました。モデルを作成します。")
        model, variables = create_model(input_data)

        # ====== 制約条件 ======
        current_step = "制約条件の設定"
        set_progress(20, "制約条件を設定しています。")
        model = run_model(model, variables, input_data)

        # ====== 最適化 ======
        current_step = "最適化計算"
        set_progress(
            30,
            "制約条件の設定が完了しました。最適化計算を開始します。(数分かかります）",
        )
        start_time = time.time()
        model.solve(pulp.PULP_CBC_CMD(msg=True))
        end_time = time.time()
        elapsed = end_time - start_time
        set_progress(50, f"最適化が完了しました。（実行時間 {elapsed:.1f} 秒）")

        # ====== 結果確認 ======
        current_step = "結果確認"
        check_results(variables, model)
        set_progress(60, "演算結果の整合性を確認しました。結果に問題はありません")

        # ====== 時間割出力 ======

        now = datetime.today()

        # 年月日・時間を整形
        date_str = now.strftime("%Y-%m-%d")  # 例: 2026-01-13
        time_str = now.strftime("%H-%M-%S")  # 例: 12-43-30

        current_step = "学級用時間割出力"
        set_progress(70, "各クラスの時間割を出力しています。")

        output_file = f"学級用時間割_{date_str}_{time_str}.xlsx"
        with pd.ExcelWriter(output_file, engine="openpyxl") as writer:
            export_class_timetable(writer, variables, input_data)

        # 特別教室
        current_step = "特別教室用時間割出力"
        set_progress(80, "特別教室の時間割を出力しています。")

        output_file = f"特別教室用時間割_{date_str}_{time_str}.xlsx"
        with pd.ExcelWriter(output_file, engine="openpyxl") as writer:
            export_room_timetable(writer, variables, input_data)

        # 教員
        current_step = "教員時間割出力"
        set_progress(90, "全教員の時間割を出力しています。")

        output_file = f"教員用時間割_{date_str}_{time_str}.xlsx"
        with pd.ExcelWriter(output_file, engine="openpyxl") as writer:
            export_teacher_timetable(writer, variables, input_data)

        # ====== 完了 ======
        set_progress(
            100, "時間割編成がすべて完了しました。お疲れさまでした。", status="success"
        )

    except Exception as e:
        set_progress(
            0,
            (
                "エラーが発生しました。\n"
                f"【発生ステップ】{current_step}\n"
                f"【エラー内容】{str(e)}"
            ),
            status="error",
        )

    return redirect(reverse("main"))
