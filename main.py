# Fastest run-length encoder: one lowercase line in, e.g. aaabbc -> a3b2c1.
import sys
from itertools import groupby

data = sys.stdin.buffer.read().strip()
if data:
    # Long runs favour groupby; short runs favour a tight manual scan.
    sample = data[:512]
    transitions = sum(a != b for a, b in zip(sample, sample[1:]))
    if len(data) > 64 and transitions * 4 < len(sample):
        out = "".join(chr(c) + str(len(list(g))) for c, g in groupby(data))
    else:
        parts = []
        i, n = 0, len(data)
        while i < n:
            c = data[i]
            j = i + 1
            while j < n and data[j] == c:
                j += 1
            parts.append(chr(c))
            parts.append(str(j - i))
            i = j
        out = "".join(parts)
    sys.stdout.write(out + "\n")
