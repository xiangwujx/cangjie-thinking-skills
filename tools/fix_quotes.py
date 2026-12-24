import io, re, sys

CJK = re.compile(r'[\u3000-\u303f\u4e00-\u9fff\uff00-\uffef]')

def fix(s):
    out = []
    open_q = True
    n = len(s)
    for i, ch in enumerate(s):
        if ch == '"':
            prev = s[i-1] if i > 0 else ''
            nxt = s[i+1] if i+1 < n else ''
            if CJK.match(prev or '') or CJK.match(nxt or ''):
                out.append('「' if open_q else '」')
                open_q = not open_q
                continue
        out.append(ch)
    return ''.join(out)

for p in sys.argv[1:]:
    s = io.open(p, encoding='utf-8').read()
    s2 = fix(s)
    if s2 != s:
        io.open(p, 'w', encoding='utf-8', newline='\n').write(s2)
    print(p, 'changed' if s2 != s else 'unchanged')
