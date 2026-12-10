from itertools import product


def parser(instructions: list[str]) -> list[tuple]:
    res = []
    for i in instructions:
        i = i.strip('[]')
        if i.isdigit():
            res.append(('add', i))
        elif i.startswith('*'):
            res.append(('mul', int(i[1:])))
        elif i.startswith('/'):
            res.append(('div', int(i[1:])))
        elif '->' in i:
            a, b = i.split('->')
            res.append(('rep', a, b))
        elif i in ('oct', 'bksp'):
            res.append(tuple(i))
    return res


def transition(state: int, inst: tuple) -> int:
    match inst:
        case ('add', a):
            return int(str(state) + a)
        case ('mul', a):
            return state * a
        case ('div', a):
            return state // a
        case ('rep', a, b):
            return int(str(state).replace(a, b))
        case ('oct',):
            return int(oct(state)[2:])
        case ('bksp',):
            s = str(state)[:-1]
            return int(s) if s else 0


def state_machine(seq: tuple) -> int:
    state = 0
    for button in seq:
        state = transition(state, button)
    return state


def solve(p: list[str]) -> int:
    buttons = parser(p)
    reachable = set()
    for k in range(4):
        for seq in product(buttons, repeat=k):
            reachable.add(state_machine(seq))
    return sum(reachable)


def main():
    with open('input.txt', 'r') as f:
        print(solve(f.read().split()))


main()
