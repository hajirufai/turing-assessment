
import sys

def solve():
    R, C = map(int, sys.stdin.readline().split())
    T = []
    for _ in range(R):
        T.append(list(map(int, sys.stdin.readline().split())))

    # dp[i][j][0]: min cost to reach (i,j) without using the power yet.
    # dp[i][j][1]: min cost to reach (i,j) having used the power exactly once.
    dp = [[[float("inf")] * 2 for _ in range(C)] for _ in range(R)]

    # Base case for (0,0)
    dp[0][0][0] = T[0][0]  # Cost to reach (0,0) without using power
    dp[0][0][1] = T[0][0] // 2  # Cost to reach (0,0) using power at (0,0)

    for i in range(R):
        for j in range(C):
            if i == 0 and j == 0:
                continue  # Base case already handled

            current_toll = T[i][j]
            halved_toll = T[i][j] // 2

            # Calculate dp[i][j][0] (no power used yet)
            # Must come from a state where no power was used
            cost_from_up_no_power = float("inf")
            cost_from_left_no_power = float("inf")

            if i > 0:
                cost_from_up_no_power = dp[i-1][j][0]
            if j > 0:
                cost_from_left_no_power = dp[i][j-1][0]
            
            dp[i][j][0] = min(cost_from_up_no_power, cost_from_left_no_power) + current_toll

            # Calculate dp[i][j][1] (power already used exactly once)
            # This can happen in two ways:
            # 1. Power was used BEFORE reaching (i,j) (i.e., at (i-1,j) or (i,j-1)), and we add current_toll
            # 2. Power is used AT cell (i,j), meaning we came from a state where power was NOT used,
            #    and we add halved_toll

            # Option 1: Power used before (i,j)
            cost_from_up_power_used_before = float("inf")
            cost_from_left_power_used_before = float("inf")
            if i > 0:
                cost_from_up_power_used_before = dp[i-1][j][1]
            if j > 0:
                cost_from_left_power_used_before = dp[i][j-1][1]
            
            min_cost_power_used_before = min(cost_from_up_power_used_before, cost_from_left_power_used_before) + current_toll

            # Option 2: Power used AT (i,j)
            cost_from_up_power_used_now = float("inf")
            cost_from_left_power_used_now = float("inf")
            if i > 0:
                cost_from_up_power_used_now = dp[i-1][j][0] + halved_toll
            if j > 0:
                cost_from_left_power_used_now = dp[i][j-1][0] + halved_toll
            
            min_cost_power_used_now = min(cost_from_up_power_used_now, cost_from_left_power_used_now)
            
            dp[i][j][1] = min(min_cost_power_used_before, min_cost_power_used_now)

    print(min(dp[R-1][C-1][0], dp[R-1][C-1][1]))

solve()

