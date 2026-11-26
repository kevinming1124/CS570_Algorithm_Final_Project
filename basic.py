import sys
import time
import resource

GAP_PENALTY = 30

MISMATCH_COST = {
    'A': {'A': 0, 'C': 110, 'G': 48, 'T': 94},
    'C': {'A': 110, 'C': 0, 'G': 118, 'T': 48},
    'G': {'A': 48, 'C': 118, 'G': 0, 'T': 110},
    'T': {'A': 94, 'C': 48, 'G': 110, 'T': 0}
}

def generate_string(base, indices):
    result = base
    pre_result = base
    for index in indices:
        result = result[:index+1] + pre_result + result[index+1:]
        pre_result = result
    return result

def basic_alignment(X, Y):
    
    dp = compute_dp_table(X, Y)
    
    aligned_X, aligned_Y = traceback(dp, X, Y)
    
    return dp[len(X)][len(Y)], aligned_X, aligned_Y

def compute_dp_table(X, Y):
    # Initialize the DP table
    m, n = len(X), len(Y)
    dp = [[0] * (n + 1) for _ in range(m + 1)]
    dp[0][0] = 0
    for i in range(1, m + 1):
        dp[i][0] = i * GAP_PENALTY
    for j in range(1, n + 1):
        dp[0][j] = j * GAP_PENALTY
    
    # Recurrence formula
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            cost_match = dp[i - 1][j - 1] + MISMATCH_COST[X[i - 1]][Y[j - 1]]
            cost_gap_X = dp[i - 1][j] + GAP_PENALTY
            cost_gap_Y = dp[i][j - 1] + GAP_PENALTY
            dp[i][j] = min(cost_match, cost_gap_X, cost_gap_Y)
            
    return dp        
    
def traceback(dp, X, Y):
    i, j = len(X), len(Y)
    aligned_X, aligned_Y = "", ""
    while i > 0 or j > 0:
        if  i > 0 and j > 0 and dp[i][j] == dp[i - 1][j - 1] + MISMATCH_COST[X[i - 1]][Y[j - 1]]:
            aligned_X = X[i - 1] + aligned_X
            aligned_Y = Y[j - 1] + aligned_Y
            i -= 1
            j -= 1
        elif i > 0 and dp[i][j] == dp[i - 1][j] + GAP_PENALTY:
            aligned_X = X[i - 1] + aligned_X
            aligned_Y = "_" + aligned_Y
            i -= 1
        else:
            aligned_X = "_" + aligned_X
            aligned_Y = Y[j - 1] + aligned_Y
            j -= 1
    return aligned_X, aligned_Y

def read_input(file_path):
        with open(file_path, "r") as file:
            lines = [line.strip() for line in file if line.strip()]

        base_X = lines[0]
        indices_X = []
        indices_Y = []

        i = 1

        while i < len(lines) and lines[i].isdigit():
            indices_X.append(int(lines[i]))
            i += 1

        # Read the second base string
        base_Y = lines[i]
        i += 1

        while i < len(lines):
            indices_Y.append(int(lines[i]))
            i += 1

        # Generate the final sequences
        X = generate_string(base_X, indices_X)
        Y = generate_string(base_Y, indices_Y)

        return X, Y

def write_output(file_path, cost, aligned_X,aligned_Y, elapsed_ms, memory_kb):
    with open(file_path, "w") as file:
        file.write(f"{cost}\n")
        file.write(f"{aligned_X}\n")
        file.write(f"{aligned_Y}\n")
        file.write(f"{elapsed_ms}\n")
        file.write(f"{memory_kb}\n")


def main():
    input_path = sys.argv[1]
    output_path = sys.argv[2]
    X, Y = read_input(input_path)
    start_time = time.time()
    cost, aligned_X, aligned_Y = basic_alignment(X, Y)
    end_time = time.time()
    elapsed_ms = (end_time - start_time) * 1000
    memory_kb = resource.getrusage(
        resource.RUSAGE_SELF
    ).ru_maxrss
    write_output(
        output_path,
        cost,
        aligned_X,
        aligned_Y,
        elapsed_ms,
        memory_kb
    )
    
if __name__ == "__main__":
    main()