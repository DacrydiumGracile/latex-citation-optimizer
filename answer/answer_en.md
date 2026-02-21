The task is quite extensive, so please be patient. (There will be nice pictures at the end :) )
### Towards a Problem Statement
#### A Minimal Example
Let's consider a slightly more extensive example of a `.tex` document than the one suggested by the question author (see previous versions of the question).
```latex
\documentclass[a4paper,10pt]{article}
\usepackage[margin=2cm]{geometry}
\usepackage[T1]{fontenc}
\usepackage[utf8]{inputenc}
\usepackage[backend=biber,style=chem-rsc]{biblatex}
\usepackage{color}
\usepackage{multicol}
\DeclareFieldFormat{labelnumber}{\textcolor{red}{#1}}

\addbibresource{\jobname.bib}
\begin{document}
\begin{enumerate}
\item This article is based on the works\autocite{A1,A2,A3,A4,A5,A6,A7,A8,A9,A10,A11,A12,A13,A14,A15,A16,A17,A18,A19,A20} of the famous author AAA.
\item We first examine earlier work\autocite{A1,A3,A5,A7,A9,A11} that laid the foundation for subsequent research.
\item As the author himself notes, they were inspired by the works\autocite{B1,B2,B3,B4,B5,B6,B7,B8,B9} of another famous author BBB.
\item At the same time, as the author of the CCC notes in his works\autocite{C1,C2,C3,C4,C5}. The famous work `TEST'\autocite{A1} is based largely not only on the works\autocite{B1,B3,B5,B7,B9} of the early twentieth century, but also on the later works\autocite{B2,B4,B6,B8} of the author BBB. 
\item The later works\autocite{A10,A12,A14,A16,A18,A20,B3,B5,B7} of the author AAA and author BBB were researched and analyzed by the author DDD in his equally well-known articles\autocite{D1,D2,D3,D4,D5,D6}.
\item Contemporaries often refer to articles\autocite{D1,D3,D5} that were included in the famous TTT magazine. At the same time, they forget that the articles\autocite{D2,D4,D6} that were included in the lesser-known MMM magazine laid the foundation for further research.
\item I'm tired of making things up :), but we'll refer to some of their works\autocite{A16,A20,A18,A14}. And also these\autocite{A1,A3,A5,A7,C1,C5,C3} and\autocite{A13,A15,C1,C2,E1,E2}.
\end{enumerate}
\begin{multicols}{6}
\printbibliography[title={Ref}]
\end{multicols}
\end{document}
```
At the same time, everything in the corresponding `.bib` file is as simple as possible:
```bib
@article{A1,
author = {A1}
}

...

@article{A20,
author = {A20}
}

@article{B1,
author = {B1}
}

@article{B2,
author = {B2}
}
```
The order in the `.bib` file does not affect anything, so for brevity, we will not explicitly mention the need to create a `.bib` file from now on. The text in the `.tex` file also carries no meaning, and we will only be interested in the `\autocite` commands.

Let's look at the compilation result:
![alt text](image.png)

We see that we have not very "pretty" references, for example, `1,3,5,7,9,11`. We also see that `A1`, `A2`, `A3`... are defined in the previous `\autocite`, in the order `A1,A2,A3...`. In this question, it is not crucial whether we specify the order as `A1,A2,A3...` or `A1,A3,A2...`. Of course, this will lead to a change in the `Ref` section (`\printbibliography[title={Ref}]`), but we are willing to accept that. What is important to us is that the number of characters in subsequent blocks is minimal (we will clarify this statement and the rules about which elements we can rearrange later).

Thus, if we rewrite our `\autocite` commands as follows:
```latex
\item This article is based on the works\autocite{A13, A15, A9, A11, A3, A7, A5, A1, A2, A4, A19, A8, A6, A17, A10, A16, A20, A14, A18, A12} of the famous author AAA.
\item We first examine earlier work\autocite{A9, A11, A3, A7, A5, A1} that laid the foundation for subsequent research.
\item As the author himself notes, they were inspired by the works\autocite{B7, B5, B3, B9, B1, B2, B4, B8, B6} of another famous author BBB.
\item At the same time, as the author of the CCC notes in his works\autocite{C2, C1, C5, C3, C4}. The famous work `TEST'\autocite{A1} is based largely not only on the works\autocite{B7, B5, B3, B9, B1} of the early twentieth century, but also on the later works\autocite{B2, B4, B8, B6} of the author BBB. 
\item The later works\autocite{A10, A16, A20, A14, A18, A12, B7, B5, B3} of the author AAA and author BBB were researched and analyzed by the author DDD in his equally well-known articles\autocite{D6, D2, D4, D3, D5, D1}.
\item Contemporaries often refer to articles\autocite{D3, D5, D1} that were included in the famous TTT magazine. At the same time, they forget that the articles\autocite{D6, D2, D4} that were included in the lesser-known MMM magazine laid the foundation for further research.
\item I'm tired of making things up :), but we'll refer to some of their works\autocite{A16, A20, A14, A18}. And also these\autocite{A3, A7, A5, A1, C1, C5, C3} and\autocite{A13, A15, C2, C1, E2, E1}.
```
Then we get:
![alt text](image-1.png)

