import sys

if len(sys.argv) < 2:
    print("Usage: python3 verify_labs.py <solution.sol>")
    sys.exit(1)

path = sys.argv[1]
claimed = None
spins = []
with open(path) as f:
    for line in f:
        s = line.strip()
        if not s:
            continue
        if s.startswith("#"):
            if "Energy:" in s:
                try:
                    claimed = int(float(s.split("Energy:")[-1].strip()))
                except ValueError:
                    pass
            continue
        val = int(s)
        if val in (0, 1):
            spins.append(1 if val == 1 else -1)
        elif val in (-1, 1):
            spins.append(val)
        else:
            raise ValueError(f"Invalid spin value: {val}")

n = len(spins)
energy = sum(sum(spins[i] * spins[i + k] for i in range(n - k)) ** 2 for k in range(1, n))
if claimed is not None and claimed != energy:
    print(f"FAIL: {path} | n={n} | claimed={claimed} != computed={energy}")
    sys.exit(1)

print(f"PASS: {path} | n={n} | energy={energy}")
