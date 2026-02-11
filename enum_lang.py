import os
import re
from itertools import islice, permutations, product

SOLUTIONS_PATH = "./solutions/"

L1 = {"a", "ac", "baa", "bcba"}
L2 = {"abcc", "b", "bb", "baa"}
L3 = {"abc", "ba", "c", "cbaa"}
L4 = {"a", "acbb", "bac", "ca"}
L5 = {"b", "bc", "caba", "cab"}
L6 = {"bca", "aa", "c", "abac"}
L7 = {"ac", "b"}
L8 = {"cb", "a"}
L9 = {"ba", "c"}
L10 = {"ca", "b"}


def solve_comb_enum(set_a, set_b, set_c):
    reg = re.compile("^(" + "|".join(set_c) + ")+$")
    first_prod = ["".join(x) for x in product(set_a, repeat=2)]
    second_prod = ["".join(x) for x in product(set_b, repeat=3)]

    result = set()

    for a in first_prod:
        for b in second_prod:
            combined = a + b
            if len(combined) > 5 and not reg.fullmatch(combined):
                result.add(combined)

    return sorted(result, key=lambda x: (len(x), x))[:10]


L11 = solve_comb_enum(L1, L2, L7)
L12 = solve_comb_enum(L2, L3, L8)
L13 = solve_comb_enum(L3, L4, L9)
L14 = solve_comb_enum(L4, L5, L10)
L15 = solve_comb_enum(L5, L6, L7)
L16 = solve_comb_enum(L6, L1, L8)
L17 = solve_comb_enum(L6, L5, L9)
L18 = solve_comb_enum(L5, L4, L10)
L19 = solve_comb_enum(L4, L3, L7)
L20 = solve_comb_enum(L3, L2, L8)
L21 = solve_comb_enum(L2, L1, L9)
L22 = solve_comb_enum(L1, L6, L10)

if not os.path.exists(SOLUTIONS_PATH):
    os.makedirs(SOLUTIONS_PATH)

for i in range(11, 23):
    with open(f"{SOLUTIONS_PATH}L{i}.txt", "w") as f:
        lang = globals()[f"L{i}"]
        f.write("\n".join(lang))

print(
    f"Enumeration languages have been generated and saved in the '{SOLUTIONS_PATH}' directory."
)


def perm_unique(dct):
    items = list(dct.items())
    n = sum(count for item, count in items)

    def generate(level, path):
        if level == n:
            yield tuple(path)
            return
        for i, (item, count) in enumerate(items):
            if count > 0:
                items[i] = (item, count - 1)
                path.append(item)
                yield from generate(level + 1, path)
                path.pop()
                items[i] = (item, count)

    return generate(0, [])


def solve_linear_enum(coef_a, coef_b, cons):
    print("Solving for coefficients:", coef_a, coef_b, cons)
    results = []
    b_count = 1

    while len(results) < 10:
        rhs = coef_b * b_count + cons
        a_count = rhs // coef_a
        if rhs % (coef_a * 2) == 0 and coef_b * b_count + coef_a * a_count > 5:
            perms = perm_unique({"aa": a_count // 2, "b": b_count})
            unique_perms = set("".join(p) for p in perms)
            results.extend(sorted(unique_perms, key=lambda x: (len(x), x)))
        b_count += 1

    return results[:10]


L47 = solve_linear_enum(2, 9, 3)
L48 = solve_linear_enum(4, 7, 3)
L49 = solve_linear_enum(6, 5, 3)
L50 = solve_linear_enum(8, 3, 3)
L51 = solve_linear_enum(3, 8, 2)
L52 = solve_linear_enum(5, 6, 2)
L53 = solve_linear_enum(7, 4, 2)
L54 = solve_linear_enum(9, 2, 2)

for i in range(47, 55):
    with open(f"{SOLUTIONS_PATH}L{i}.txt", "w") as f:
        lang = globals()[f"L{i}"]
        f.write("\n".join(lang))

print(
    f"Linear enumeration languages have been generated and saved in the '{SOLUTIONS_PATH}' directory."
)


def prefixes(s):
    return {s[:i] for i in range(len(s) + 1)}


def suffixes(s):
    return {s[i:] for i in range(len(s) + 1)}


def solve_pref_suff_enum(cl, chl, cr, chr, is_suff):
    results = set()
    max = 6

    while len(results) < 10:
        for left_count in range(0, max + 1):
            right_count = max - left_count

            for perm in perm_unique({chl: left_count, chr: right_count}):
                combined = "".join(perm)
                sets = suffixes if is_suff else prefixes

                valid = True

                for str in sets(combined):
                    if cl * str.count(chl) < cr * str.count(chr):
                        valid = False
                        break

                if valid and len(combined) > 5:
                    results.add(combined)

        max += 1

    return sorted(results, key=lambda x: (len(x), x))[:10]


L55 = solve_pref_suff_enum(2, "a", 1, "b", False)
L56 = solve_pref_suff_enum(2, "b", 1, "a", False)
L57 = solve_pref_suff_enum(1, "a", 2, "b", False)
L58 = solve_pref_suff_enum(1, "b", 2, "a", False)
L59 = solve_pref_suff_enum(2, "a", 1, "b", True)
L60 = solve_pref_suff_enum(2, "b", 1, "a", True)
L61 = solve_pref_suff_enum(1, "a", 2, "b", True)
L62 = solve_pref_suff_enum(1, "b", 2, "a", True)

for i in range(55, 63):
    with open(f"{SOLUTIONS_PATH}L{i}.txt", "w") as f:
        lang = globals()[f"L{i}"]
        f.write("\n".join(lang))

print(
    f"Prefix and Suffix enumeration languages have been generated and saved in the '{SOLUTIONS_PATH}' directory."
)
