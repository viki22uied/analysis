import cv2
import matplotlib
import numpy as np
import pytest

matplotlib.use("Agg")

from src.thermal_analysis import COLORMAPS, ThermalImageAnalyzer


def make_image(temps, low=20.0, high=42.0, colormap="jet"):
    levels = np.round((temps - low) / (high - low) * 255).astype(np.uint8)
    return cv2.cvtColor(cv2.applyColorMap(levels, COLORMAPS[colormap]), cv2.COLOR_BGR2RGB)


@pytest.fixture
def analyzer():
    return ThermalImageAnalyzer(temp_range=(20.0, 42.0))


@pytest.mark.parametrize("colormap", ["jet", "hot"])
def test_reads_temperatures_back(analyzer, colormap):
    temps = np.tile(np.linspace(20, 42, 200), (10, 1))
    result = analyzer.extract_temperature_map(make_image(temps, colormap=colormap), colormap)
    assert np.abs(result - temps).max() < 0.5


def test_unknown_colormap(analyzer):
    with pytest.raises(ValueError):
        analyzer.extract_temperature_map(np.zeros((2, 2, 3), np.uint8), "blue")


def test_finds_fever_and_one_hot_spot(analyzer):
    temps = np.full((100, 100), 34.0)
    temps[40:50, 40:50] = 38.5
    results = analyzer.analyze_temperature(make_image(temps))
    assert results["fever_detected"]
    assert results["num_hot_spots"] == 1
    assert analyzer.classify_condition(results).startswith("MODERATE")


def test_normal_image_has_no_fever(analyzer):
    results = analyzer.analyze_temperature(make_image(np.full((50, 50), 36.5)))
    assert not results["fever_detected"]
    assert results["num_hot_spots"] == 0


def test_difference_between_two_regions(analyzer):
    temps = np.full((20, 40), 33.0)
    temps[:, 20:] = 35.2
    assert analyzer.calculate_temperature_differential(temps, (0, 0, 20, 20), (20, 0, 40, 20)) == pytest.approx(2.2)


def test_plots_are_saved(analyzer, tmp_path):
    results = analyzer.analyze_temperature(make_image(np.full((20, 20), 36.5)))
    analyzer.visualize_heatmap(results["temperature_map"], save_path=str(tmp_path / "a.png"))
    analyzer.visualize_analysis(results, save_path=str(tmp_path / "b.png"))
    assert (tmp_path / "a.png").stat().st_size and (tmp_path / "b.png").stat().st_size


def test_missing_file(analyzer):
    with pytest.raises(ValueError):
        analyzer.load_image("missing.png")
