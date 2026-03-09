import pulp


def create_model(input_data):
    model = pulp.LpProblem("model", pulp.LpMinimize)

    time_slots = input_data.time_slots
    major_slots = input_data.major_slots
    s_d_cred_r_slot = input_data.s_d_cred_r_slot
    all_teachers = input_data.all_teachers
    sp_room = input_data.sp_room

    lesson = {}
    teach = {}
    room = {}

    # lesson_曜日_時限_学年_組_授業
    for w, p in time_slots:
        for g, cls, crs in major_slots:
            for _, d, _, _ in s_d_cred_r_slot[(g, crs)]:
                lesson[w, p, g, cls, d] = pulp.LpVariable(
                    name=f"lesson_{w}_{p}_{g}_{cls}_{d}", cat="Binary"
                )

        # teach_曜日_時限_教員
        for t in all_teachers:
            teach[w, p, t] = pulp.LpVariable(name=f"teach_{w}_{p}_{t}", cat="Binary")

        # room_曜日_時限_教室名
        for r in sp_room:
            room[w, p, r] = pulp.LpVariable(name=f"room_{w}_{p}_{r}", cat="Binary")

    return model, {
        "lesson": lesson,
        "teach": teach,
        "room": room,
    }