Notice the second item, instead of `1,3,5,7,9,11` we now have `3-8`, i.e., only `3` characters instead of `12`.

#### Transition to a Table
You'll agree that with only this textual representation, it is very difficult to reason about the number of characters, or whether they will be displayed as a range or separated by commas. And in real `.tex` documents, this is even more complicated, as `A1,A2,...` might represent things like `Miro2012, Ling2010, Takao2010`.

Therefore, let's create a table where each row corresponds to one `\autocite` call, and the columns are all the distinct keys from the `\autocite` commands (often, but not always, equivalent to all keys in your `.bib` file). The order of these columns will correspond to the first occurrence of the respective key.

For each element within a `\autocite`, we will put a cross in the corresponding column.

Consider the following simpler example:
```latex
\item p1.c1.\autocite{A1,A2,A3,A4,A5}
\item p1.c1.\autocite{B1,A1,A3,B2,B3}
\item p1.c2.\autocite{B2,C1,A2}
```
The corresponding table would be:
| A1 | A2 | A3 | A4 | A5 | B1 | B2 | B3 | C1 |
|----|----|----|----|----|----|----|----|----|
| x  | x  | x  | x  | x  |    |    |    |    |
| x  |    | x  |    |    | x  | x  | x  |    |
|    | x  |    |    |    |    | x  |    | x  |

In detail:
1. We see the command `\autocite{A1,A2,A3,A4,A5}`. Consequently, the first 5 columns in our table are `A1, A2, A3, A4, A5`. In the first row, we put an `x` in these columns. And we move on.
2. We see `\autocite{B1,A1,A3,B2,B3}`. We encounter `B1` -- it hasn't appeared before, so we create a new column after `A5`. And in the second row, we put an `x` in this column. Next comes `A1`. This column already exists, so we simply put a cross in the second row in that column. Similarly for `A3`. `B2` and `B3` haven't been seen yet, so we create columns for them.
3. Analyzed similarly to the previous ones.

Now, informally, we can look at each row and calculate how many characters the corresponding `\autocite{...}` command will occupy. For example, we see that in the first row, all crosses are consecutive, and the start has number `1`, and the end `5`. This means it will appear as `1-5` and thus occupy `3` characters.

Now consider the second row.

1. We see a cross in `A1`. This column has number `1`, but there is a gap afterward, and this cross is not the last in this row, so it will be displayed as `1,`.
2. Next, we see a cross in `A3`. This column has number `3` and it's not the last cross, so including what we've written so far, it will be displayed as `1,3,`.
3. Next, we see a block of three consecutive crosses in columns `B1, B2, B3` with numbers `6, 7, 8`. Since they are consecutive and are the last crosses in the row, including the previous ones, it will be displayed as `1,3,6-8`.

Thus, the command `\autocite{B1,A1,A3,B2,B3}` will occupy `7` characters.

*Note:* We will assume there is no space after the `,`. (see additional information on this later.)

Similarly, we can analyze the third row. It will appear as `2,7,9`, thus occupying `5` characters.

Therefore, for this specific sequence of commands: `\autocite{A1,A2,A3,A4,A5}`, `\autocite{B1,A1,A3,B2,B3}`, `\autocite{B2,C1,A2}`, the total number of characters is: `3 + 7 + 5 = 15`. Henceforth, we will denote this total sum as `M`.

Accordingly, if we now change the order within the `\autocite{}` commands, we will get a different table and consequently a different value of `M`, possibly equal to the original.

