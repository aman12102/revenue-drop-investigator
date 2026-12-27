"""Save the revenue bridge as an image. Run: python chart.py"""
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

from analysis import bridge, load

b = bridge(load())
labels = ["2024", "Volume", "Mix", "Price", "2025"]
values = [b["revenue_before"], b["volume"], b["mix"], b["price"], b["revenue_after"]]
fig, ax = plt.subplots(figsize=(9, 4.5))
running = 0
for i, (label, v) in enumerate(zip(labels, values)):
    v /= 1e7
    total = label in ("2024", "2025")
    bottom = 0 if total else running + min(v, 0)
    height = v if total else abs(v)
    ax.bar(label, height, bottom=bottom, color="#4c78a8" if total else ("#d62728" if v < 0 else "#2ca02c"))
    ax.text(i, bottom + height + 0.2, f"{v:.2f}" if total else f"{v:+.2f}", ha="center")
    running = v if total else running + v
ax.set_title("Revenue bridge, 2024 to 2025 (INR crore, synthetic data)")
fig.tight_layout()
fig.savefig("images/revenue_bridge.png", dpi=120)
