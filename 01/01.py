def solve(l: list[int], rev: bool) -> int:
    sol = {e: 0 for e in set(l)}
    for e in l:
        sol[e] += 1
    occ_list = list(sol.items())
    sl = sorted(occ_list, key=lambda x: x[1], reverse=rev)
    # print(sl)
    return(sl[0][0] * sl[1][0] * sl[2][0])

with open('input.txt') as f:
    l = [int(line) for line in f]
    # part 1
    print(solve(l, True))
    # part 2
    print(solve(l, False))

