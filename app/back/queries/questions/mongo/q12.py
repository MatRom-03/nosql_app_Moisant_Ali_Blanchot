from __future__ import annotations

import matplotlib
import matplotlib.pyplot as plt
import numpy as np
from scipy import stats

from app.back.queries.base import BaseQuery, QueryResponse

matplotlib.use("Agg")


class Q12(BaseQuery):
    question_id = "q12"
    question = "Q12 - Runtime/Revenue correlation"

    def run(self, context) -> QueryResponse:
        data = list(
            context.db["films"].find(
                {
                    "Runtime (Minutes)": {"$type": ["double", "int", "long", "decimal"], "$gt": 0},
                    "Revenue (Millions)": {"$type": ["double", "int", "long", "decimal"], "$gt": 0},
                },
                {"_id": 0, "Runtime (Minutes)": 1, "Revenue (Millions)": 1},
            )
        )
        runtimes = [row["Runtime (Minutes)"] for row in data]
        revenues = [row["Revenue (Millions)"] for row in data]
        corr, pvalue = stats.pearsonr(runtimes, revenues)

        fig, ax = plt.subplots(figsize=(9, 5))
        ax.scatter(runtimes, revenues, alpha=0.65, color="#4aa3a2", s=46, edgecolors="white", linewidths=0.5)
        slope, intercept = np.polyfit(runtimes, revenues, 1)
        x_line = np.linspace(min(runtimes), max(runtimes), 200)
        ax.plot(x_line, slope * x_line + intercept, color="#ec6b56", linewidth=2)
        ax.set_xlabel("Runtime (min)")
        ax.set_ylabel("Revenue (M$)")
        ax.set_title("Runtime / Revenue correlation")
        plt.tight_layout()

        return QueryResponse((fig, corr, pvalue))
