
# Alpha-Beta Pruning

pruned = []


def alpha_beta(tree, alpha, beta, maximizing, path="Root"):

    # Check leaf node
    if isinstance(tree, int):
        return tree, path

    if maximizing:
        value = float('-inf')
        best_path = ""

        for i, child in enumerate(tree):

            child_value, child_path = alpha_beta(
                child, alpha, beta, False,
                path + " -> " + str(i + 1)
            )

            if child_value > value:
                value = child_value
                best_path = child_path

            alpha = max(alpha, value)

            # Pruning condition
            if alpha >= beta:
                for j in range(i + 1, len(tree)):
                    pruned.append(
                        path + " -> " + str(j + 1)
                    )
                break

        return value, best_path

    else:
        value = float('inf')
        best_path = ""

        for i, child in enumerate(tree):

            child_value, child_path = alpha_beta(
                child, alpha, beta, True,
                path + " -> " + str(i + 1)
            )

            if child_value < value:
                value = child_value
                best_path = child_path

            beta = min(beta, value)

            # Pruning condition
            if beta <= alpha:
                for j in range(i + 1, len(tree)):
                    pruned.append(
                        path + " -> " + str(j + 1)
                    )
                break

        return value, best_path


# Main Program

print("Enter Game Tree as nested lists.")
print("Example: [[3, 5], [6, 9]]")

tree = eval(input("Enter game tree: "))

# Initial values
alpha = float('-inf')
beta = float('inf')

# Apply Alpha-Beta Pruning
result, path = alpha_beta(
    tree, alpha, beta, True
)

# Display Output
print("\nRoot Node Value:", result)

print("Optimal Path:", path)

print("\nPruned Paths:")

if pruned:
    for p in pruned:
        print(p)
else:
    print("No paths pruned.")

print("\nAlpha-Beta Pruning Completed.")
