import os

LINE = "print('\\n'.join((s:=(f:=lambda b:b if '0' not in b else next((r for i in[b.index('0')] for n in '123456789' if n not in b[i//9*9:i//9*9+9]+b[i%9::9]+''.join(b[r*9+c] for r in range(i//27*3,i//27*3+3) for c in range(i%9//3*3,i%9//3*3+3)) and(r:=f(b[:i]+n+b[i+1:]))),None))('530070000600195000098000060800060003400803001700020006060000280000419005000080079'))[i:i+9] for i in range(0,81,9)))"

assert 1 <= len(LINE) <= 500
assert "\n" not in LINE

out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as fh:
    fh.write(LINE + "\n")
