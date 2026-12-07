
with open("data07", encoding="utf-8") as f:
    instructions = [l.strip() for l in f.readlines()]

def apply_instr(loc_dict, instr):
    """ Apply an instruction to the {loc_dict} dict.
    Returns True when applied successfully, False otherwise

    """
    instr_arr = instr.split()
    if "is at" in instr:
        loc_id = instr_arr[0]
        loc_arr = [int(x) for x in instr_arr[-1].split(",")]
        loc_dict[loc_id] = loc_arr

    if "from" in instr:
        from_id = instr_arr[-1]
        if from_id not in loc_dict:
            return False  # location not set yet, can't apply relative instr yet
        to_id = instr_arr[0]
        dist = [int(x) for x in instr_arr[2].split(",")]
        from_loc = loc_dict[from_id]
        loc_dict[to_id] = [from_loc[0] + dist[0], from_loc[1] + dist[1]]

    if "between" in instr:
        start_id = instr_arr[3]
        if start_id not in loc_dict:
            return False  # location not set yet, can't apply relative instr yet
        end_id = instr_arr[5]
        if end_id not in loc_dict:
            return False  # location not set yet, can't apply relative instr yet
        mid_id = instr_arr[0]
        loc_dict[mid_id] =[int((loc_dict[start_id][0] + loc_dict[end_id][0]) / 2),
                           int((loc_dict[start_id][1] + loc_dict[end_id][1]) / 2)]
    return True


locations = {}
while 'SHOVEL' not in locations:
    for i in instructions[:]:
        ret = apply_instr(locations, i)
        if ret is True:
            instructions.remove(i)

print(locations['SHOVEL'])
