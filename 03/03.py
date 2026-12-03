def check(m, c: int, r: int, nc: int, nr: int) -> int:
    nq = 0
    i, j = 1, 1
    while (c + i < nc and r + j < nr):
        if (m[r][c + i] == '#' and m[r + j][c] == '#' and m[r + j][c + i]) == '#':
            nq += 1
            #print(f"Quadrato trovato a coord {r},{c}; {r},{c + i}; {r + j},{c}; {r + j},{c + i}")
        i += 1
        j += 1
    return nq

def check2(m, c: int, r: int, nc: int, nr: int) -> int:
    # devo trovare tutte le possibili rotazioni;
    # quindi, partendo dal vertice individuato,
    # passo a tutti gli altri '#' nella parte "in basso a destra", 
    # cioè nel terzo quadrante del piano centrato nell'albero corrente;
    # poi calcolo le distanze orizzontali e verticali, e poi vado
    # a cercare gli altri due vertici esattamente in quei punti
    nq = 0
    r2 = r
    for r2 in range(r2, nr):
        for c2 in range(c + 1, nc):
            if m[r2][c2] == '#':
                dx = c2 - c
                dy = r2 - r
                r3 = r + dx
                r4 = r2 + dx
                c3 = c - dy
                c4 = c2 - dy
                #print(f"({r},{c}); ({r2},{c2}); ({r3},{c3}); ({r4},{c4})")
                #print(f"nc, nr = {nc}, {nr}")
                if r3 < nr and r4 < nr and c3 >= 0 and c4 >= 0:
                    if m[r3][c3] == '#' and m[r4][c4] == '#':
                        #print(f"Quadrato trovato a coord {r},{c}; {r2},{c2}; {r3},{c3}; {r4},{c4}")
                        nq += 1
    return nq

def solve(m: list[str]) -> int:
    nc = len(m[0])
    nr = len(m)
    #print(f"nr = {nr}, nc = {nc}")
    r, c = 0, 0
    res = 0
    for r in range(nr):
        for c in range(nc):
            if m[r][c] == '#':
                #print(r, c)
                res += check2(m, c, r, nc, nr)
    return res

with open('input.txt', 'r') as f:
    m = []
    for l in f:
        m.append(l.strip())
    #print(m)
    print(solve(m))