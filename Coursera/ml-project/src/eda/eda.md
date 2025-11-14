# EDA notes (quick)

- Use `pandas` and `matplotlib` to create:
  - Histogram of `feature1` and `feature2`.
  - Correlation heatmap between features and target.
  - Boxplots per country.

Example snippets:

```python
import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv('src/data/dataset.csv')
plt.hist(df['feature1'])
plt.savefig('src/eda/feature1_hist.png')
```

Include at least one visualization comparing baseline vs candidate RMSE (bar chart) saved to `src/eda/compare_models.png`.
