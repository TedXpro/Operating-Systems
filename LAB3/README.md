# Lab 3 — Compiling Python! (MIPS32 Assembly)

Group assignment: translate the provided Python program ([`main.py`](main.py)) into an equivalent **MIPS32 Assembly** program ([`main.asm`](main.asm)) runnable in **MARS 4.5**, following the compiler phases from Session 2 and the MIPS instructions/mechanisms covered in Session 10 and [`MIPS_Instruction_Set.pdf`](../ClassCodes/Assembly/MIPS_Instruction_Set.pdf).

## Contents

1. [Assignment instructions & requirements](#1-assignment-instructions--requirements)
2. [Grading rubric (100 pts)](#2-grading-rubric-100-pts)
3. [What the Python script does (`main.py`)](#3-what-the-python-script-does-mainpy)
4. [Course material & instruction reference map](#4-course-material--instruction-reference-map)
5. [Audit of the current `main.asm`](#5-audit-of-the-current-mainasm)
6. [Running & testing in MARS 4.5](#6-running--testing-in-mars-45)

---

## 1. Assignment instructions & requirements

### Scenario

Given [`main.py`](main.py), act as a Python-to-Assembly compiler: understand its execution flow, run it, and write a single equivalent MIPS32 Assembly file (`main.asm`) that reproduces its exact behavior in MARS.

### Hard requirements *(submission is rejected if any are violated)*

1. **Single `.asm` file** containing MIPS32 code runnable in **MARS**.
2. **Allowed instructions only:** use only MIPS instructions, directives, registers, and syscalls seen in class (`Slides/Session10.pdf`, `ClassCodes/Assembly/`) and [`ClassCodes/Assembly/MIPS_Instruction_Set.pdf`](../ClassCodes/Assembly/MIPS_Instruction_Set.pdf).
3. **Same execution flow** as [`main.py`](main.py) (e.g., ask count with max validation → read & store all values → separate pass to sum even values → print array → print even sum).
4. **Properly documented** code (clear comments explaining registers, labels, memory layout, and logic).

---

## 2. Grading rubric (100 pts)

| # | Criterion | Weight | What *Excellent* requires |
| :-: | :--- | :-: | :--- |
| 1 | Use of registers | 10% | Temporary register usage is **optimal**, overwriting register values when they are no longer needed. |
| 2 | Amount of values ask | 25% | Prompts the user for how many values to enter, **enforcing** that the count does not exceed `max_values` (`5`). |
| 3 | Values ask | 35% | Prompts for as many integers as specified and **allocates dynamic memory** in primary memory (heap via `sbrk`), **not** a fixed-size array. |
| 4 | Even values sum output | 15% | Correctly calculates the **sum of even numbers** and prints it to the console. |
| 5 | Array values output | 15% | Prints **all values** stored in the array to the console. |
| | **Total** | **100%** | |

### Full level descriptions

"—" marks a level that is *NA* in the rubric.

<details>
<summary><b>1. Use of registers (10 pts)</b></summary>

| Level | Pts | Description |
| :--- | :-: | :--- |
| Excellent | 10 | The use of temporary registers is optimal, overwriting register values when they are no longer needed. |
| Satisfactory | — | NA |
| Unsatisfactory | 4 | The use of temporary registers is somewhat optimized. |
| Poor | 0 | The use of temporary registers is not optimized at all. |

</details>

<details>
<summary><b>2. Amount of values ask (25 pts)</b></summary>

| Level | Pts | Description |
| :--- | :-: | :--- |
| Excellent | 25 | The script asks the user for the amount of values to enter, enforcing that the amount does not exceed the maximum allowed. |
| Satisfactory | — | NA |
| Unsatisfactory | 10 | The script asks the user for the amount of values to enter. |
| Poor | 0 | The script does not ask the user for the amount of values to enter. |

</details>

<details>
<summary><b>3. Values ask (35 pts)</b></summary>

| Level | Pts | Description |
| :--- | :-: | :--- |
| Excellent | 35 | The script asks the user for as many integer values as specified in the previous step. You allocate dynamic memory to store the values in primary memory, not working with a fixed size array. |
| Satisfactory | 21 | The script asks the user for as many integer values as specified in the previous step. The values are stored in primary memory, working with a fixed size array. |
| Unsatisfactory | 7 | The script asks the user for as many integer values as specified in the previous step. The values are stored in the CPU. |
| Poor | 0 | The script does not ask the user for as many integer values as specified in the previous step, or the values are not stored anywhere. |

</details>

<details>
<summary><b>4. Even values sum output (15 pts)</b></summary>

| Level | Pts | Description |
| :--- | :-: | :--- |
| Excellent | 15 | The script correctly calculates the sum of even numbers, and shows it in the console. |
| Satisfactory | — | NA |
| Unsatisfactory | 6 | The calculation of the sum of even numbers is incorrect, or it is not shown in the console. |
| Poor | 0 | The script does not calculate the sum of even numbers. |

</details>

<details>
<summary><b>5. Array values output (15 pts)</b></summary>

| Level | Pts | Description |
| :--- | :-: | :--- |
| Excellent | 15 | The script shows in the console all the values in the array. |
| Satisfactory | — | NA |
| Unsatisfactory | 6 | The script partially shows in the console the values in the array or shows incorrect values. |
| Poor | 0 | The script does not show in the console any value of the array. |

</details>

### Where points are easily lost

* **Criterion 3 (14–28 pts at stake):** Using `.space 20` (a fixed-size static array for 5 ints) caps you at **Satisfactory (21/35)** instead of **Excellent (35/35)**. You must allocate exactly `n_values * 4` bytes dynamically at runtime with **`sbrk` (syscall `9`)**.
* **Criterion 1 (6–10 pts at stake):** Keeping dead values in separate `$t` registers instead of overwriting registers once their values are no longer needed drops register usage from **10** to **4** (or **0**).
* **Execution flow requirement:** Computing `even_sum` inside the input loop instead of traversing the stored array in a separate pass diverges from `main.py`'s execution flow.
* **Edge cases (`n_values <= 0`):** Passing `0` or a negative count directly to `sbrk` can misbehave or crash; skipping allocation when `n_values <= 0` keeps `[]` / `0` matching Python cleanly.

---

## 3. What the Python script does (`main.py`)

```python
int_values = []
max_values = 5

if __name__ == '__main__':
    n_values = 6
    even_sum = 0

    while n_values > max_values:
        n_values = int(input('How many values do you want to enter? '))

        if n_values > max_values:
            print(f'{max_values} is the maximum amount allowed')

    for i in range(n_values):
        int_values.append(int(input(f'Enter value {i + 1}: ')))

    for value in int_values:
        if value % 2 == 0:
            even_sum += value

    print(f'The values are {str(int_values)}')
    print(f'The sum of even values is {even_sum}')
```

### Python → MIPS32 execution flow mapping

| Step | Python (`main.py`) | MIPS32 equivalent |
| :--- | :--- | :--- |
| Global data | `int_values = []`, `max_values = 5` | `.data`: `int_values: .word 0` (heap pointer), `max_values: .word 5`, prompt/format `.asciiz` strings |
| Init | `n_values = 6`, `even_sum = 0` | `li` into temporary registers; `lw` `max_values` |
| Count validation loop | `while n_values > max_values:` | `ble` exit test, syscall `4` (prompt), syscall `5` (`read_int`), warning if `> max_values`, `j` loop |
| Dynamic memory | `int_values.append(...)` (grows dynamically) | Skip if `n_values <= 0`; else `sll $a0, n_values, 2` (`n * 4` bytes), syscall `9` (`sbrk`), `sw $v0, int_values` |
| Input loop | `for i in range(n_values):` | `bge` exit test, print `Enter value {i+1}: `, syscall `5`, `sw $v0, 0(ptr)`, advance `ptr += 4`, `i += 1` |
| Even-sum loop | `for value in int_values: if value % 2 == 0:` | Separate traversal over heap array: `lw`, check remainder with `div`/`mfhi` (or `andi ..., 1`), `bne ..., $zero`, `add` |
| Array output | `print(f'The values are {str(int_values)}')` | Print `The values are [`, loop values with `, ` between elements (none before first), print `]\n` |
| Sum output & exit | `print(f'The sum of even values is {even_sum}')` | Syscall `4` prefix, syscall `1` (`even_sum`), newline, syscall `10` (`exit`) |

---

## 4. Course material & instruction reference map

| Course Resource | What it covers for Lab 3 |
| :--- | :--- |
| [`Slides/Session1&2.pdf`](../Slides/Session1&2.pdf) (slides 55–64) | Compiled vs. interpreted languages; the 4 phases of a compiler (lexicographical → syntactical → semantical → code generation). |
| [`Slides/Session10.pdf`](../Slides/Session10.pdf) | MIPS32 basics, registers (`$zero`, `$v0–$v1`, `$a0–$a3`, `$t0–$t9`, `$s0–$s7`, `$ra`), syscalls `1/4/5/8/10`, `.data`/`.text` layout, arithmetic (`add`, `sub`, `mul`, `div` → `$lo`/`$hi`), data transfer (`lw`, `sw`, `la`, `li`, `move`), branching (`beq`, `bne`, `bgt`, `blt`, `j`, `jal`, `jr`), arrays. |
| [`ClassCodes/Assembly/MIPS_Instruction_Set.pdf`](../ClassCodes/Assembly/MIPS_Instruction_Set.pdf) | Complete allowed reference: adds `addi`, `sll`, `andi`, `mfhi`, `mflo`, `ble`, `bge`, and **syscall `9` (`sbrk`)** for dynamic heap allocation. |
| [`ClassCodes/Assembly/hello_world.asm`](../ClassCodes/Assembly/hello_world.asm) | `.data` `.asciiz`, `j main`, syscall `4` (`print_string`), syscall `10` (`exit`). |
| [`ClassCodes/Assembly/ask_int.asm`](../ClassCodes/Assembly/ask_int.asm) | Syscall `5` (`read_int`) → `$v0`, `move $a0, $v0`, syscall `1` (`print_int`). |
| [`ClassCodes/Assembly/if_else.asm`](../ClassCodes/Assembly/if_else.asm) | Conditional branching (`bgt`) + unconditional `j end_if`. |
| [`ClassCodes/Assembly/loop.asm`](../ClassCodes/Assembly/loop.asm) | Counter-controlled loop (`li`, `beq`, `addi`, `j start_loop`). |
| [`ClassCodes/Assembly/example_in_deck.asm`](../ClassCodes/Assembly/example_in_deck.asm) & [`method_call.asm`](../ClassCodes/Assembly/method_call.asm) | Loading `.word` from `.data` (`lw`) and non-nested subroutines (`jal` / `jr $ra`). |

---

## 5. Audit of the current `main.asm`

[`LAB3/main.asm`](main.asm) was audited line by line against `main.py`, `MIPS_Instruction_Set.pdf`, `Session10.pdf`, and all 5 rubric criteria, and tested live in **MARS 4.5** against **Python 3** across 6 test cases.

### 5.1 Live verification results (MARS 4.5 vs. `main.py`)

| Test Case | Input | Output Match (`main.asm` vs `main.py`) |
| :--- | :--- | :---: |
| Normal input | `3` → `10, 7, 4` | ✅ Exact match (`[10, 7, 4]`, sum `14`) |
| Exceed max retry | `8`, `6`, `2` → `-4, 5` | ✅ Exact match (2 warnings, `[-4, 5]`, sum `-4`) |
| Upper boundary (`max_values = 5`) | `5` → `1, 2, 3, 4, 5` | ✅ Exact match (`[1, 2, 3, 4, 5]`, sum `6`) |
| Zero values | `0` | ✅ Exact match (`[]`, sum `0`, skips `sbrk`) |
| Negative count | `-2` | ✅ Exact match (`[]`, sum `0`, skips `sbrk`) |
| Negative evens/odds & zero | `4` → `-6, -3, 0, 8` | ✅ Exact match (`[-6, -3, 0, 8]`, sum `2`) |

### 5.2 Requirements & rubric audit

| Check / Criterion | Weight | Current Status | Notes |
| :--- | :-: | :---: | :--- |
| Single `.asm` runnable in MARS 4.5 | Req | ✅ Pass | Assembles and runs cleanly with zero errors/warnings. |
| Only allowed MIPS instructions & syscalls | Req | ✅ Pass | Every instruction (`j`, `li`, `la`, `lw`, `sw`, `move`, `ble`, `bge`, `bne`, `beq`, `sll`, `addi`, `add`, `div`, `mfhi`, `syscall 1/4/5/9/10`) is explicitly in `MIPS_Instruction_Set.pdf` / Session 10. |
| Exact Python execution flow | Req | ✅ Pass | Preserves all 4 stages separately (count loop → dynamic alloc + input loop → even-sum loop → print array & sum). |
| Properly documented | Req | ⚠️ Minor | Well-documented overall, but line 88 has a leftover placeholder comment (`# input + storage instructions`). |
| **1. Use of registers** | **10%** | ⚠️ **Can be improved** | **Main rubric risk — see §5.3 below.** Currently uses 7 temporary registers (`$t0`–`$t6`) and only reuses `$t1` once in `sum_loop`. |
| **2. Amount of values ask** | **25%** | ✅ Excellent (25/25) | Loops until `n_values <= max_values` and prints `5 is the maximum amount allowed`. |
| **3. Values ask (dynamic memory)** | **35%** | ✅ Excellent (35/35) | Dynamically allocates `n_values * 4` bytes on the heap with `sll` + `sbrk` (syscall `9`), saves pointer in `int_values`, and safely skips allocation if `n_values <= 0`. |
| **4. Even values sum output** | **15%** | ✅ Excellent (15/15) | Correctly sums positive, negative, and zero even integers via `div`/`mfhi` and prints the result. |
| **5. Array values output** | **15%** | ✅ Excellent (15/15) | Traverses the heap array and prints `[v1, v2, ...]` matching Python's `str(int_values)` exactly. |

### 5.3 Improvement opportunity: Register optimization (Criterion 1 — 10%)

Right now [`main.asm`](main.asm) uses **7 temporary registers (`$t0`–`$t6`)**:

* `$t1` (`max_values`) becomes **dead at `end_count_loop` (line 68)**, yet `end_allocation` allocates brand-new `$t3` (array pointer) and `$t4` (loop counter) while leaving `$t1` completely unused throughout `input_loop`.
* In `sum_loop` (lines 125–138), `$t6` is allocated solely for the 2-line remainder (`mfhi $t6` → `bne $t6, $zero, not_even`), even though `$t1` (divisor `2`) is no longer needed once `div` finishes, or `andi` doesn't need a divisor register at all.
* Once `input_loop` finishes, the advancing pointer already sits at `end_ptr = base + n_values * 4` — so overwriting `$t0` (`n_values`, no longer needed!) with `end_ptr` lets both `sum_loop` and `output_loop` terminate on `bge curr_ptr, end_ptr` without needing a separate loop counter register at all!

| Version | Registers used | Live reuse highlights |
| :--- | :--- | :--- |
| **Current `main.asm`** | **7** (`$t0`–`$t6`) | Only reuses `$t1` (`max_values` → divisor `2`); leaves `$t1` idle during `input_loop` and allocates `$t5`, `$t6`. |
| **Optimized (counter kept)** | **6** (`$t0`–`$t5`) | Reuses `$t1` immediately as `curr_ptr` in `input_loop`, `$t3` as `i`, `$t4` as current value, and `$t5` as divisor `2` overwritten immediately by `mfhi $t5` (eliminates `$t6`). |
| **Fully optimal (`end_ptr`)** | **5** (`$t0`–`$t4`) | Same as above, plus after `input_loop` overwrites `$t0` (`n_values`) with `end_ptr` (already computed in `$t1`!). Then `sum_loop` uses `$t0` (`end_ptr`), `$t1` (`curr_ptr`), `$t2` (`even_sum`), `$t3` (value), `$t4` (`2` → `mfhi $t4`, or `andi $t4, $t3, 1`), and `output_loop` reuses `$t3` as `base_ptr` to skip the leading comma! |

Reducing from **7 temporary registers (`$t0`–`$t6`)** down to **5 (`$t0`–`$t4`)** directly satisfies *"The use of temporary registers is optimal, overwriting register values when they are no longer needed"* for full **10/10** on Criterion 1 without changing any behavior or readability.

---

## 6. Running & testing in MARS 4.5

### MARS GUI (interactive)

1. Open `ClassCodes/Assembly/Mars4_5 (1).jar` (`java -jar "ClassCodes/Assembly/Mars4_5 (1).jar"`).
2. **File → Open** `LAB3/main.asm`.
3. Press **F3** to assemble, then **F5** to run, and interact in the **Run I/O** pane.

### MARS CLI (automated comparison with `main.py`)

From the repository root (`OperatingSystems/`):

```powershell
# Run Python reference
"3`n10`n7`n4`n" | python LAB3\main.py

# Run MIPS32 assembly in MARS 4.5 (nc = suppress copyright banner)
"3`n10`n7`n4`n" | java -jar "ClassCodes\Assembly\Mars4_5 (1).jar" nc LAB3\main.asm
```

### Pre-submission checklist

- [ ] Single `.asm` file (`main.asm`) assembles cleanly in MARS 4.5 (F3) with zero errors.
- [ ] All instructions/syscalls come strictly from `Session10.pdf` and `MIPS_Instruction_Set.pdf`.
- [ ] Temporary register reuse is optimal (and header register table matches the code).
- [ ] Remove stray outline comment (`# input + storage instructions` on line 88).
- [ ] Verified in MARS on: normal input, count `> 5` (warning + retry), count `= 5`, count `= 0`, negative count, and negative even/odd values.
