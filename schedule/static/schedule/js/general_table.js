export function addRowGeneral(tableId) {
    const table = document.getElementById(tableId + '_table');
    if (!table) {
        console.error(`テーブルID "${tableId}" が見つかりません`);
        return;
    }

    const tbody = table.querySelector('tbody');
    if (!tbody) {
        console.error("tbodyが見つかりません");
        return;
    }

    const lastRow = tbody.rows[tbody.rows.length - 1];
    if (!lastRow) {
        console.error("追加する元の行が存在しません");
        return;
    }

    const newRow = lastRow.cloneNode(true);

    const inputs = newRow.querySelectorAll("input, select, textarea");
    inputs.forEach(el => {
        if (el.tagName === "INPUT" || el.tagName === "TEXTAREA") {
            el.value = "";
        } else if (el.tagName === "SELECT") {
            el.selectedIndex = 0;
        }
    });

    tbody.appendChild(newRow);

    renumberTableInputs(tableId);
}

export function removeRowGeneral(tableId) {
    const table = document.getElementById(tableId + '_table');
    if (!table) return;

    if (table.rows.length > 2) {
        const lastRow = table.rows[table.rows.length - 1];
        const objIdInput = lastRow.querySelector('input[type="hidden"][name^="id_"]');
        if (objIdInput && objIdInput.value) {
            let deleted = table.parentNode.querySelector('input[type="hidden"][name="deleted_ids"]');
            if (!deleted) {
                deleted = document.createElement("input");
                deleted.type = "hidden";
                deleted.name = "deleted_ids";
                deleted.value = "";
                table.parentNode.appendChild(deleted);
            }
            if (deleted.value) {
                deleted.value += "," + objIdInput.value;
            } else {
                deleted.value = objIdInput.value;
            }
        }
        table.deleteRow(table.rows.length - 1);
        renumberTableInputs(tableId);
    }
}

function renumberTableInputs(tableId) {
    const table = document.getElementById(tableId + '_table');
    if (!table) return;
    const tbody = table.querySelector("tbody");
    const rows = tbody ? tbody.querySelectorAll("tr") : table.querySelectorAll("tr");
    rows.forEach((row, idx) => {
        const inputs = row.querySelectorAll('input[data-field-name], select[data-field-name], textarea[data-field-name]');
        inputs.forEach(input => {
            const base = input.getAttribute('data-field-name');
            if (base) input.name = `${base}_${idx + 1}`;
        });
    });
}