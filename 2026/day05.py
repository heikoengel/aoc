def apply_button(num, button):
    """Parse button instruction and apply to {num}"""
    if "->" in button:
        ops = button.split("->")
        ret = int(str(num).replace(ops[0], ops[1]))
    elif button == "oct":
        ret = int(oct(num)[2:])
    elif button == "bksp":
        if num < 10:
            ret = 0
        else:
            ret = int(str(num)[:-1])
    elif "/" in button:
        divisor = int(button[1:])
        ret = int(num / divisor)
    elif "*" in button:
        mult = int(button[1:])
        ret = num * mult
    else:
        if num == 0:
            ret = int(button)
        else:
            ret = int(str(num) + button)
    if len(str(ret)) > 4:
        return num
    return ret


def get_numbers(btns, limit=None):
    """Get all numbers from a list of buttons, optionally with an
    iteration limit.

    """
    all_numbers = set([0])
    eval_numbers = set([0])
    iteration = 0
    while iteration != limit:
        iteration += 1
        prev_len = len(all_numbers)
        next_nums = set()
        for number in eval_numbers:
            # get all next numbers reachable with any of the buttons
            next_nums |= set(apply_button(number, b) for b in btns)
        # record all reached numbers
        all_numbers |= set(next_nums)
        if prev_len == len(all_numbers):
            break
        eval_numbers = set(next_nums)
    return all_numbers


with open("data05", encoding="utf-8") as f:
    buttons = f.readline().strip().replace("[", "").replace("]", "").split()

# Part 1
print(sum(get_numbers(buttons, 3)))

# Part 2
print(sum(get_numbers(buttons, None)))
