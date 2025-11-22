"""
GAM Performance Modeling Template

Complete workflow for building and evaluating GAMs for sailing/aerodynamic
performance analysis using PyGAM.

Usage:
    1. Update DATA_PATH and column names
    2. Run analysis: python gam_analysis.py
    3. Review outputs in output/ directory
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path
from pygam import LinearGAM, s, f, te, l

# Configuration
DATA_PATH = "sailing_data.csv"
OUTPUT_DIR = Path("output")
OUTPUT_DIR.mkdir(exist_ok=True)

# Column mapping - update these for your data
FEATURE_COLS = {
    'tws': 0,      # True Wind Speed
    'twa': 1,      # True Wind Angle
    'heel': 2,     # Heel Angle
}
TARGET_COL = 'boat_speed'


def load_and_prepare_data(path: str) -> tuple[np.ndarray, np.ndarray, pd.DataFrame]:
    """Load data and prepare for modeling."""
    df = pd.read_csv(path)

    # Basic cleaning
    required_cols = list(FEATURE_COLS.keys()) + [TARGET_COL]
    df = df.dropna(subset=required_cols)

    # Remove obvious outliers (adjust thresholds for your domain)
    df = df[df['tws'] > 0]
    df = df[df['boat_speed'] > 0]

    # Prepare arrays
    X = df[list(FEATURE_COLS.keys())].values
    y = df[TARGET_COL].values

    print(f"Loaded {len(df)} records")
    print(f"Feature ranges:")
    for col in FEATURE_COLS.keys():
        print(f"  {col}: [{df[col].min():.1f}, {df[col].max():.1f}]")
    print(f"Target range: [{y.min():.2f}, {y.max():.2f}]")

    return X, y, df


def build_models(X: np.ndarray, y: np.ndarray) -> dict:
    """Build and compare multiple GAM specifications."""
    models = {}

    # Model 1: Simple additive (baseline)
    print("\nFitting Model 1: Simple additive...")
    models['additive'] = LinearGAM(
        s(0, n_splines=10) +
        s(1, n_splines=15) +
        s(2, n_splines=8)
    )
    models['additive'].gridsearch(X, y, progress=False)

    # Model 2: With monotonicity constraints
    print("Fitting Model 2: Constrained...")
    models['constrained'] = LinearGAM(
        s(0, n_splines=10, constraints='monotonic_inc') +  # More wind → more speed
        s(1, n_splines=15) +
        s(2, n_splines=8)
    )
    models['constrained'].gridsearch(X, y, progress=False)

    # Model 3: With TWS×TWA interaction
    print("Fitting Model 3: With interaction...")
    models['interaction'] = LinearGAM(
        te(0, 1, n_splines=[8, 12]) +
        s(2, n_splines=8)
    )
    models['interaction'].gridsearch(X, y, progress=False)

    return models


def compare_models(models: dict, X: np.ndarray, y: np.ndarray) -> pd.DataFrame:
    """Compare model performance metrics."""
    results = []

    for name, model in models.items():
        stats = model.statistics_
        results.append({
            'model': name,
            'AIC': stats['AIC'],
            'R2': stats['pseudo_r2']['explained_deviance'],
            'GCV': stats['GCV'],
            'n_splines': sum(model.n_splines),
        })

    df = pd.DataFrame(results)
    df = df.sort_values('AIC')
    print("\nModel Comparison:")
    print(df.to_string(index=False))

    return df


def plot_partial_dependence(model: LinearGAM, feature_names: list, output_path: Path):
    """Create partial dependence plots for each term."""
    n_terms = len(feature_names)
    fig, axes = plt.subplots(1, n_terms, figsize=(5 * n_terms, 4))

    if n_terms == 1:
        axes = [axes]

    for i, (ax, name) in enumerate(zip(axes, feature_names)):
        try:
            XX = model.generate_X_grid(term=i)
            pdep = model.partial_dependence(term=i, X=XX)
            pdep_ci = model.partial_dependence(term=i, X=XX, width=0.95)

            ax.plot(XX[:, i], pdep, 'b-', linewidth=2)
            ax.fill_between(XX[:, i], pdep_ci[0], pdep_ci[1], alpha=0.2)
            ax.set_xlabel(name)
            ax.set_ylabel('Partial Effect')
            ax.set_title(f'Effect of {name}')
            ax.grid(True, alpha=0.3)
        except Exception as e:
            ax.text(0.5, 0.5, f'Term {i}: {e}', transform=ax.transAxes,
                    ha='center', va='center')

    plt.tight_layout()
    plt.savefig(output_path, dpi=150, bbox_inches='tight')
    plt.close()
    print(f"Saved partial dependence plot to {output_path}")


def plot_diagnostics(model: LinearGAM, X: np.ndarray, y: np.ndarray, output_path: Path):
    """Create diagnostic plots for model assessment."""
    from scipy import stats

    y_pred = model.predict(X)
    residuals = y - y_pred

    fig, axes = plt.subplots(2, 2, figsize=(12, 10))

    # Residuals vs Fitted
    axes[0, 0].scatter(y_pred, residuals, alpha=0.5, s=10)
    axes[0, 0].axhline(0, color='red', linestyle='--')
    axes[0, 0].set_xlabel('Fitted Values')
    axes[0, 0].set_ylabel('Residuals')
    axes[0, 0].set_title('Residuals vs Fitted')

    # Q-Q Plot
    stats.probplot(residuals, plot=axes[0, 1])
    axes[0, 1].set_title('Q-Q Plot')

    # Histogram of residuals
    axes[1, 0].hist(residuals, bins=50, edgecolor='black', alpha=0.7)
    axes[1, 0].set_xlabel('Residuals')
    axes[1, 0].set_ylabel('Frequency')
    axes[1, 0].set_title('Residual Distribution')

    # Actual vs Predicted
    axes[1, 1].scatter(y, y_pred, alpha=0.5, s=10)
    lims = [min(y.min(), y_pred.min()), max(y.max(), y_pred.max())]
    axes[1, 1].plot(lims, lims, 'r--', label='Perfect fit')
    axes[1, 1].set_xlabel('Actual')
    axes[1, 1].set_ylabel('Predicted')
    axes[1, 1].set_title('Actual vs Predicted')
    axes[1, 1].legend()

    plt.tight_layout()
    plt.savefig(output_path, dpi=150, bbox_inches='tight')
    plt.close()
    print(f"Saved diagnostics to {output_path}")


def generate_polar_diagram(model: LinearGAM, output_path: Path,
                           tws_range=(5, 25), twa_range=(30, 180),
                           heel_nominal=15):
    """Generate polar diagram from model predictions."""
    tws = np.linspace(*tws_range, 20)
    twa = np.linspace(*twa_range, 30)
    TWS, TWA = np.meshgrid(tws, twa)

    X_pred = np.column_stack([
        TWS.ravel(),
        TWA.ravel(),
        np.full(TWS.size, heel_nominal)
    ])

    speed = model.predict(X_pred).reshape(TWS.shape)

    # Polar plot
    fig, ax = plt.subplots(figsize=(10, 10), subplot_kw={'projection': 'polar'})

    # Convert TWA to radians for polar plot
    twa_rad = np.radians(twa)

    # Plot for each TWS
    colors = plt.cm.viridis(np.linspace(0, 1, len(tws)))
    for i, (wind, color) in enumerate(zip(tws[::4], colors[::4])):
        idx = np.argmin(np.abs(tws - wind))
        ax.plot(twa_rad, speed[:, idx], color=color, label=f'{wind:.0f} kts')

    ax.set_theta_zero_location('N')
    ax.set_theta_direction(-1)
    ax.set_thetamin(30)
    ax.set_thetamax(180)
    ax.set_title('Predicted Polar Diagram')
    ax.legend(loc='upper right', bbox_to_anchor=(1.3, 1))

    plt.savefig(output_path, dpi=150, bbox_inches='tight')
    plt.close()
    print(f"Saved polar diagram to {output_path}")


def main():
    """Run complete GAM analysis pipeline."""
    # Load data
    X, y, df = load_and_prepare_data(DATA_PATH)

    # Build and compare models
    models = build_models(X, y)
    comparison = compare_models(models, X, y)
    comparison.to_csv(OUTPUT_DIR / 'model_comparison.csv', index=False)

    # Select best model (by AIC)
    best_name = comparison.iloc[0]['model']
    best_model = models[best_name]
    print(f"\nBest model: {best_name}")

    # Generate plots
    plot_partial_dependence(
        best_model,
        list(FEATURE_COLS.keys()),
        OUTPUT_DIR / 'partial_dependence.png'
    )

    plot_diagnostics(best_model, X, y, OUTPUT_DIR / 'diagnostics.png')

    generate_polar_diagram(best_model, OUTPUT_DIR / 'polar_diagram.png')

    print(f"\nAnalysis complete. Results saved to {OUTPUT_DIR}/")


if __name__ == '__main__':
    main()
