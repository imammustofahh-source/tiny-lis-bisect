# Tiny LIS (bisect patience)

A 436-byte exact Python solver for the Longest Increasing Subsequence
(LIS) problem, using the patience-sorting / `bisect_left` method
(O(n log n) per case). For each test case it prints the length of the
longest strictly increasing subsequence.

## Input / output

- Reads every `/input/*.in` file and writes the matching
  `/output/*.out` file (same base name). The directories can be
  overridden with the `MAKEFUN_INPUT_DIR` and `MAKEFUN_OUTPUT_DIR`
  environment variables.
- If no `.in` files are found, it reads from stdin and prints to stdout.
- Input format: first integer `T` = number of test cases; each case is
  `n` followed by `n` integers.

## Sample

Sequence `3, 1, 5` — the LIS is `3, 5` (or `1, 5`), length `2`.

Input:

```text
1
3
3 1 5
```

Output:

```text
2
```

## Run

```bash
python3 main.py
```

## License

MIT — see `LICENSE`.
