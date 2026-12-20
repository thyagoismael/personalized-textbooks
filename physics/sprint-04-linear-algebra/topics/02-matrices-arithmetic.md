# 2. Matrices and matrix arithmetic

A bakery sells three products and uses four ingredients. Flour, sugar, eggs, butter. A bread roll uses 100 g flour, 0 sugar, 0 eggs, 10 g butter. A cake uses 200, 150, 100, 80. A biscuit pack uses 150, 80, 30, 60. Write these numbers as a table, one row per product, one column per ingredient. That table is a **matrix**. Now the useful question: if tomorrow's order is 50 rolls, 10 cakes, 20 biscuit packs, how much of each ingredient is needed? Each ingredient total is a sum of products: flour = 50×100 + 10×200 + 20×150 = 5000 + 2000 + 3000 = 10,000 g = 10 kg. Doing this for all four ingredients is one operation: matrix times vector. Matrices exist because real problems are tables of "how much of this per unit of that," and we need arithmetic for tables.

## 2.1 Notation and dimensions

A matrix is a rectangular array of numbers. Its **size** (or shape) is rows × columns. The bakery table is 3 × 4: 3 rows, 4 columns. We write matrices in this sprint with semicolons separating rows: A = [1 2; 3 4] means first row 1, 2; second row 3, 4. In print you will see the same thing stacked inside large brackets. The entry in row i, column j is written a_ij (read "a i j"). For A above, a_12 = 2 and a_21 = 3. Row first, column second, always. Mixing them up is the most common beginner error, and it silently produces wrong answers.

A vector is a special matrix: a column vector with n rows and 1 column, or a row vector with 1 row. In this sprint, vectors in formulas are columns unless stated otherwise. The order (50, 10, 20) as a column multiplies the bakery matrix from the right, as shown below. Wait — check the sizes. The bakery matrix is 3 × 4 and the order has 3 entries. To get ingredient totals we actually need order (1 × 3) times table (3 × 4) giving (1 × 4), or equivalently table transposed times order column. This is not pedantry. Size-checking is the units-check of matrix algebra, and it catches most setup errors before any arithmetic.

> **Misconception:** "A matrix is just a container, like a spreadsheet, so any operation that makes sense cell-by-cell is matrix arithmetic." Addition is cell-by-cell. Multiplication is not, and the difference is the whole subject. Matrix multiplication is defined so that it composes processes: order → ingredients → cost is one multiplication. Cell-by-cell multiplication composes nothing.

## 2.2 Addition, scaling, transpose

Matrices of the same size add entry by entry. [1 2; 3 4] + [5 0; −1 2] = [6 2; 2 6]. Scaling multiplies every entry: 3 × [1 2; 3 4] = [3 6; 9 12]. These match vector addition and scaling, which is no accident: a matrix can be seen as a list of its entries.

The **transpose** A^T flips rows into columns: [1 2; 3 4]^T = [1 3; 2 4]. An m × n matrix transposes to n × m. The bakery table transposed is 4 × 3, ingredients as rows, and then (transposed table) × (order column) gives ingredient totals directly. Transposing is how you fix orientation when sizes refuse to multiply.

## 2.3 Matrix times vector: combinations of columns

Let A = [2 1; 1 3] and x = (4, 5) as a column. Then Ax = (2×4 + 1×5, 1×4 + 3×5) = (13, 19). Each output entry is a row of A combined with x: multiply matching entries, add. This is the **dot product** of the row with x (Topic 8 gives it full treatment).

There is a second reading, more important. Ax is a linear combination of the **columns** of A, with coefficients from x: 4 × (2, 1) + 5 × (1, 3) = (8 + 5, 4 + 15) = (13, 19). Same answer. So Ax always lies in the span of A's columns (Topic 1). If a target b is outside that span, Ax = b has no solution. Keep both readings: rows for computing, columns for understanding.

Worked example with units. A workshop makes shelves and tables. Each shelf needs 2 boards and 8 screws; each table needs 5 boards and 20 screws. Matrix (rows: boards, screws; columns: shelves, tables) = [2 5; 8 20]. Order x = (10 shelves, 3 tables). Boards: 2×10 + 5×3 = 35. Screws: 8×10 + 20×3 = 140. Check sizes: screws per item are about 4 times boards per item, and 140 = 4 × 35. Consistent. The units work because each row has one unit: row 1 is boards, row 2 is screws. If a row mixed units, the matrix would be nonsense even if the arithmetic ran.

## 2.4 Matrix times matrix

If B turns x into Bx, and A then turns Bx into A(Bx), the combined process is a single matrix, the product AB. Its entry (i, j) is row i of A dotted with column j of B. Sizes: (m × n)(n × p) = (m × p). The inner numbers must match — columns of A equal rows of B — because A's input must be B's output. The outer numbers give the result size.

Worked example. A = [2 1; 1 3], B = [1 0; 2 1]. AB: row 1 of A with column 1 of B: 2×1 + 1×2 = 4. Row 1, column 2: 2×0 + 1×1 = 1. Row 2, column 1: 1×1 + 3×2 = 7. Row 2, column 2: 1×0 + 3×1 = 3. So AB = [4 1; 7 3]. Now BA: [1 0; 2 1][2 1; 1 3] = [2 1; 5 5]. Different. **Matrix multiplication is not commutative**: AB ≠ BA in general. Order of processes matters — socks then shoes is not shoes then socks. But it is associative: (AB)C = A(BC), so chains can be grouped freely. It also distributes over addition: A(B + C) = AB + AC.

