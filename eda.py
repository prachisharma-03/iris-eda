import matplotlib.pyplot as plt
import pandas as pd

df = pd.read_csv(r"C:\Python315\Python315\IRIS.csv")
col_name = df.select_dtypes(include="number").columns[0]
col = df[col_name].dropna()

mean_val = col.mean()
median_val = col.median()
sd_sample = col.std(ddof=1)
sd_pop = col.std(ddof=0)
q1 = col.quantile(0.25)
q3 = col.quantile(0.75)
iqr = q3 - q1
lower_fence = q1 - 1.5 * iqr
upper_fence = q3 + 1.5 * iqr
outliers = col[(col < lower_fence) | (col > upper_fence)]

fig, (ax_hist, ax_box) = plt.subplots(1, 2, figsize=(11, 4.2))

col.plot(kind="hist", ax=ax_hist, bins=12, color="skyblue", edgecolor="navy")
ax_hist.axvline(
    mean_val,
    color="green",
    linestyle="--",
    linewidth=1.8,
    label=f"Mean ({mean_val:.2f})",
)
ax_hist.axvline(
    median_val,
    color="crimson",
    linestyle="-",
    linewidth=1.8,
    label=f"Median ({median_val:.2f})",
)
ax_hist.set_title(f"Histogram: {col_name}")
ax_hist.set_xlabel(col_name)
ax_hist.set_ylabel("Frequency")
ax_hist.legend()
ax_hist.grid(axis="y", linestyle=":", alpha=0.6)

col.plot(
    kind="box",
    ax=ax_box,
    patch_artist=True,
    boxprops=dict(facecolor="lightblue", edgecolor="navy"),
    medianprops=dict(color="crimson", linewidth=2),
    whiskerprops=dict(color="navy", linestyle="--"),
    capprops=dict(color="navy"),
    flierprops=dict(
        marker="o",
        markerfacecolor="red",
        markeredgecolor="darkred",
        markersize=6,
    ),
)
ax_box.set_title(f"Boxplot & Outliers: {col_name}")
ax_box.set_ylabel(col_name)
ax_box.set_xticklabels([col_name])
ax_box.grid(axis="y", linestyle=":", alpha=0.6)

plt.tight_layout()
plt.show()

print(f"Column: {col_name} | Count: {len(col)}")
print(f"Mean: {mean_val:.2f} | Median: {median_val:.2f}")
print(f"Sample SD (ddof=1): {sd_sample:.2f} | Pop SD (ddof=0): {sd_pop:.2f}")
print(f"Q1: {q1:.2f} | Q3: {q3:.2f} | IQR: {iqr:.2f}")
print(f"Fences: [{lower_fence:.2f}, {upper_fence:.2f}]")
print("Outliers:", outliers.tolist())
