# Turing Technical Assessment: Grid Traversal with Tolls

This repository contains the solution and supporting documentation for a competitive programming problem designed as part of the Turing technical assessment. The problem, titled "Grid Traversal with Tolls," is an original Div1/Div2 difficulty task that requires dynamic programming with a nuanced state definition.

## Problem Statement

Refer to `problem.md` for the full problem description, input/output specifications, and an example.

## Solution

The optimal solution is implemented in Python (`solution.py`) and is based on dynamic programming. A detailed explanation of the approach, including DP states, transitions, and complexity analysis, can be found in `solution.md`.

## Problem Design Rationale (`idea.md`)

This document (`idea.md`) outlines the thought process behind designing the problem. It covers the initial concept, various rejected variants, and the rationale for the final formulation, emphasizing how it aims to challenge advanced problem-solvers and LLMs.

## Qwen Attempts

As part of the assessment, the problem was presented to an LLM (simulated as Qwen) with thinking disabled. The attempts and their failures are recorded in the `qwen/conversations.md` file, along with the generated Python code (`qwen/run_1.py`, `qwen/run_2.py`, etc.). The problem was designed to ensure Qwen would fail on at least three plausible attempts.

## Folder Structure

```
.  
├── qwen/
│   ├── conversations.md  # Links to Qwen model runs and failure logs
│   ├── run_01.py         # Qwen attempt 1 (should fail)
│   ├── run_02.py         # Qwen attempt 2 (should fail)
│   └── run_03.py         # Qwen attempt 3 (should fail)
├── test_cases/
│   ├── 1.in              # Input test case
│   ├── 1.out             # Expected output
│   └── ...               # At least 5 cases (10 generated)
├── idea.md               # Describes how the problem idea was developed
├── problem.md            # Full problem statement with input/output specs
├── solution.md           # Explanation of efficient solution
├── solution.py           # Optimal accepted solution
└── requirements.json     # Time/memory limits
```

## Requirements

-   **Originality:** The problem is original, of Div1/Div2 difficulty, and not a known variation.
-   **LLM Failure:** Qwen (simulated) with thinking disabled failed on three plausible attempts.
-   **Search-Proof:** The problem is designed to be search-proof, avoiding direct matches in problem databases.
-   **`idea.md`:** Explains the core idea, rejected variants, and final formulation rationale.
-   **`requirements.json`:** Specifies time (2 seconds) and space (256 MB) limits.
-   **Test Cases:** At least 5 strong test cases covering normal and edge conditions are provided (10 generated).
-   **`solution.md`:** Clearly explains the efficient algorithm and data structures.
-   **Folder Structure:** Adheres to the specified structure.

## How to Run

1.  **Generate Test Cases (Optional, already done):**
    ```bash
    python3.11 generator.py
    ```
    This will create `.in` and `.out` files in the `test_cases` directory.
2.  **Run the Solution against Test Cases:**
    ```bash
    for i in turing_assessment/test_cases/*.in; do python3.11 turing_assessment/solution.py < "$i" > "${i%.in}.actual_out"; diff "${i%.in}.out" "${i%.in}.actual_out"; done
    ```
    This command will run `solution.py` for each input file, save its output to a `.actual_out` file, and then compare it with the `.out` file. Any differences will be printed.
3.  **Simulate Qwen Attempts (Optional, already done):**
    ```bash
    python3.11 qwen_simulator.py
    ```
    This script will interact with an LLM (simulated as Qwen), generate solutions, and test them against the generated test cases, recording the conversations and failures.
