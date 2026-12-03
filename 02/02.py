def rearrange(p: str, s: str) -> str:
    d = {}
    for c in s:
        d[c] = p.count(c)
    t = s[0]
    s = s[1::]
    s = s[::-1]
    s = t + s
    #print(s)
    newp = ""
    for c in s:
        newp += c * d[c]
    return newp

def solve(p: str, s: str) -> int:
    #s = "roygbv"
    l = len(s)
    i = 1
    for c in p:
        while s[i % l] != c:
            i += 1
        i += 1
        #print(f"{c}, {i}")
    return i-1

with open('input.txt', 'r') as f:
    s = "roygbv"
    for l in f:
    	# part 1
        print(solve(l.strip(), s))
        # part 2
        p = rearrange(l.strip(), s)
        # print(p)
        print(solve(p, s))

