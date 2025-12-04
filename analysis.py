# Marimo reactive notebook example
# Author email: 22f3001170@ds.study.iitm.ac.in

import marimo

# Optional metadata (not required but common in marimo notebooks)
__generated_with__ = "custom-example"

# Create the Marimo app
app = marimo.App()


@app.cell
def _():
    """
    Bootstrap cell.

    - Imports marimo as `mo`.
    - Returns `mo` so that other cells can depend on it.
    - This is the root of the dataflow graph: many cells will depend on `mo`.
    """
    import marimo as mo

    return (mo,)


@app.cell
def _(mo):
    """
    UI cell: defines an interactive slider.

    Dataflow:
    - Inputs: `mo` from the bootstrap cell.
    - Outputs: `n_slider`, a UI element with a numeric value.
    - Any cell that uses `n_slider` becomes downstream and will re-run
      whenever the slider is moved.
    """
    n_slider = mo.ui.slider(
        start=1,
        stop=20,
        step=1,
        value=5,
        label="Choose n (1–20)",
        show_value=True,
    )

    # Display the slider in the UI:
    n_slider

    return (n_slider,)


@app.cell
def _(mo, n_slider):
    """
    Computation cell: depends on `n_slider`.

    Dataflow:
    - Inputs: `mo`, `n_slider`
        * `n_slider.value` is the current integer chosen by the user.
    - Computation: build a list [1, 2, ..., n] and its sum.
    - Outputs: `n`, `numbers`, `total`

    When the slider changes:
    - Marimo automatically re-runs this cell because it depends on `n_slider`.
    """
    n = int(n_slider.value)
    numbers = list(range(1, n + 1))
    total = sum(numbers)

    # (Optional) show raw data for debugging:
    mo.md(f"Running sum of integers 1..{n}: `{numbers}` (total = {total})")

    return n, numbers, total


@app.cell
def _(mo, n, total):
    """
    Dynamic markdown cell: depends on computed values `n` and `total`.

    Dataflow:
    - Inputs: `mo`, `n`, `total`
        * `n` and `total` come from the previous computation cell.
    - Output: `summary_md`, a Markdown block that updates automatically
      when `n` (via the slider) changes.

    This cell also includes a mathematical equation for algorithmic
    complexity using LaTeX:
        O(n) and sum_{k=1}^n k = n(n+1)/2
    """
    summary_md = mo.md(
        f"""
### Slider-Driven Computation

You chose **n = {n}** using the slider.

We computed the sum of the integers from 1 to n:

$$
\\sum_{{k=1}}^{n} k = \\frac{{n(n+1)}}{{2}}
$$

For your current value of n:

$$
\\text{{sum}} = {total}
$$

From an algorithmic complexity point of view, this loop runs in
**$O(n)$** time because it iterates once for each integer from 1 to n.

---
**Author email (in code comments):** `22f3001170@ds.study.iitm.ac.in`
"""
    )

    # Display the markdown in the UI
    summary_md

    return (summary_md,)


if __name__ == "__main__":
    # Run the app if the file is executed as a script:
    #   python analysis.py
    #
    # Or you can edit it as a notebook with:
    #   marimo edit analysis.py
    app.run()
