waypoints = "roygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbv"

def get_distance(cur, target):
    """
    >>> get_distance("r", "r")
    6
    >>> get_distance("r", "o")
    1
    """
    
    pos = waypoints.find(cur)

    return waypoints[pos+1:].find(target) + 1

program = open("input.txt").read()

ops = list(program.strip())

ops.sort(key=lambda op: "rvbgyo".find(op))

distance = 0
current = "r"
for op in ops:
    distance += get_distance(current, op)
    current = op

print(distance)