"""
Dynamic Programming Assignment - Longest Common Subsequence
Implement three versions: naive recursive, memoization, and tabulation.
"""

import json
import time


# ============================================================================
# PART 1: NAIVE RECURSIVE SOLUTION
# ============================================================================

def lcs_recursive(seq1, seq2):
    """
    Find the length of longest common subsequence using pure recursion.
    
    A subsequence is a sequence that appears in the same relative order but not
    necessarily contiguous. For example, "ACE" is a subsequence of "ABCDE".
    
    Args:
        seq1 (str): First DNA sequence
        seq2 (str): Second DNA sequence
    
    Returns:
        int: Length of longest common subsequence
    
    Example:
        lcs_recursive("AGGTAB", "GXTXAYB") returns 4 (LCS is "GTAB")
    
    WARNING: This will be exponentially slow on large inputs!
    """
    # TODO: Implement naive recursive solution
    # Hint: Base case - if either sequence is empty, LCS length is 0
    # Hint: If last characters match, LCS length = 1 + LCS of remaining sequences
    # Hint: If last characters don't match, try removing last char from each sequence, take max
    
    # pass  # Delete this and write your code
    
def lcs_recursive(seq1, seq2):
    """
     Pure recursive LCS (exponential time).
    """
    # Base case: if either string is empty
    if len(seq1) == 0 or len(seq2) == 0:
        return 0

    # If last characters match
    if seq1[-1] == seq2[-1]:
        return 1 + lcs_recursive(seq1[:-1], seq2[:-1])

    # If they don't match, try both possibilities
    return max(
        lcs_recursive(seq1[:-1], seq2),
        lcs_recursive(seq1, seq2[:-1])
    )


# ============================================================================
# PART 2: MEMOIZATION (TOP-DOWN WITH CACHING)
# ============================================================================

def lcs_memoization(seq1, seq2):
    """
    Find the length of longest common subsequence using memoization.
    
    Memoization caches results of subproblems to avoid redundant calculations.
    This is a top-down approach - starts with original problem and breaks down.
    
    Args:
        seq1 (str): First DNA sequence
        seq2 (str): Second DNA sequence
    
    Returns:
        int: Length of longest common subsequence
    
    Example:
        lcs_memoization("AGGTAB", "GXTXAYB") returns 4 (LCS is "GTAB")
    """
    # TODO: Implement memoization solution
    # Hint: Create a cache dictionary to store results
    # Hint: Use tuple of (i, j) as key where i, j are positions in sequences
    # Hint: Check cache before computing, store result before returning
    # Hint: You may want to create a helper function that takes indices
    
    # pass  # Delete this and write your code
    

def lcs_memoization(seq1, seq2):
    """
    Top-down DP with caching (memoization).
    """
    cache = {}

    def helper(i, j):
        # Base case
        if i == 0 or j == 0:
            return 0

        # Check cache
        if (i, j) in cache:
            return cache[(i, j)]

        # If match
        if seq1[i - 1] == seq2[j - 1]:
            cache[(i, j)] = 1 + helper(i - 1, j - 1)
        else:
            cache[(i, j)] = max(helper(i - 1, j), helper(i, j - 1))

        return cache[(i, j)]

    return helper(len(seq1), len(seq2))


# ============================================================================
# PART 3: TABULATION (BOTTOM-UP WITH TABLE)
# ============================================================================

def lcs_tabulation(seq1, seq2):
    """
    Find the length of longest common subsequence using tabulation.
    
    Tabulation builds a table iteratively from base cases up to the solution.
    This is a bottom-up approach - starts with smallest subproblems.
    
    Args:
        seq1 (str): First DNA sequence
        seq2 (str): Second DNA sequence
    
    Returns:
        int: Length of longest common subsequence
    
    Example:
        lcs_tabulation("AGGTAB", "GXTXAYB") returns 4 (LCS is "GTAB")
    """
    # TODO: Implement tabulation solution
    # Hint: Create a 2D table where dp[i][j] = LCS length of seq1[0..i] and seq2[0..j]
    # Hint: Initialize first row and column to 0 (empty sequence cases)
    # Hint: Fill table row by row
    # Hint: If characters match: dp[i][j] = dp[i-1][j-1] + 1
    # Hint: If characters don't match: dp[i][j] = max(dp[i-1][j], dp[i][j-1])
    
    # pass  # Delete this and write your code

def lcs_tabulation(seq1, seq2):
    """
    Bottom-up DP using a table.
    """
    m, n = len(seq1), len(seq2)

    # Create DP table (m+1 x n+1)
    dp = [[0] * (n + 1) for _ in range(m + 1)]

    # Fill table
    for i in range(1, m + 1):
        for j in range(1, n + 1):

            if seq1[i - 1] == seq2[j - 1]:
                dp[i][j] = 1 + dp[i - 1][j - 1]
            else:
                dp[i][j] = max(dp[i - 1][j], dp[i][j - 1])

    return dp[m][n]



# ============================================================================
# TESTING & TIMING
# ============================================================================

def load_sequence(filename):
    """Load DNA sequence from JSON file."""
    with open(f"sequences/{filename}", "r") as f:
        return json.load(f)