The **identity matrix** I has 1s on the diagonal, 0s elsewhere: I = [1 0; 0 1] in 2D. It does nothing: AI = IA = A, and Ix = x. It is the matrix version of multiplying by 1. The diagonal entries a_11, a_22, … sum to the **trace**, which will reappear with eigenvalues in Topic 7.

> **Misconception:** "If AB = 0 then A = 0 or B = 0, like numbers." False. Take A = [1 0; 0 0] and B = [0 0; 0 1]. AB = [0 0; 0 0], yet neither is zero. A keeps only the first component; B keeps only the second; composed, nothing survives. Cancellation also fails: AB = AC does not imply B = C. Matrix algebra keeps some number rules and drops others. Know which.

## 2.5 Why multiplication is defined this way

The definition looks arbitrary until you see it as composition plus linearity. Suppose a process is linear: doubling input doubles output, and output for a sum is sum of outputs. Then the process is fully determined by what it does to î, ĵ, k̂, and those outputs are exactly the columns of its matrix. Composing two such processes forces the row-times-column rule. There is no alternative definition that composes correctly. Topic 6 develops this view; for now, the bakery and the workshop justify the arithmetic: tables that convert one list into another, chained.

Cost check. Multiplying two n × n matrices naively takes n³ multiplications. For n = 1000, that is a billion. Computers do this constantly — graphics, simulations, neural networks — which is why matrix multiplication speed drives hardware design. Your hand calculations will stay at n = 2 or 3, where the point is understanding, not speed.

## Exercises

1. Let A = [3 −1; 0 2], B = [1 4; 5 −2]. Compute A + B, 2A − B, and A^T.
2. Compute Ax for A = [3 1; 2 4] and x = (2, −1). Then write the result as a combination of A's columns and verify.
3. Compute AB and BA for A = [1 2; 0 1], B = [2 0; 1 3]. Confirm they differ.
4. Sizes: A is 2 × 3, B is 3 × 4, C is 4 × 2. Which of AB, BA, BC, CA, ABC exist, and what are their sizes?
5. Bakery: table (rows products, columns flour/sugar in grams) rolls [100 0], cakes [200 150]. Order: 30 rolls, 6 cakes. Set up the correct multiplication (watch orientation) and compute flour and sugar needed.
6. Compute A² for A = [0 1; 1 0]. Interpret: what does A do to (x, y), and why is A² = I sensible?
7. Find a nonzero 2 × 2 matrix B such that [1 0; 0 0] B = 0. Explain in one sentence using columns or components.
8. A = [2 0; 0 3]. Compute Ax for x = (4, 5), then A² and A³. State the pattern for diagonal matrices.

## Solutions

1. A + B = [4 3; 5 0]. 2A = [6 −2; 0 4], so 2A − B = [5 −6; −5 6]. A^T = [3 0; −1 2].
2. Ax = (3×2 + 1×(−1), 2×2 + 4×(−1)) = (5, 0). Columns: 2×(3, 2) + (−1)×(1, 4) = (6 − 1, 4 − 4) = (5, 0). Matches.
3. AB = [1×2 + 2×1, 1×0 + 2×3; 0×2 + 1×1, 0×0 + 1×3] = [4 6; 1 3]. BA = [2×1 + 0×0, 2×2 + 0×1; 1×1 + 3×0, 1×2 + 3×1] = [2 4; 1 5]. Different, as expected.
4. AB exists: 2 × 4. BA: inner 4 vs 2, does not exist. BC: 3 × 2. CA: 4 × 3. ABC = (AB)C: (2 × 4)(4 × 2) = 2 × 2, exists.
5. Table T = [100 0; 200 150] is 2 × 2 here, order column (30, 6). Ingredient totals need T^T × order: T^T = [100 200; 0 150]. Flour: 100×30 + 200×6 = 4200 g. Sugar: 0×30 + 150×6 = 900 g. Check: 6 cakes × 150 g sugar = 900 g. Correct.
6. A² = [0×0 + 1×1, 0×1 + 1×0; 1×0 + 0×1, 1×1 + 0×0] = [1 0; 0 1] = I. A swaps components: A(x, y) = (y, x), reflection across the line y = x. Swapping twice restores the original, so A² = I.
7. Example B = [0 0; 1 0]: [1 0; 0 0][0 0; 1 0] = [0 0; 0 0]. Reason: [1 0; 0 0] keeps only the first component of anything, and B's output has first component 0, so nothing survives.
8. Ax = (8, 15). A² = [4 0; 0 9], A³ = [8 0; 0 27]. Pattern: powers of a diagonal matrix raise each diagonal entry to that power; axes scale independently.

## Essay prompts

1. Why is matrix multiplication defined by rows-times-columns instead of entry-by-entry? Answer using composition of two processes, not authority.
2. What would break in the bakery if you multiplied the table by the order in the wrong orientation but the sizes happened to match? Why is a size check necessary but not sufficient?
3. Explain to a shopkeeper why AB ≠ BA, using two operations in his shop that cannot be swapped.

## Summary

A matrix is a table converting one list into another; size is rows × columns and entry a_ij is row i, column j. Addition and scaling are entry-wise; transpose flips orientation. Matrix times vector combines columns; matrix times matrix composes processes, with inner sizes matching. Multiplication is associative but not commutative, and zero products do not force zero factors.

**What you can now do:** add, scale, transpose, and multiply matrices with size checks, and read Ax both as row dot products and as a combination of columns.

**Used later in:** systems (Topic 3), transformations (Topic 6), and every computational model that chains linear processes (graph node math-linear-algebra).
