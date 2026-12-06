def set_char_at_idx(string, idx, char):
    """replace character at {string[idx]} with {char}"""
    return string[:idx] + char + string[idx+1:]


def and_lists(lists):
    """Logical-AND-type merge of code segments in a list, unsing the
    color logic to check if there is a common code to address all
    segments.

    """
    common = lists[0]  # first entry as starting point for common code
    for entry in lists[1:]:
        for idx, ichar in enumerate(entry):
            if common[idx] == "?" and ichar != "?":
                # common has wildcard -> replace with color
                common = set_char_at_idx(common, idx, ichar)
            if ichar not in ["?", common[idx]]:
                # color mismatch: common can't address this list
                return False
    return True


def chunkstring(string, length):
    """Split string into fixed-size chunks of {length}
    https://stackoverflow.com/a/18854817

    """
    return (string[0+i:length+i] for i in range(0, len(string), length))


def get_instr_count(code):
    """ Get the number of instructions needed for a given code """
    found = False
    for llen in range(1, len(code)+1):
        lists = list(chunkstring(code, llen))
        found = and_lists(lists)
        if found is True:
            break

    assert found is True
    return llen


with open("data04", encoding="utf-8") as f:
    codes = [l.strip() for l in f.readlines()]

# Part 1
print(sum(get_instr_count(code) for code in codes))

# Part 2
print(get_instr_count("".join(codes)))
