# Optimizing Citation Order in LaTeX Documents

This repository contains code and research supporting a Stack Exchange answer about minimizing the number of characters in superscript citations by reordering the arguments to `\autocite` and similar LaTeX commands.

**Full research text and conclusions in Russian:** [answer/answer.md](answer/answer.md)  
**Full research text and conclusions in English:** [answer/answer_en.md](answer/answer_en.md)  

**Original question:** [Is there a way to optimize citation order to reduce the number of superscript numbers?](https://tex.stackexchange.com/questions/309491/is-there-a-way-to-optimize-citation-order-to-reduce-the-number-of-superscript-nu)

---

## Repository Structure

```
├── answer/                    # Full documentation with all images
│   ├── answer.md              # Complete research in Russian
│   ├── answer_en.md           # Complete research in English
│   └── *.png                  # All figures used in the answer
├── py/                        # Core optimization code (Python)
│   ├── optimize_from_json.py  # Main simulated annealing optimizer
│   ├── simulated_annealing.py # SA implementation
│   ├── synthetic_data_test.py # Generator for synthetic test cases
│   └── auxiliary_functions.py # Helper functions
├── py_tex/                    # LaTeX ↔ JSON tools
│   ├── parser_autocite.py     # Extract \autocite data from .tex
│   ├── reorder_autocite.py    # Rewrite .tex with optimized order
│   └── gen_bib.py             # Generate dummy .bib files for testing
└── tests_tex/                  # Real and synthetic .tex test cases
    ├── test1 ... test5/        # Individual test folders
    └── clean.sh               # Clean auxiliary files
```

---

## Usage Examples

### 1. Extract citation data from a .tex file
```bash
python ./py_tex/parser_autocite.py ./tests_tex/test3/test3.tex
```
This creates a `test3.json` file containing the structure needed for optimization.

### 2. Run optimization
```bash
time python ./py/optimize_from_json.py ./tests_tex/test3/test3.json --use-initial --plot --verbose --trials 10 --x-tick-step=1 --y-tick-step=1
```
The optimizer applies simulated annealing and saves the best permutation back into the JSON file.

### 3. Apply the optimized order to the .tex file
```bash
python ./py_tex/reorder_autocite.py ./tests_tex/test3/test3.tex ./tests_tex/test3/test3.json ./tests_tex/test3/test3_optimized.tex
```
Produces a new `.tex` file with the reordered `\autocite` arguments.

### 4. Generate and optimize synthetic data
```bash
time python ./py/synthetic_data_test.py
```
Creates random test matrices with configurable parameters and runs optimization to demonstrate scalability.

---

## Requirements

- Python 3.7+
- NumPy
- Matplotlib (for plotting)
- (Optional) Numba for accelerated simulated annealing

---

## License

This project is provided under the MIT License - feel free to use and adapt the code for your own research or documents.

<!-- For any questions or suggestions, please refer to the Stack Exchange discussion linked above. -->