However, it is **very important** to note here that we are only allowed to swap elements within a single `\autocite` command. For example, it is allowed to change the command `\autocite{A1,A2,A3,A4,A5}` to `\autocite{A2,A1,A3,A4,A5}`. However, it is forbidden to change the commands `\autocite{A1,A2,A3,A4,A5}, \autocite{B2,C1,A2}` to `\autocite{A1,A2,C1,A4,A5}, \autocite{B2,A3,A2}`.

Now that the task is clearer, let's formalize it a bit to reason in mathematical terms.

### Problem Statement

(Apologies, but there is no support for LaTeX or at least MathJax, so `S1` stands for `S_1`, etc.).

Let there be a sequence of sets of identifiers `S1, S2, ..., SN` (in our example above, `S1 = {A1, A2, A3, A4, A5}`, `S2 = {B1, A1, A3, B2, B3}`, `S3 = {B2, C1, A2}`). Each `Si` is a set of identifiers (strings or symbols). During the processing of these sets, we construct a set of columns `C = S1 ⋃ S2 ⋃ S3` as follows: each identifier `a`, first encountered in set `St`, generates a column named `a`, and this column is considered to belong to generation `t`. Let `Tt = {a ∈ C: first occurrence of a is in St}` (In our example above, `T1 = {A1, A2, A3, A4, A5}`, `T2 = {B1, B2, B3}`, `T3 = {C1}`). The sets `Tt` form a partition of the set `C`, and for different `t` they are disjoint, i.e., `C = T1 ⊔ T2 ⊔ T3`.

A partial order is imposed on the columns: for any `a ∈ Tt` and `b ∈ Ts`, where `t < s`, column `a` must be positioned to the left of column `b` in the final table. Columns within the same `Tt` can follow in any order. Thus, all linear orders (permutations) of the columns that satisfy these conditions are admissible. (For the example above, one admissible order is `π1: A1, A2, A3, A4, A5, B1, B2, B3, C1` or `π2: A2, A1, A3, A5, A4, B3, B1, B2, C1`).

