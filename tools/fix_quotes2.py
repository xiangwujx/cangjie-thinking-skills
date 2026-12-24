import io, sys

def repair(s):
    out = []
    in_str = False
    for ch in s:
        if not in_str:
            if ch == '"':
                out.append('"'); in_str = True
            elif ch in '「」':
                out.append('"'); in_str = True
            else:
                out.append(ch)
        else:
            if ch == '"':
                out.append('"'); in_str = False
            else:
                out.append(ch)
    return ''.join(out)

for p in sys.argv[1:]:
    s = io.open(p, encoding='utf-8').read()
    s2 = repair(s)
    io.open(p, 'w', encoding='utf-8', newline='\n').write(s2)
    print(p, 'repaired')