def test_small_cases():
    """Test all implementations on small known cases."""
    print("= - starter_code.py:179"*70)
    print("TESTING ON SMALL CASES - starter_code.py:180")
    print("= - starter_code.py:181"*70 + "\n")
    
    test_cases = [
        ("AGGTAB", "GXTXAYB", 4),  # LCS: GTAB
        ("ABCDGH", "AEDFHR", 3),   # LCS: ADH
        ("ABC", "AC", 2),           # LCS: AC
        ("", "ABC", 0),             # LCS: empty
    ]
    
    for seq1, seq2, expected in test_cases:
        print(f"Test: '{seq1}' vs '{seq2}' - starter_code.py:191")
        print(f"Expected LCS length: {expected} - starter_code.py:192")
        
        # Test recursive
        try:
            result = lcs_recursive(seq1, seq2)
            status = "✓ PASS" if result == expected else "✗ FAIL"
            print(f"Recursive: {result} {status} - starter_code.py:198")
        except Exception as e:
            print(f"Recursive: ERROR  {str(e)} - starter_code.py:200")
        
        # Test memoization
        try:
            result = lcs_memoization(seq1, seq2)
            status = "✓ PASS" if result == expected else "✗ FAIL"
            print(f"Memoization: {result} {status} - starter_code.py:206")
        except Exception as e:
            print(f"Memoization: ERROR  {str(e)} - starter_code.py:208")
        
        # Test tabulation
        try:
            result = lcs_tabulation(seq1, seq2)
            status = "✓ PASS" if result == expected else "✗ FAIL"
            print(f"Tabulation: {result} {status} - starter_code.py:214")
        except Exception as e:
            print(f"Tabulation: ERROR  {str(e)} - starter_code.py:216")
        
        print()


def time_recursive():
    """Time the recursive solution on progressively larger inputs."""
    print("\n - starter_code.py:223" + "="*70)
    print("TIMING RECURSIVE SOLUTION - starter_code.py:224")
    print("= - starter_code.py:225"*70 + "\n")
    print("WARNING: Recursive solution will become very slow!\n - starter_code.py:226")
    
    sizes = [10, 20, 50]  # Keep small to avoid infinite wait
    
    for size in sizes:
        data = load_sequence(f"dna_{size}.json")
        seq1 = data["sequence1"]
        seq2 = data["sequence2"]
        
        print(f"Sequence length: {size} - starter_code.py:235")
        
        start = time.perf_counter()
        result = lcs_recursive(seq1, seq2)
        elapsed = time.perf_counter() - start
        
        print(f"LCS length: {result} - starter_code.py:241")
        print(f"Time: {elapsed:.4f} seconds\n - starter_code.py:242")
        
        if elapsed > 5.0:
            print("Stopping  recursive is too slow for larger inputs!\n - starter_code.py:245")
            break


def compare_all_approaches():
    """Compare all three approaches on sequences of increasing size."""
    print("\n - starter_code.py:251" + "="*70)
    print("COMPARING ALL APPROACHES - starter_code.py:252")
    print("= - starter_code.py:253"*70 + "\n")
    
    sizes = [10, 20, 50, 100, 200, 500, 1000]
    
    print(f"{'Size':<10} {'Recursive':<15} {'Memoization':<15} {'Tabulation':<15} - starter_code.py:257")
    print("" * 70)
    
    for size in sizes:
        data = load_sequence(f"dna_{size}.json")
        seq1 = data["sequence1"]
        seq2 = data["sequence2"]
        
        times = {"size": size}
        
        # Recursive (skip if too large)
        if size <= 20:
            try:
                start = time.perf_counter()
                lcs_recursive(seq1, seq2)
                times["recursive"] = time.perf_counter() - start
            except:
                times["recursive"] = None
        else:
            times["recursive"] = None
        
        # Memoization
        try:
            start = time.perf_counter()
            lcs_memoization(seq1, seq2)
            times["memoization"] = time.perf_counter() - start
        except:
            times["memoization"] = None
        
        # Tabulation
        try:
            start = time.perf_counter()
            lcs_tabulation(seq1, seq2)
            times["tabulation"] = time.perf_counter() - start
        except:
            times["tabulation"] = None
        
        # Print results
        rec_str = f"{times['recursive']:.4f}s" if times['recursive'] else "Too slow"
        mem_str = f"{times['memoization']:.4f}s" if times['memoization'] else "ERROR"
        tab_str = f"{times['tabulation']:.4f}s" if times['tabulation'] else "ERROR"
        
        print(f"{size:<10} {rec_str:<15} {mem_str:<15} {tab_str:<15} - starter_code.py:299")


if __name__ == "__main__":
    print("DYNAMIC PROGRAMMING ASSIGNMENT  STARTER CODE - starter_code.py:303")
    print("Implement the LCS functions above, then run tests.\n - starter_code.py:304")
    
    # Uncomment these as you complete each part:
    
    # test_small_cases()
    test_small_cases()
    
    # time_recursive()
    time_recursive()
    
    # compare_all_approaches()
    compare_all_approaches()
    
    print("\n⚠ Uncomment the test functions in the main block to run tests! - starter_code.py:317")