For each such order (permutation) `π`, each column `a` is assigned its position `p(π, a) ∈ {1, 2, ..., |C|}` (a natural number, unique for each column). (For example, for `π1` and `A1`, we have `p(π1, A1) = 1`, while for order `π2` and `A1`, we have `p(π2, A1)=2`. If it's clear which permutation is being discussed, `π` in `p` is omitted.)

Then, for each set `Si` (row `i`), a set of positions `P(i) = {p(a) : a ∈ Si}` is defined. For example, for `S2` from our example above, with order `π1`, we get: `P(2) = {p(B1), p(A1), p(A3), p(B2), p(B3)} = {6, 1, 3, 7, 8}`.

Next, we order the elements in each `P(i)` in ascending order: `p1 < p2 < ... < pm`, where `m = |Si|`. For our example, for `P(2)` we get `1 < 3 < 6 < 7 < 8`. Let's denote this ordered set as `P'(i)`.

Next, we split this sequence `P'(i)` into continuous groups (clusters, blocks) -- maximal subsets in which all positions are consecutive, i.e., `p_{k+1} = p_k + 1`. Let there be `r` such groups. For our example, `P'(2)` is split into three groups: `G1 = {1}`, `G2 = {3}`, `G3 = {6, 7, 8}`.

For each group `Gj = {p_l, p_{l + 1}, ..., p_{l+s}}` (where `s >= 0`, with `s = 0` meaning the group consists of a single element, `j ∈ {1, 2, ..., r}`), we define its contribution `Vj`:

- If the group consists of a single element `p` (a single cross):
    - If this group is the last in the row (i.e., there are no other groups after it, meaning it is group number `r`), then the contribution is `g(p)`, where `g(x)` is the number of decimal digits of the number `x` (`g(1) = 1`, `g(10) = 2`, `g(100) = 3`, etc.).
    - Otherwise (the group is not the last), the contribution is `g(p) + 1`.
- If the group consists of two or more elements (from `p_l` to `p_{l+s}` inclusive):
    - If this group is the last in the row, then the contribution is `g(p_l) + 1 + g(p_{l+s})`.
    - Otherwise (not the last), the contribution is `g(p_l) + 1 + g(p_{l+s}) + 1`.

This is where the `+1` to the non-last group arises because we assume there's no space after the `,`. If we assumed there was, we'd have to add `+2` for non-last groups. However, for simplicity, we'll assume there's no space.

For our example, `V1 = 2`, `V2 = 2` (one element each in `G1` and `G2`, and they are not the last), and `V3 = 3` (since `G3 = {6, 7, 8}`).

Now define the function `f(π, i) = Σ_{j=1}^{r} Vj`, i.e., `f` for a given order `π` and row `i` is the sum of all contributions. In our example, for order `π1` and the second row, we get `f(π1, 2) = V1 + V2 + V3 = 2 + 2 + 3 = 7`.

Finally, our objective function is `M(π) = Σ_{i=1}^{N} f(π, i)`, i.e., simply the sum of the values of function `f` across all rows.

*Problem:* Find an order `π` that minimizes the value `M(π)`.

Thus, we have arrived at a combinatorial optimization problem.

#### Relation to Known Problems

We immediately note that a special case of our problem, namely if there is only one generation (i.e., we specify all identifiers that might appear later in the very first `\autocite`), and we simplify the calculation of `f` to each cross contributing `+1`, we obtain the well-known *Consecutive Ones Problem*. See, for example:
1. [The complexity of the gapped consecutive-ones property problem for matrices of bounded maximum degree](https://pubmed.ncbi.nlm.nih.gov/21899429/)
2. [A note on consecutive ones in a binary matrix](https://www.academia.edu/91174465/A_note_on_consecutive_ones_in_a_binary_matrix)

It is NP-hard in the general case. Our problem, being more general, is also NP-hard without additional restrictions.

#### Number of Possible Orders

We can also calculate the number of possible orders `π` for a fixed value of `|C|` -- the number of columns in our table. Let `|Ti| = Ni`, where `C = ⊔_{i=1}^{k} T_i`. Since the order within `Ti` is arbitrary, we have `Ni!` possible options for this set (`!` is factorial, and `| |` denotes the cardinality of a set). Therefore, the total number of possible options is: `N1! * N2! * ... * Nk!`.

From this, we can immediately deduce that commands of the form `\autocite{H}`, i.e., with a single element, do not affect the number of possible options at all.

### A Possible Solution

Having a more or less formal definition of the problem, we can discuss its solution. Due to NP-hardness, we cannot find the best solution in the general case (at least not yet). However, we can try to get close to it, and in some simple cases, we might even obtain the best one (hereinafter, by "solution to the problem" we mean precisely this striving to get close to the best result). There are many different approaches and tools for solving combinatorial optimization problems. I won't go into details.

However, before diving into rather complex approaches, expending effort, and trying to apply professional tools like Gurobi Optimizer, OR-Tools CP-SAT, etc., I'd like to understand the "baseline picture." Therefore, let's try to apply a simpler solution (this does not mean that it is very bad).

As such an approach, I'll propose the widely known Simulated Annealing method. There are various ways to apply it and nuances in implementation. I used the simplest approach from my homework at university.

Before we move on to the results, I'll briefly explain the sequence of actions.

#### Data Extraction
We need to extract the contents of the `\autocite` commands. This is not a problem, as we can ask TeX itself to save this to a separate file. Or we can get it from the `.bcf` file:
```xml
 </bcf:bibdata>
  <bcf:section number="0">
    <bcf:citekey order="1" intorder="1">A1</bcf:citekey>
    <bcf:citekey order="1" intorder="2">A2</bcf:citekey>
    <bcf:citekey order="1" intorder="3">A3</bcf:citekey>
    <bcf:citekey order="1" intorder="4">A4</bcf:citekey>
    <bcf:citekey order="1" intorder="5">A5</bcf:citekey>
    <bcf:citekey order="2" intorder="1">B1</bcf:citekey>
    <bcf:citekey order="2" intorder="2">A1</bcf:citekey>
    <bcf:citekey order="2" intorder="3">A3</bcf:citekey>
    <bcf:citekey order="2" intorder="4">B2</bcf:citekey>
    <bcf:citekey order="2" intorder="5">B3</bcf:citekey>
    <bcf:citekey order="3" intorder="1">B2</bcf:citekey>
    <bcf:citekey order="3" intorder="2">C1</bcf:citekey>
    <bcf:citekey order="3" intorder="3">A2</bcf:citekey>
  </bcf:section>
```
Or, as I did, simply get these values using regular expressions. Of course, this isn't very correct, considering character code redefinitions, various `\verb||`, etc. However, for simplicity and, I think, for most files, the regular expression approach will give you what you need.

After extraction, this data needs to be saved. Where? Again, let's skip optimization and efficiency and just save it in a `json` file:
```json
{
  "keys": [
    "A1", "A2", "A3", "A4", "A5", "B1", "B2", "B3", "C1"
  ],
  "generations": [ 0, 0, 0, 0, 0, 1, 1, 1, 2 ],
  "rows": [ 0, 1, 2 ],
  "row_columns": [
    [ 0, 1, 2, 3, 4 ],
    [ 5, 0, 2, 6, 7 ],
    [ 6, 8, 1 ]
  ],
  "g_values": [ 1, 1, 1, 1, 1, 1, 1, 1, 1 ],
  "initial_perm": [
    [ 0, 1, 2, 3, 4 ],
    [ 5, 6, 7 ],
    [ 8 ]
  ],
  "C": 9,
  "best_score": 9999999,
  "best_perm": [ ]
}
```
To do this, from the root folder of the project:
```bash
python ./py_tex/parser_autocite.py ./tests_tex/test3/test3.tex
```

#### Optimization Process

After that, we need to run the optimization process:
```bash
time python ./py/optimize_from_json.py ./tests_tex/test3/test3.json --use-initial --plot --verbose --trials 10 --temp-init=5 --cooling-rate=0.9999 --max-iter=100000
```
Including plotting, a huge margin on the number of iterations, and the number of trials, this takes less than 8 seconds on my computer.

After optimization, our `json` file is updated, specifically adding:
```json
"best_score": 11,
"best_perm": [
  [ 3, 4, 1, 0, 2 ],
  [ 7, 5, 6],
  [ 8 ]
  ]
```
We see that the algorithm found a new value `M = 11`, as well as the order (permutation) that yields this new `M` value. Let's look at the graphs. Here's what we had initially:
![alt text](test3_initial.png)

For convenience, on the right side of the image, we show the `f` values for each row. The color is determined as follows: we find the maximum value `max_f` among all rows. Then for each row, we calculate `f(i)/max_f`. Then we color according to the following scale:
```python
(0.0, (0.95, 1.0, 0.95)), # very pale green
(0.2, (0.7, 1.0, 0.7)), # light green
(0.3, (1.0, 0.95, 0.7)), # sand (pale yellow)
(0.5, (1.0, 0.8, 0.5)), # golden orange
(0.75, (1.0, 0.5, 0.0)), # orange
(0.9, (0.8, 0.0, 0.0)), # red
```
Instead of crosses, we fill with blue color. Red lines separate our `Ti` sets.

Now consider the optimized version.

![alt text](test3_optimized.png)

We see that the algorithm correctly rearranged the columns in `T1` to get one group in the second row and reduced the required number of characters from `7` to `3`. In this case, it is obvious that this solution is optimal, in the sense that there is no order `π` such that `M(π)` is less than `11`. It is also obvious that there are several solutions for which `M=11`. We'll discuss other interesting observations later with another example.

#### Applying the Changes

Now we need to modify our `.tex` file. This task is significantly harder to automate than data extraction, because *in the general case*, we cannot save and retrieve the line number and start/end column of the `\autocite` command from the original `.tex` file. However, we can again resort to regular expressions, since it's unlikely that in a chemistry article we would use `\verb|\autocite|`, deliberately redefine character codes to somehow break `\autocite`. And if it is necessary, we could create a unique wrapper around `\autocite`, strictly following `\warpcite{A1,...}` when using it, and adjust the regular expression to this new command. In the most extreme case, we can manually change the order to the one suggested by the optimizer.
```bash
python ./py_tex/reorder_autocite.py ./tests_tex/test3/test3.tex ./tests_tex/test3/test3.json ./tests_tex/test3/test3_optimized.tex
```
As a result, we get a new `.tex` file with the optimized order in the `\autocite` commands. After compilation, we get the following result:
![alt text](test3_diff.png)

### Results

Let's now return to our first example, where we had `1,3,5,7,9,11`. If we run the optimization with the same parameters, we similarly get solutions in 8-10 seconds with `M` values: `81, 77, 77, 77, 81, 77, 81, 81, 83, 77`. (10 trials, hence 10 results). The best solution is achieved with `M = 77`.

Let's look at the graphs before and after optimization:

![alt text](test2_initial.png)

![alt text](test2_optimized.png)

Here we can see that the number of required characters has almost halved. It's clear that this is a special example, deliberately chosen. Moreover, here `M=143` is the maximum value for this example, and `M=77` is the minimum.

Something interesting to note here is the last line. In the initial order, `A13` and `A15` have `p(A13) = 13` and `p(A15) = 15` respectively, and their contributions would be `g(A13)+1 = 3` and `g(A15)+1 = 3`. However, we can notice that they can be placed earlier so that `p(A13) < 10` and `p(A15) < 10`; then their contribution would no longer be `3` but `2`. This would reduce the line's contribution from `17` to `15`. This is exactly the behavior we see in the optimized version:
```latex
\autocite{A13, A15, A9, A11, A3, A7, A5, A1, A2, A4, A19, A8, A6, A17, A10, A16, A20, A14, A18, A12}
```
The optimizer moved them to the first and second positions, respectively. (Honestly, when I manually optimized this example, I didn't even think about this micro-optimization to gain two characters.)

We saw the final result in the `.pdf` file at the beginning of the answer.

#### Real Articles

You might rightly note that these were synthesized examples. Would this algorithm provide any real benefit for actual articles? I was curious about this too, so I decided to look at the [Russian Chemical Reviews. 2024](https://russchemrev.org/2024) and considered two articles:
1. [Hard carbon as anode material for metal-ion batteries](https://russchemrev.org/RCR5100) with 247 references. I considered the first 10 pages here, so the total number of columns will be less than 247;
2. [Proton exchange membrane fuel cells: processes–materials–design in current trends](https://russchemrev.org/RCR5121) with 428 references.

We are not interested in the text, but in the long reference lists. I don't have the sources for these articles, so we first need to create a test example. I constructed them as follows: I read the `.pdf` file, saw a citation with number `117`, and then simply wrote `\item p6.c1.\autocite{A117}` in my `.tex` file. `p6` is page 6, `c1` is column 1. Unfortunately, this process is not fast and is tedious, so I might have made mistakes somewhere, but the overall picture should be correct. Using a script, we'll later create a mock `.bib` file.
For example, in the first work we have:
```
...
\item p6.c1.\autocite{A117}
\item p6.c1.\autocite{A11,A31,A32,A55,A57,A64,A65,A68,A71,A116,A117,A118,A119,A120,A121}
\item p6.c1.\autocite{A55,A64,A116,A117,A120}
\item p6.c1.\autocite{A117}
\item p6.c1.\autocite{A117}
\item p6.c1.\autocite{A117}
\item p6.c1.\autocite{A16,A31,A32,A41,A52,A55,A56,A57,A58,A64,A65,A68,A80,A116,A117,A121,A122,A123,A124,A125,A126,A127,A128,A129}
\item p6.c1.\autocite{A81}
\item p6.c1.\autocite{A81,A130,A131}
\item p6.c1.\autocite{A34,A73,A131}
...
```
Unfortunately, I don't know if I can cite these works, so just in case, I blurred the text.
![alt text](image-2.png)

And here is the result for this fragment. Left without optimization, right with optimization.

![alt text](test4_diff.png)

Now let's look at the big picture:
![alt text](test4_initial.png)
![alt text](test4_optimized.png)

We get that initially `M=910` versus `M=858` as a result. Here are the values for all ten attempts: `[864, 864, 864, 867, 867, 870, 858, 867, 864, 864]`.
Of course, here the initial `M` is much larger, so the initial temperature should be increased. We should run test runs and fine-tune the parameters. Then we might achieve the best result `M=858` more often. However, even with these arbitrary values, we can get quite close values. (On my computer, this took about 25 seconds including plotting, and since the graphs are large and their construction is not optimized, this takes a lot of time.)

Moreover, the worst value, i.e., the maximum `M` I observed, was `M=945`. This means the document's structure is such that there isn't much we can directly optimize.
We can observe this by looking at the graphs. For example, from `T1` to `T24`, there's essentially nothing to optimize because, except for rows where the corresponding `Ti` are first created, each row has a maximum of two elements. Similarly from `T27` to `T67`.

The main areas where something can be improved or worsened are `T26` and `T68`. This is where the main changes occur that allow for an improved result.

Similarly, consider the results for the second article:
![alt text](test5_initial.png)

![alt text](test5_optimized.png)

Here we see an almost linear graph, and there are practically no places for optimization. The minimum `M` the optimizer found is `1817`, and the maximum I observed was `1877`, with an initial value of `1857`. The time taken, including plotting, with `10` trials and `1,000,000` iterations, was 50 seconds.

From these observations, we can immediately derive the following empirical rules, which, if necessary, can significantly reduce the time and search space.
1. We can immediately exclude sets (rows) that consist of one or two elements and appear later. For example, if we encounter a command `\autocite{A117}` somewhere in the document. If it's the first time, we don't exclude it, because a column and `Ti = {A117}` will be created based on it. But if we later encounter another `\autocite{A117}` command, we don't necessarily need to include it as a row, because for this row, the contribution will be fixed regardless of the order.

Similarly, for the case of two elements, since in our function `f` we consider that `A117, A118` will be displayed as `p(A117), p(A118)`.

2. We can generalize the above case. If a `Ti` has one or two elements that were defined earlier, and the next `T_{i+1}` has no elements in this row, then the elements in `Ti` will have a constant contribution for any `π`. And if for all `T_i` in a given row `i`, the contribution is constant for any `π`, then this row can be excluded from consideration, provided that all elements in this row have appeared before, i.e., columns have already been created for them.

Essentially, these two observations will allow us to exclude many commands (rows) of the form `\autocite{H}` from consideration and focus on optimizing precisely the "long" rows that take up a lot of space in the `.pdf` document.

#### Results on Generated Data

However, before implementing this, it's worth asking if it's really necessary. Let's write a generator for synthetic data and run it on our unoptimized version. I'll only show graphs for `200` rows, `300` unique columns, and `30` generations (number of `Ti` sets), because for larger values the graphs are not very informative and hard to read. From the following graphs, you can roughly see that we are simulating that after the first use, the probability of mentioning a column element is higher (`0.15`), and gradually over `30` rows, it will drop to `0.05`.

![alt text](synthetic_data_test_initial.png)

![alt text](synthetic_data_test_itog.png)

We will run with the condition: `--trials 10 --temp-init=500.0 --cooling-rate=0.99995 --max-iter=1000000`, which might be excessive in some situations but will yield fairly accurate results.

We will only vary the number of rows (`num_rows`), unique columns (`num_cols`), and generations (`num_generations`).

1. `num_cols=300, num_rows=200, num_generations=20` -- 2 min.
2. `num_cols=500, num_rows=500, num_generations=20` -- 3 min.
3. `num_cols=500, num_rows=500, num_generations=300` -- 3 min.
4. `num_cols=800, num_rows=1000, num_generations=200` -- 3.5 min.
5. `num_cols=1200, num_rows=2000, num_generations=600` -- 5.5 min.

The last one is `2000` rows (`\autocite` commands) and a bibliography of `1200` unique items. During the test run, the initial `M = 62078`, which indicates a large number of elements, and even this non-optimized solution works in less than 6 minutes, which is quite reasonable. After writing an article, one could run it once and see what the optimizer suggests.

### Conclusions

We have refined and provided a more or less formal definition of the problem, which I hope might help other users better understand the essence of the question. We considered a possible solution using the simulated annealing algorithm. Despite the inefficient implementation, the presented solution allows for the analysis of real documents with a fairly large margin. If necessary, we also considered several improvements that would allow excluding some rows from consideration -- and likely a fairly large number of rows -- and thus increase the efficiency of the solution. Moreover, if needed, one can use more powerful tools, namely ready-made solutions that implement the same simulated annealing method more efficiently, at least utilizing multiple CPU cores.

Also, the visualization method considered makes it quite easy to understand whether it's worth waiting for a miracle that would significantly reduce the number of required characters, since the given examples clearly show that for a number of documents, despite potentially using a large number of references, it will not be possible to reduce the number of required characters.

The complete implementation, including the parser, optimizer, and all test files, is available in the accompanying GitHub [repository](https://github.com/DacrydiumGracile/latex-citation-optimizer.git). If you wish, you can use them in your own experiments and, employing them as prototypes, implement a tool tailored to your needs.