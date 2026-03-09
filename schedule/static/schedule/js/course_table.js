
export function addRowCourse(tableId) {
    const table = document.getElementById(tableId + '_table');
    if (!table) {
        console.error(`テーブルID "${tableId}" が見つかりません`);
        return;
    }

    const tbody = table.querySelector("tbody");
    if (!tbody) {
        console.error("tbody が見つかりません");
        return;
    }

    const rowCnt = tbody.rows.length;
    const lastRow = tbody.rows[rowCnt - 1];
    if (!lastRow) {
        console.error("追加する元の行が存在しません");
        return;
    }

    const newRow = lastRow.cloneNode(true);
    const cells = newRow.querySelectorAll("td");
    if (cells.length < 3) {
        console.error("行の列数が足りません");
        return;
    }

    let idInput = newRow.querySelector("input[type='hidden'][name^='id_']");
    if (!idInput) {
        idInput = document.createElement("input");
        idInput.type = "hidden";
        newRow.prepend(idInput);
    }
    idInput.name = `id_${rowCnt + 1}`;
    idInput.value = "";

   // --- 学年列 ---
    const gradeTd = cells[0];
    const prevGradeInput = lastRow.querySelector("input[type='hidden'][name^='grade_']");
    const gradeValue = prevGradeInput ? prevGradeInput.value : "1";
    gradeTd.textContent = gradeValue;

    let gradeInput = gradeTd.querySelector("input[type='hidden']");
    if (!gradeInput) {
        gradeInput = document.createElement("input");
        gradeInput.type = "hidden";
        gradeTd.appendChild(gradeInput);
    }
    gradeInput.name = `grade_${rowCnt + 1}`;
    gradeInput.value = gradeValue;

    // --- 組列 ---
    const classTd = cells[1];
    const newClassNum = rowCnt + 1;
    classTd.textContent = newClassNum;
    let classInput = classTd.querySelector("input[type='hidden']");
    if (classInput) {
        classInput.name = `class_${rowCnt + 1}`;
        classInput.value = newClassNum;
    } else {
        classInput = document.createElement("input");
        classInput.type = "hidden";
        classInput.name = `class_${rowCnt + 1}`;
        classInput.value = newClassNum;
        classTd.appendChild(classInput);
    }

    // --- 課程列 ---
    const courseTd = cells[2];
    const courseInput = courseTd.querySelector("input[type='text']");
    if (courseInput) {
        courseInput.name = `course_${rowCnt + 1}`;
        courseInput.value = "";
    } else {
        const newCourseInput = document.createElement("input");
        newCourseInput.type = "text";
        newCourseInput.name = `course_${rowCnt + 1}`;
        newCourseInput.value = "";
        courseTd.appendChild(newCourseInput);
    }

    tbody.appendChild(newRow);
}


export function removeRowCourse(tableId) {
    const table = document.getElementById(tableId + '_table');
    if (!table) return; // table がない場合は何もしない

    // ヘッダーだけ残す
    if (table.rows.length > 1) {
        const lastRow = table.rows[table.rows.length - 1];
        if (!lastRow) return; // null チェック

        const objIdInput = lastRow.querySelector('input[type="hidden"][name^="id_"]');
        if (objIdInput && objIdInput.value) {
            const deleted = document.createElement("input");
            deleted.type = "hidden";
            deleted.name = "deleted_ids";
            deleted.value = objIdInput.value;
            table.parentNode.appendChild(deleted);
        }

        table.deleteRow(table.rows.length - 1);
    }
}
