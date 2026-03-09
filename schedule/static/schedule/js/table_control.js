import { addRowCourse, removeRowCourse } from "./course_table.js";
import { addRowGeneral, removeRowGeneral } from "./general_table.js";
import { generateMeetingParticipants } from "./multiple_teacher.js";


function handleRowAction(tableId, actionType) {
    const countupTables = ["grade1_course", "grade2_course", "grade3_course"];

    if (actionType === "add") {
        if (countupTables.includes(tableId)) {
            addRowCourse(tableId);
        } else {
            addRowGeneral(tableId);
        }
    } else if (actionType === "remove") {
        if (countupTables.includes(tableId)) {
            removeRowCourse(tableId);
        } else {
            removeRowGeneral(tableId);
        }
    }
}

function submitForm(event) {
    const btn = event.currentTarget;
    const tableId = btn.dataset.tableId;
    const form = document.getElementById(`${tableId}_form`);
    if (form && form.tagName === 'FORM') {
        form.submit();
    } else {
        console.error(`form with id=${tableId}_form not found or not a FORM element`);
    }
}

document.addEventListener("DOMContentLoaded", () => {
    document.querySelectorAll(".js-add-row").forEach(btn => {
        btn.addEventListener("click", () => handleRowAction(btn.dataset.tableId, "add"));
    });

    document.querySelectorAll(".js-remove-row").forEach(btn => {
        btn.addEventListener("click", () => handleRowAction(btn.dataset.tableId, "remove"));
    });

    document.querySelectorAll(".js-submit-form").forEach(btn => {
        btn.addEventListener("click", submitForm);
    });
    document.querySelectorAll(".generate-meeting_list").forEach(btn => {
        btn.addEventListener("click", () => {
            if (!window.meetingData) {
                console.error("meetingData is not defined");
                return;
            }
            generateMeetingParticipants(`${btn.dataset.tableId}_table`, window.meetingData);
        });
    });

});