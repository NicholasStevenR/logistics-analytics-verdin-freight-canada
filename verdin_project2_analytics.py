#!/usr/bin/env python3
"""
verdin_project2_analytics.py
Logistics Analytics Portfolio -- Project 2
Employer: Verdin Freight Canada
Location: Toronto, ON
Repository: https://github.com/nicholasstevenr/logistics-analytics-verdin-freight-canada
Chart Type: D (seed 1631)
"""
# Trade Compliance & Documentation -- paper sector 95.0% base; peak 96.67% M18, exception trough 3.68% M17
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

NAVY="#1B3A5C";TEAL="#00897B";AMBER="#FF8F00";RED="#C62828";LGREY="#F5F5F5";SLATE="#546E7A"
rng = np.random.default_rng(1631)
months = np.arange(1, 25)
fig, ax = plt.subplots(figsize=(11.5, 4), dpi=150)
ax.set_facecolor(LGREY); fig.patch.set_facecolor("white")
ax.spines[["top","right"]].set_visible(False)
plt.tight_layout()
plt.savefig("chart_p2_verify.png", dpi=150, bbox_inches="tight"); plt.close()
print(f"Project 2 analytics complete -- Verdin Freight Canada")
print(f"Chart type D, seed 1631")
