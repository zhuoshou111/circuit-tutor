import matplotlib

matplotlib.use("Agg")

from matplotlib.figure import Figure

from circuit_tutor.visualization import (
    plot_parallel_rlc_impedance_response,
    plot_parallel_rlc_phase_response,
    plot_series_rlc_current_response,
    plot_series_rlc_impedance_response,
    plot_series_rlc_phase_response,
    plot_series_rlc_voltage_response,
)


def test_plot_series_rlc_impedance_response_returns_figure_and_saves(tmp_path):
    output = tmp_path / "impedance.png"

    fig = plot_series_rlc_impedance_response(
        R=10.0,
        L=0.1,
        C=10e-6,
        f_min=10.0,
        f_max=1_000.0,
        num_points=20,
        save_path=output,
    )

    assert isinstance(fig, Figure)
    assert output.exists()
    assert fig.axes[0].get_xlabel() == "Frequency (Hz)"
    assert fig.axes[0].get_ylabel() == "|Z| (ohm)"
    assert "Series RLC impedance magnitude" in fig.axes[0].get_title()


def test_plot_series_rlc_impedance_response_can_mark_resonance():
    fig = plot_series_rlc_impedance_response(
        R=10.0,
        L=0.1,
        C=10e-6,
        f_min=10.0,
        f_max=1_000.0,
        num_points=20,
        mark_resonance=True,
    )

    assert len(fig.axes[0].lines) == 2


def test_plot_series_rlc_phase_response_returns_figure_and_labels_axes():
    fig = plot_series_rlc_phase_response(
        R=10.0,
        L=0.1,
        C=10e-6,
        f_min=10.0,
        f_max=1_000.0,
        num_points=20,
    )

    assert isinstance(fig, Figure)
    assert fig.axes[0].get_xlabel() == "Frequency (Hz)"
    assert fig.axes[0].get_ylabel() == "Phase angle (degrees)"
    assert "Series RLC impedance phase" in fig.axes[0].get_title()


def test_plot_parallel_rlc_impedance_response_returns_figure_and_saves(tmp_path):
    output = tmp_path / "parallel_impedance.png"

    fig = plot_parallel_rlc_impedance_response(
        R=1_000.0,
        L=0.1,
        C=10e-6,
        f_min=10.0,
        f_max=1_000.0,
        num_points=20,
        save_path=output,
        mark_resonance=True,
    )

    assert isinstance(fig, Figure)
    assert output.exists()
    assert fig.axes[0].get_xlabel() == "Frequency (Hz)"
    assert fig.axes[0].get_ylabel() == "|Z| (ohm)"
    assert "Parallel RLC impedance magnitude" in fig.axes[0].get_title()
    assert len(fig.axes[0].lines) == 2


def test_plot_parallel_rlc_phase_response_returns_figure_and_labels_axes():
    fig = plot_parallel_rlc_phase_response(
        R=1_000.0,
        L=0.1,
        C=10e-6,
        f_min=10.0,
        f_max=1_000.0,
        num_points=20,
    )

    assert isinstance(fig, Figure)
    assert fig.axes[0].get_xlabel() == "Frequency (Hz)"
    assert fig.axes[0].get_ylabel() == "Phase angle (degrees)"
    assert "Parallel RLC impedance phase" in fig.axes[0].get_title()


def test_plot_series_rlc_current_response_uses_voltage_over_impedance():
    fig = plot_series_rlc_current_response(
        R=10.0,
        L=0.1,
        C=10e-6,
        voltage_rms=10.0,
        f_min=159.15494309189535,
        f_max=159.15494309189535,
        num_points=1,
    )

    y_data = fig.axes[0].lines[0].get_ydata()

    assert y_data[0] == 1.0
    assert fig.axes[0].get_xlabel() == "Frequency (Hz)"
    assert fig.axes[0].get_ylabel() == "Current magnitude (A RMS)"
    assert "Series RLC current magnitude" in fig.axes[0].get_title()


def test_plot_series_rlc_voltage_response_shows_all_component_voltages():
    fig = plot_series_rlc_voltage_response(
        R=10.0,
        L=0.1,
        C=10e-6,
        voltage_rms=10.0,
        f_min=159.15494309189535,
        f_max=159.15494309189535,
        num_points=1,
    )

    ax = fig.axes[0]

    assert isinstance(fig, Figure)
    assert ax.get_xlabel() == "Frequency (Hz)"
    assert ax.get_ylabel() == "Voltage magnitude (V RMS)"
    assert "Series RLC component voltage response" in ax.get_title()
    assert [line.get_label() for line in ax.lines] == ["|V_R|", "|V_L|", "|V_C|"]
    assert ax.lines[0].get_ydata()[0] == 10.0


def test_plot_helpers_reject_invalid_frequency_ranges():
    try:
        plot_series_rlc_impedance_response(
            R=10.0,
            L=0.1,
            C=10e-6,
            f_min=1_000.0,
            f_max=10.0,
        )
    except ValueError as exc:
        assert "f_max" in str(exc)
    else:
        raise AssertionError("Expected invalid frequency range to raise ValueError")
