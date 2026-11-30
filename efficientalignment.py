

GAP_PENALTY = 30

MISMATCH_COST = {
    'A': {'A': 0, 'C': 110, 'G': 48, 'T': 94},
    'C': {'A': 110, 'C': 0, 'G': 118, 'T': 48},
    'G': {'A': 48, 'C': 118, 'G': 0, 'T': 110},
    'T': {'A': 94, 'C': 48, 'G': 110, 'T': 0}
}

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

def align(rowstring, colstring):
    dp = [[i*GAP_PENALTY for i in range(len(colstring) + 1)] for _ in range(2)]

    for i in range(1, len(rowstring) + 1):
        dp[1][0] = i*GAP_PENALTY
        for j in range(1, len(colstring) + 1):
            first, second = rowstring[i - 1], colstring[j - 1]
            dp[1][j] = min(dp[0][j] + GAP_PENALTY, dp[1][j-1] + GAP_PENALTY,
                                   dp[0][j - 1] + MISMATCH_COST[first][second])
        dp[0], dp[1] = dp[1], dp[0]
    return dp[0]



def align_backwards(rowstring, colstring):
    return align(rowstring[::-1], colstring[::-1])

def memory_efficient_alignment_helper(rowstring, mid, colstring):
    left_score = align(rowstring[:mid], colstring)
    right_score = align_backwards(rowstring[mid:], colstring)
    right_score.reverse()
    for i in range(len(left_score)):
        if left_score[i] + right_score[i] > maxima:
            maxima = left_score[i] + right_score[i]
            max_index = i
    return min(range(len(left_score)), key=lambda j: left_score[j] + right_score[j])

def memory_efficient_alignment(string1, string2):
    rowstring = string1 if len(string1) >= len(string2) else string2
    colstring = string2 if len(string1) >= len(string2) else string1
    if len(string1) <= 1 or len(string2) <= 1:
        return basic_alignment(string1, string2)

    if len(string1) < len(string2):
        cost, aligned2, aligned1 = memory_efficient_alignment(string2, string1)
        return cost, aligned1, aligned2

    mid = len(rowstring) // 2
    max_index = memory_efficient_alignment_helper(rowstring, mid, colstring)
    leftcost, leftx, lefty = memory_efficient_alignment(rowstring[:mid], colstring[:max_index])
    rightcost, rightx, righty = memory_efficient_alignment(rowstring[mid:], colstring[max_index:])
    return rightcost + leftcost, leftx + rightx, lefty + righty

if __name__ == "__main__":
    print(memory_efficient_alignment("AGCT", "AGT"))