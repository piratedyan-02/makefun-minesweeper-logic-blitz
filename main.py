import sys, os, glob
sys.setrecursionlimit(10000)

def solve_board(R, C, M, grid):
    # constraints: (tuple of unknown indices, target)
    index = {}
    unknowns = []
    for r in range(R):
        row = grid[r]
        for c in range(C):
            if row[c] == '?':
                index[(r, c)] = len(unknowns)
                unknowns.append((r, c))
    constraints = []
    frontier = set()
    for r in range(R):
        for c in range(C):
            ch = grid[r][c]
            if ch == '?':
                continue
            cells = []
            for dr in (-1, 0, 1):
                for dc in (-1, 0, 1):
                    if dr == 0 and dc == 0:
                        continue
                    nr, nc = r + dr, c + dc
                    if 0 <= nr < R and 0 <= nc < C and grid[nr][nc] == '?':
                        cells.append(index[(nr, nc)])
            if cells:
                constraints.append((tuple(cells), ord(ch) - 48))
                frontier.update(cells)
            elif ch != '0':
                return (0, 0)  # inconsistent; should not happen
    free = [i for i in range(len(unknowns)) if i not in frontier]
    # components of frontier via shared constraints
    cell_cons = {i: [] for i in frontier}
    for ci, (cells, _) in enumerate(constraints):
        for i in cells:
            cell_cons[i].append(ci)
    seen = set()
    components = []  # list of (cells list, [(local cells, target)])
    for start in frontier:
        if start in seen:
            continue
        stack = [start]; seen.add(start); comp_cells = []; comp_cons = set()
        while stack:
            i = stack.pop(); comp_cells.append(i)
            for ci in cell_cons[i]:
                if ci not in comp_cons:
                    comp_cons.add(ci)
                    for j in constraints[ci][0]:
                        if j not in seen:
                            seen.add(j); stack.append(j)
        local = {g: k for k, g in enumerate(comp_cells)}
        lcons = [(tuple(local[g] for g in constraints[ci][0]), constraints[ci][1]) for ci in comp_cons]
        components.append((comp_cells, lcons))
    # enumerate each component: by mine count -> per-cell possible values bitmask (1=safe seen,2=mine seen)
    comp_options = []
    for comp_cells, lcons in components:
        n = len(comp_cells)
        var_cons = [[] for _ in range(n)]
        for ci, (cells, _) in enumerate(lcons):
            for v in cells:
                var_cons[v].append(ci)
        # order variables by degree descending for pruning
        order = sorted(range(n), key=lambda v: -len(var_cons[v]))
        pos = [0]*n
        for p, v in enumerate(order):
            pos[v] = p
        targets = [t for _, t in lcons]
        # remaining unassigned per constraint, and current sum
        rem = [len(cells) for cells, _ in lcons]
        cur = [0]*len(lcons)
        assign = [0]*n
        options = {}  # k -> list of bitmasks
        # suffix: none needed
        def dfs(p, mines):
            if p == n:
                masks = options.get(mines)
                if masks is None:
                    masks = [0]*n; options[mines] = masks
                for v in range(n):
                    masks[v] |= 2 if assign[v] else 1
                return
            v = order[p]
            cons = var_cons[v]
            for val in (0, 1):
                ok = True
                for ci in cons:
                    rem[ci] -= 1; cur[ci] += val
                    if cur[ci] > targets[ci] or cur[ci] + rem[ci] < targets[ci]:
                        ok = False
                if ok:
                    assign[v] = val
                    dfs(p+1, mines+val)
                for ci in cons:
                    rem[ci] += 1; cur[ci] -= val
        dfs(0, 0)
        comp_options.append((comp_cells, options))
    # combine components + free cells to hit exactly M
    # possible mine totals per suffix of components
    suffix = [set() for _ in range(len(comp_options)+1)]
    suffix[len(comp_options)] = {0}
    for i in range(len(comp_options)-1, -1, -1):
        s = set()
        for k in comp_options[i][1]:
            for rest in suffix[i+1]:
                s.add(k+rest)
        suffix[i] = s
    nf = len(free)
    # feasible (component index, k) and feasible free mine counts
    feasible_free = set()
    # prefix possible totals
    prefix = {0}
    comp_feasible_k = []
    for i, (_, options) in enumerate(comp_options):
        feas = set()
        for k in options:
            for pre in prefix:
                for rest in suffix[i+1]:
                    if 0 <= M - (pre+k+rest) <= nf:
                        feas.add(k); break
                if k in feas:
                    break
        comp_feasible_k.append(feas)
        prefix = {p+k for p in prefix for k in options}
    for tot in suffix[0]:
        f = M - tot
        if 0 <= f <= nf:
            feasible_free.add(f)
    mines = safe = 0
    for (comp_cells, options), feas in zip(comp_options, comp_feasible_k):
        for v in range(len(comp_cells)):
            mask = 0
            for k in feas:
                mask |= options[k][v]
            if mask == 2:
                mines += 1
            elif mask == 1:
                safe += 1
    if nf:
        if feasible_free == {0}:
            safe += nf
        elif feasible_free == {nf}:
            mines += nf
    return (mines, safe)

def solve_text(text):
    toks = text.split()
    if not toks:
        return ""
    it = iter(toks)
    t = int(next(it))
    out = []
    # grid rows contain '?' and digits, no spaces, so token stream works
    for _ in range(t):
        try:
            R = int(next(it)); C = int(next(it)); M = int(next(it))
        except StopIteration:
            break
        grid = [next(it) for _ in range(R)]
        a, b = solve_board(R, C, M, grid)
        out.append(f"{a} {b}")
    return "\n".join(out) + ("\n" if out else "")

def main():
    inputs = sorted(glob.glob("/input/*.in"))
    if inputs:
        os.makedirs("/output", exist_ok=True)
        for path in inputs:
            with open(path) as f:
                result = solve_text(f.read())
            name = os.path.splitext(os.path.basename(path))[0]
            with open(f"/output/{name}.out", "w") as f:
                f.write(result)
    else:
        sys.stdout.write(solve_text(sys.stdin.read()))

if __name__ == "__main__":
    main()
