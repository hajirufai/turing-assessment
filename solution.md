# Solution: Grid Traversal with Tolls

## Efficient Solution Approach

This problem can be efficiently solved using **Dynamic Programming (DP)**. The key insight is that our state needs to capture not only the current cell `(i, j)` but also whether we have already used our special power to halve a toll. Since we can use the power at most once, we need two distinct states for each cell.

### DP State Definition

We define a 3D DP array, `dp[i][j][k]`, where:

-   `i`: Represents the current row (from `0` to `R-1`).
-   `j`: Represents the current column (from `0` to `C-1`).
-   `k`: A binary flag (`0` or `1`):
    -   `k = 0`: Denotes the minimum total toll to reach cell `(i, j)` **without having used the special power yet**.
    -   `k = 1`: Denotes the minimum total toll to reach cell `(i, j)` **having already used the special power exactly once** on some previous cell in the path, or at the current cell `(i, j)`.

Initialize all `dp` values to infinity, except for the base cases.

### Base Cases

For the starting cell `(0, 0)`:

-   `dp[0][0][0] = T[0][0]` (Cost to reach `(0,0)` without using power).
-   `dp[0][0][1] = T[0][0] // 2` (Cost to reach `(0,0)` by using power *at* `(0,0)`).

### DP Transitions

We iterate through the grid from `(0, 0)` to `(R-1, C-1)`. For each cell `(i, j)` (excluding `(0, 0)` which is the base case), we calculate `dp[i][j][0]` and `dp[i][j][1]` based on the values from its top neighbor `(i-1, j)` and left neighbor `(i, j-1)`.

1.  **Calculating `dp[i][j][0]` (No power used yet to reach `(i,j)`):**
    To reach `(i, j)` without using the power, we must have come from a state where the power was also not used. We take the minimum of coming from `(i-1, j)` or `(i, j-1)` and add the current cell's toll `T[i][j]`.
    `dp[i][j][0] = min(dp[i-1][j][0], dp[i][j-1][0]) + T[i][j]`
    (Boundary conditions: if `i=0`, only consider `dp[i][j-1][0]`; if `j=0`, only consider `dp[i-1][j][0]`).

2.  **Calculating `dp[i][j][1]` (Power already used to reach `(i,j)`):**
    This is the more complex transition, as the power could have been used in two ways:

    a.  **Power was used *before* reaching `(i,j)`:** We arrive at `(i, j)` from `(i-1, j)` or `(i, j-1)`, and the power was already utilized on one of those paths. In this case, we simply add the current cell's full toll `T[i][j]`.
        `cost_from_prev_used = min(dp[i-1][j][1], dp[i][j-1][1]) + T[i][j]`

    b.  **Power is used *at* cell `(i,j)`:** We arrive at `(i, j)` from `(i-1, j)` or `(i, j-1)` *without* having used the power yet (`k=0` state), and we decide to use the power on `T[i][j]`, halving its cost. We add `T[i][j] // 2`.
        `cost_used_at_current = min(dp[i-1][j][0], dp[i][j-1][0]) + (T[i][j] // 2)`

    `dp[i][j][1]` will be the minimum of these two possibilities:
    `dp[i][j][1] = min(cost_from_prev_used, cost_used_at_current)`
    (Again, apply boundary conditions for `i=0` or `j=0`).

### Final Result

The minimum total toll to reach the bottom-right cell `(R-1, C-1)` will be the minimum of `dp[R-1][C-1][0]` (if we never used the power) and `dp[R-1][C-1][1]` (if we used the power exactly once).

`min_total_toll = min(dp[R-1][C-1][0], dp[R-1][C-1][1])`

### Data Structures

-   `T`: A 2D list (or array) of size `R x C` to store the toll values. `O(R*C)` space.
-   `dp`: A 3D list (or array) of size `R x C x 2` to store the DP states. `O(R*C)` space.

### Time and Space Complexity

-   **Time Complexity:** `O(R*C)`. We visit each cell `(i, j)` once, and for each cell, we perform a constant number of operations to calculate its two DP states.
-   **Space Complexity:** `O(R*C)`. This is due to the `T` array and the `dp` array. For `R, C <= 1000`, this means `1000 * 1000 * 2` integers, which is `2 * 10^6` integers. Each integer can be up to `10^6 * (1000+1000-1) / 2` (approx sum of tolls on path), which can be `~10^9`, fitting within standard integer types in Python (which handle arbitrary precision integers) and typical `int` sizes in C++/Java. The total memory for the DP table would be well within limits (e.g., `2 * 10^6 * 8 bytes/int = 16 MB`).
