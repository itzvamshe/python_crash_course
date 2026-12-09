# Chapter 15: Generating Data

## Overview
This chapter introduces data visualization in Python by generating datasets in code and plotting them with Matplotlib and Plotly. It covers line graphs, scatter plots, random walks, and dice-roll simulations to show how visualizations reveal patterns in both numerical and probabilistic data.

## Key Concepts
- **Data visualization and analysis**: Visualization uses graphical representations to explore and communicate patterns in data. It complements data analysis, which uses code to find relationships and structure in datasets.
- **Matplotlib**: **Matplotlib** is a popular plotting library for creating static, publication-quality charts (and interactive viewers). The `pyplot` module (often aliased as `plt`) provides plotting functions.
- **Plotly and Plotly Express**: **Plotly** creates interactive, browser-friendly visualizations that scale well on different devices. **Plotly Express** (`plotly.express`) generates charts quickly with minimal code.
- **Basic line plot workflow**: Create data, build a figure/axes with `plt.subplots()`, plot with `ax.plot()`, customize labels/styles, and display with `plt.show()`.
- **Figure and axes**: The **figure** (`fig`) is the overall container; the **axes** (`ax`) represents a single plot. Most customization happens on `ax`.
- **Customization essentials**: You can set titles, axis labels, tick label sizes, line width, axis ranges, and styles to improve readability.
- **Correcting data mapping**: When passing only y-values, Matplotlib assumes x starts at 0. Provide both x and y sequences to plot points correctly.
- **Built-in styles**: `plt.style.use(...)` applies predefined visual themes (colors, fonts, gridlines) for quick aesthetic improvements.
- **Scatter plots**: `ax.scatter()` plots individual points and supports styling (size `s`, color, colormap mapping). It’s useful for large datasets and point-level emphasis.
- **Automatic data generation**: Use `range()` and list comprehensions to generate large datasets (e.g., squares) efficiently.
- **Colormaps**: A **colormap** maps values to a gradient of colors, highlighting patterns (e.g., low-to-high y-values). Pass `c=` values and `cmap=`.
- **Saving plots**: Use `plt.savefig()` to save figures to files (optionally trimming whitespace with `bbox_inches='tight'`).
- **Random walks**: A **random walk** is a path produced by random step decisions. It models phenomena in physics, biology, economics, and more.
- **`RandomWalk` class design**: The class stores walk length and x/y coordinate lists, then fills points by randomly choosing direction and distance for each step.
- **Styling random walks**: Color points by order, emphasize start/end points, remove axes, adjust point count/size, and set figure size for clearer visuals.
- **Refactoring for clarity**: Long methods like `fill_walk()` can be split (e.g., `get_step()`) to improve readability and reuse.
- **Simulating dice with classes**: A `Die` class encapsulates sides and rolling behavior (`randint`). Simulations roll dice many times and collect results.
- **Analyzing frequencies**: Count how often each possible outcome appears to understand distributions.
- **Histograms/bar charts with Plotly**: `px.bar()` can plot possible outcomes vs. frequencies. Plotly charts are interactive and browser-based.
- **Customizing Plotly charts**: Add titles/labels via `title` and `labels` arguments; use `update_layout()` (e.g., `xaxis_dtick`) for finer control.
- **Modeling probability distributions**: Two-dice sums produce a non-uniform distribution (7 is most common). Different dice sizes create different outcome shapes.
- **Saving Plotly figures**: Use `fig.write_html()` to save interactive charts as HTML files.

## Code Patterns
Simple Matplotlib line plot:
```python
import matplotlib.pyplot as plt

input_values = [1, 2, 3, 4, 5]
squares = [1, 4, 9, 16, 25]

plt.style.use('seaborn-v0_8')
fig, ax = plt.subplots()
ax.plot(input_values, squares, linewidth=3)
ax.set_title("Square Numbers", fontsize=24)
ax.set_xlabel("Value", fontsize=14)
ax.set_ylabel("Square of Value", fontsize=14)
plt.show()
```

Scatter plot with computed data and colormap:
```python
x_values = range(1, 1001)
y_values = [x**2 for x in x_values]

fig, ax = plt.subplots()
ax.scatter(x_values, y_values, c=y_values, cmap=plt.cm.Blues, s=10)
ax.axis([0, 1100, 0, 1_100_000])
```

Random walk core logic:
```python
from random import choice

class RandomWalk:
    def __init__(self, num_points=5000):
        self.num_points = num_points
        self.x_values = [0]
        self.y_values = [0]

    def fill_walk(self):
        while len(self.x_values) < self.num_points:
            x_step = choice([1, -1]) * choice([0, 1, 2, 3, 4])
            y_step = choice([1, -1]) * choice([0, 1, 2, 3, 4])
            if x_step == 0 and y_step == 0:
                continue
            self.x_values.append(self.x_values[-1] + x_step)
            self.y_values.append(self.y_values[-1] + y_step)
```

Rolling dice and plotting frequencies with Plotly:
```python
import plotly.express as px
from die import Die

die_1, die_2 = Die(), Die()
results = [die_1.roll() + die_2.roll() for _ in range(1000)]
poss_results = range(2, die_1.num_sides + die_2.num_sides + 1)
frequencies = [results.count(value) for value in poss_results]

fig = px.bar(x=list(poss_results), y=frequencies,
             title="Results of Rolling Two D6 Dice 1,000 Times",
             labels={'x': 'Result', 'y': 'Frequency of Result'})
fig.show()
```

## Important Details / Gotchas
- **Use `python -m pip` consistently**: Install packages for the same Python interpreter you use to run code.
- **`plot()` assumes x-values if omitted**: Always pass explicit x-values when order/index assumptions would be wrong.
- **Style names may vary by environment**: The chapter shows `seaborn`; available style names depend on Matplotlib version (e.g., `seaborn-v0_8` on newer installs).
- **Large datasets need tuning**: For many points, reduce marker size (`s`) and consider figure size/performance limits.
- **Scientific notation on ticks**: Use `ax.ticklabel_format(style='plain')` if you want plain numeric labels.
- **Color mapping requires matching lengths**: When using `c=...`, the sequence should align with plotted points.
- **Random walks can “stall”**: Skip steps where both x and y moves are zero to ensure progress.
- **Aspect ratio affects perception**: `ax.set_aspect('equal')` prevents distorted random-walk plots.
- **Plotly charts open in browser**: `fig.show()` renders interactive HTML; `fig.write_html()` saves it.
- **Dice ranges must be inclusive/correct**: For two dice, possible sums start at 2 and end at `sides1 + sides2`.
- **Simulation size affects smoothness**: More rolls produce distributions closer to expected probabilities but take more time/memory.

## Key Takeaways
- Matplotlib and Plotly let you turn raw or generated data into clear visual insights with little code.
- Good visualizations depend on correct data mapping, readable labels, and thoughtful styling.
- Generating data programmatically (squares, random walks, dice rolls) is a powerful way to explore patterns and probability.
- Random walks and dice simulations demonstrate how randomness can produce structured, interpretable outcomes.
- Saving figures (PNG/HTML) makes it easy to share and reuse your visualizations.
- These skills form a foundation for visualizing real-world datasets in later projects.