
with open("data06", encoding="utf-8") as f:
    connections = [l.strip() for l in f.readlines()]

def add_conn(grid_dict, light_id, partner_id):
    """Add connection to a grid dict"""
    if light_id not in grid_dict:
        grid_dict[light_id] = set()

    grid_dict[light_id] |= set([partner_id])


def get_next_inner_row(known_ids):
    """Find the IDs of the next inner row of lights: IDs directly
    connected to the known IDs but not part of them yet.

    """
    next_row = {}
    for kid in known_ids:
        for connection in grid[kid]:
            if connection not in known_ids:
                if connection not in next_row:
                    next_row[connection] = set()

                next_row[connection] |= grid[connection]

    return next_row


# set up a dictionary with all connections
grid = {}
for conn in connections:
    left, right_lst = conn.split("-")
    left = int(left)
    right = [int(r) for r in right_lst.split(",")]
    for r in right:
        add_conn(grid, left, r)
        add_conn(grid, r, left)

# Find all lights on the outer row (3 connections or less)
outside = {key: value for key, value in grid.items() if len(value) < 4}

nr = {}
while len(nr) != 1:
    # iteratively get the next inner row of lihts until there is only
    # one light left -> center
    outside = outside | nr
    nr = get_next_inner_row(outside.keys())

print(list(nr.keys())[0])
