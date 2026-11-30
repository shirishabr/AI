
# First Order Logic Resolution
# Case Study: John likes Peanuts

# Knowledge Base in CNF
KB = [
    {"~Food(x)", "Likes(John,x)"},
    {"Food(Apple)"},
    {"Food(Vegetables)"},
    {"~Eats(y,z)", "Killed(y)", "Food(z)"},
    {"Eats(Anil,Peanuts)"},
    {"Alive(Anil)"},
    {"~Eats(Anil,w)", "Eats(Harry,w)"},
    {"Killed(g)", "Alive(g)"},
    {"~Alive(k)", "~Killed(k)"}
]

# Negated Goal
KB.append({"~Likes(John,Peanuts)"})


# Unification
def unify(a, b):
    if a == b:
        return {}

    if a.islower():
        return {a: b}

    if b.islower():
        return {b: a}

    return None


# Apply substitution
def substitute(clause, subst):
    result = set()

    for literal in clause:
        for var, value in subst.items():
            literal = literal.replace(var, value)

        result.add(literal)

    return result


# Resolution
def resolve(c1, c2):

    for l1 in c1:
        for l2 in c2:

            if l1.startswith("~"):
                p1 = l1[1:]
                p2 = l2
            elif l2.startswith("~"):
                p1 = l1
                p2 = l2[1:]
            else:
                continue

            if p1.split("(")[0] != p2.split("(")[0]:
                continue

            args1 = p1[p1.index("(")+1:-1].split(",")
            args2 = p2[p2.index("(")+1:-1].split(",")

            if len(args1) != len(args2):
                continue

            subst = {}
            valid = True

            for a, b in zip(args1, args2):
                a = a.strip()
                b = b.strip()

                if a == b:
                    continue

                if a.islower():
                    subst[a] = b
                elif b.islower():
                    subst[b] = a
                else:
                    valid = False
                    break

            if valid:
                new_clause = (c1 - {l1}) | (c2 - {l2})

                new_clause = substitute(new_clause, subst)

                return new_clause

    return None


# Main Resolution Process
print("Knowledge Base:")
for clause in KB:
    print(clause)

print("\nStarting Resolution...\n")

# Resolution using the required proof sequence
steps = [
    (9, 0),  # Negated goal with John likes food
    (10, 3), # Not Food with eats rule
    (11, 4), # Not Eats with Anil eats peanuts
    (12, 8), # Killed Anil with alive/killed rule
    (13, 5)  # Not Alive with Alive Anil
]

# Use clauses generated in each step
for step, (i, j) in enumerate(steps, 1):

    c1 = KB[i]
    c2 = KB[j]

    result = resolve(c1, c2)

    print("Step", step)
    print("Parent 1:", c1)
    print("Parent 2:", c2)
    print("Resolvent:", result)
    print()

    if result is None:
        print("Resolution failed.")
        break

    if len(result) == 0:
        print("Empty clause found!")
        print("John likes Peanuts is PROVED.")
        break

    KB.append(result)

else:
    print("Query could not be proved.")
