---
name: GAM Performance Modeling
description: Guides Generalized Additive Model development with PyGAM for performance analysis, particularly sailing dinghy and aerodynamic applications.
---

# GAM Performance Modeling

Use this skill when building, evaluating, or diagnosing Generalized Additive Models with PyGAM.

## When to Invoke

- Starting a new GAM modeling project
- Selecting appropriate spline terms and constraints
- Diagnosing model fit issues (overfitting, underfitting)
- Interpreting partial dependence plots
- Comparing model variants
- Validating predictions against physical constraints

## Why GAMs for Performance Modeling

GAMs are ideal for sailing/aerodynamic performance because:
1. **Interpretable**: Partial effects show how each variable contributes
2. **Flexible**: Capture nonlinear relationships without specifying form
3. **Constrained**: Can enforce monotonicity (more wind = more speed, usually)
4. **Additive**: Easy to understand interaction-free baseline

## Workflow

### 1. Data Preparation

```python
import pandas as pd
import numpy as np
from pygam import LinearGAM, s, f, te, l

# Load and inspect data
df = pd.read_csv('sailing_data.csv')

# Check for issues
print(f"Shape: {df.shape}")
print(f"Missing values:\n{df.isnull().sum()}")
print(f"Numeric summary:\n{df.describe()}")

# Identify variable types
continuous_vars = ['tws', 'twa', 'heel_angle', 'boat_speed']
categorical_vars = ['sail_config']  # e.g., 'full', 'reef1', 'reef2'

# Handle missing data
df = df.dropna(subset=continuous_vars)  # or impute
```

### 2. Term Selection Guide

| Term | Use Case | Example |
|------|----------|---------|
| `s(i)` | Smooth nonlinear effect | `s(0)` for wind speed |
| `l(i)` | Linear effect | `l(1)` for simple relationships |
| `f(i)` | Factor/categorical | `f(2)` for sail configuration |
| `te(i, j)` | Tensor interaction | `te(0, 1)` for TWS × TWA |

### 3. Model Building

#### Basic Model (additive effects only)
```python
from pygam import LinearGAM, s, f

# Prepare features and target
X = df[['tws', 'twa', 'heel_angle']].values
y = df['boat_speed'].values

# Start simple
gam = LinearGAM(
    s(0, n_splines=10) +      # TWS: smooth
    s(1, n_splines=15) +      # TWA: smooth (more complex pattern)
    s(2, n_splines=8)         # Heel: smooth
)

gam.fit(X, y)
print(f"R² = {gam.statistics_['pseudo_r2']['explained_deviance']:.3f}")
```

#### With Physical Constraints
```python
# Enforce monotonicity where physically expected
gam = LinearGAM(
    s(0, n_splines=10, constraints='monotonic_inc') +  # More wind → more speed
    s(1, n_splines=15) +                                # TWA: no constraint (complex)
    s(2, n_splines=8, constraints='monotonic_dec')      # More heel → less speed (usually)
)
```

#### With Interactions
```python
from pygam import te

# TWS × TWA interaction (polar diagram)
gam = LinearGAM(
    te(0, 1, n_splines=[8, 12]) +  # TWS × TWA tensor product
    s(2, n_splines=8)              # Heel effect (additive)
)
```

### 4. Model Selection

```python
# Grid search over smoothing parameters
gam = LinearGAM(s(0) + s(1) + s(2))
gam.gridsearch(X, y, progress=True)

# Compare models with different terms
from pygam import GAM

models = {
    'additive': LinearGAM(s(0) + s(1) + s(2)),
    'with_interaction': LinearGAM(te(0, 1) + s(2)),
    'constrained': LinearGAM(s(0, constraints='monotonic_inc') + s(1) + s(2)),
}

for name, model in models.items():
    model.gridsearch(X, y)
    print(f"{name}: AIC={model.statistics_['AIC']:.1f}, "
          f"R²={model.statistics_['pseudo_r2']['explained_deviance']:.3f}")
```

### 5. Diagnostics

```python
import matplotlib.pyplot as plt

# Partial dependence plots
fig, axes = plt.subplots(1, 3, figsize=(15, 4))

for i, (ax, name) in enumerate(zip(axes, ['TWS', 'TWA', 'Heel'])):
    XX = gam.generate_X_grid(term=i)
    ax.plot(XX[:, i], gam.partial_dependence(term=i, X=XX))
    ax.fill_between(
        XX[:, i],
        *gam.partial_dependence(term=i, X=XX, width=0.95),
        alpha=0.2
    )
    ax.set_xlabel(name)
    ax.set_ylabel('Partial Effect on Speed')
    ax.set_title(f'Effect of {name}')

plt.tight_layout()
plt.savefig('partial_dependence.png', dpi=150)
```

```python
# Residual diagnostics
residuals = y - gam.predict(X)

fig, axes = plt.subplots(1, 3, figsize=(15, 4))

# Residuals vs fitted
axes[0].scatter(gam.predict(X), residuals, alpha=0.5)
axes[0].axhline(0, color='red', linestyle='--')
axes[0].set_xlabel('Fitted Values')
axes[0].set_ylabel('Residuals')

# Q-Q plot
from scipy import stats
stats.probplot(residuals, plot=axes[1])

# Residuals vs each predictor
for i, name in enumerate(['TWS', 'TWA', 'Heel']):
    axes[2].scatter(X[:, i], residuals, alpha=0.3, label=name)
axes[2].legend()
axes[2].axhline(0, color='red', linestyle='--')

plt.tight_layout()
```

### 6. Common Issues & Solutions

**Overfitting (wiggly curves)**
- Reduce `n_splines`
- Increase regularization: `gam.gridsearch()` with larger `lam` values
- Add constraints: `constraints='monotonic_inc'`

**Underfitting (too smooth)**
- Increase `n_splines`
- Add interaction terms with `te()`
- Check if relationship is actually linear (use `l()` if so)

**Physically implausible predictions**
- Add monotonicity constraints
- Use `te()` for known interactions
- Consider domain bounds in predictions

**Wide confidence intervals**
- More data in sparse regions
- Reduce model complexity
- Check for multicollinearity

### 7. Generating Predictions (Polar Diagrams)

```python
# Create prediction grid for polar diagram
tws_range = np.linspace(5, 25, 20)
twa_range = np.linspace(30, 180, 30)
heel_nominal = 15  # Fixed heel angle

# Grid for predictions
TWS, TWA = np.meshgrid(tws_range, twa_range)
X_pred = np.column_stack([
    TWS.ravel(),
    TWA.ravel(),
    np.full(TWS.size, heel_nominal)
])

# Predict
speed_pred = gam.predict(X_pred).reshape(TWS.shape)

# Plot polar diagram
fig, ax = plt.subplots(figsize=(10, 10), subplot_kw={'projection': 'polar'})
cs = ax.contourf(np.radians(TWA), speed_pred, speed_pred, levels=20, cmap='viridis')
ax.set_theta_zero_location('N')
ax.set_theta_direction(-1)
ax.set_title('Predicted Boat Speed (kts)')
plt.colorbar(cs)
```

## Templates

- `templates/gam_analysis.py` - Complete analysis workflow
- `templates/gam_diagnostics.py` - Diagnostic plots
