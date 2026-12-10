"""Smoke test: the sampling loop runs headless and plots every 50 samples."""

import sys
from pathlib import Path

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

import main  # noqa: E402


def test_main_plots_every_50_samples(monkeypatch):
    shown = []
    monkeypatch.setattr(plt, "show", lambda: shown.append(plt.gca().get_title()))
    np.random.seed(0)

    main.init()
    main.main()

    assert len(shown) == 1000 // 50
    assert shown[0] == "Estimation vs True Distribution after 1 samples"
    assert shown[-1] == "Estimation vs True Distribution after 951 samples"
