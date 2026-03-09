export function generateMeetingParticipants(tableId, meetingData) {
    const table = document.getElementById(tableId);
    const tbody = table.querySelector("tbody");
    tbody.innerHTML = "";

    let rowIndex = 1;
    meetingData.forEach(meeting => {
        if (!meeting.teachers || meeting.teachers.length === 0) return;

        const tr = document.createElement("tr");
        const tdGroup = document.createElement("td");
        const inputGroup = document.createElement("input");
        inputGroup.type = "text";
        inputGroup.value = meeting.meeting_name;
        inputGroup.name = `group_${rowIndex}`;
        tdGroup.appendChild(inputGroup);
        tr.appendChild(tdGroup);
        for (let i = 0; i < 20; i++) {
            const td = document.createElement("td");
            const select = document.createElement("select");
            select.name = `teacher_${i + 1}_${rowIndex}`;
            if (meeting.teachers[i]) {
                const option = document.createElement("option");
                option.value = meeting.teachers[i];
                option.textContent = meeting.teachers[i];
                option.selected = true;
                select.appendChild(option);
            }
            td.appendChild(select);
            tr.appendChild(td);
        }

        tbody.appendChild(tr);
        rowIndex++;
    });
}
