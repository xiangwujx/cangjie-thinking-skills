import io, re, sys
for p in sys.argv[1:]:
    s = io.open(p, encoding="utf-8").read()
    s2 = re.sub(r'(?m)^(   "e": .*)\]\},$', r'\1]],', s)
    if s2 != s:
        io.open(p, "w", encoding="utf-8", newline="\n").write(s2)
    print(p, "changed" if s2 != s else "unchanged")
