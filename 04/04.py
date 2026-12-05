def match_vecchia(ss: str, s: str) -> bool:
    l1 = len(s)
    while len(ss) <= l1:
        ss += ss
    i = 0
    while i < len(s):
        if s[i] == '?':
            i += 1
        elif s[i] == ss[i]:
            i += 1
        else:
            return False
    return 

def match(ss: str, s: str) -> bool:
    return all(c == '?' or c == ss[i % len(ss)] for i, c in enumerate(s))


def rico(ss: str, s: str, i: int) -> str:
    # print("sono dentro")
    colori = "roygbv"
    if i == -1:
        # print(f"ss senza ?: {ss}")
        if match(ss, s):
            return ss
    else:
        for c in colori:
            # ss[i] = c
            # ss = ss[:i] + c + s[i+1:]
            l = list(ss)
            l[i] = c
            ss = ''.join(l)
            res = rico(ss, s, ss.find('?'))
            if res != "":
                return res
    return ""


def solve(s: str) -> str:
    # colori = "roygbv"
    finestra = 1
    res = ""
    while res == "" and finestra <= len(s):
        ss = s[0:finestra]
        # print(f"ss: {ss}")
        res = rico(ss, s, ss.find('?'))
        finestra += 1
    return res


def main():
    with open("input.txt", "r", encoding="utf-8") as f:
        contenuto = f.read()
    righe = contenuto.split("\n")
    # print(righe)
    tot = 0
    for riga in righe:
        # print(riga)
        res = solve(riga)
        print(res, len(res))
        tot += len(res)
    print(f"totale: {tot}")


main()