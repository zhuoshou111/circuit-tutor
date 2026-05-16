import pytest

from circuit_tutor.cli import main


@pytest.mark.parametrize(
    "argv",
    [
        ["impedance", "resistor", "--R", "100"],
        ["impedance", "inductor", "--L", "0.01", "--f", "1000"],
        ["impedance", "capacitor", "--C", "1e-6", "--f", "1000"],
        ["rlc", "series", "--R", "10", "--L", "0.01", "--C", "1e-6", "--f", "1000"],
        ["rlc", "resonance", "--R", "10", "--L", "0.01", "--C", "1e-6"],
    ],
)
def test_cli_commands_print_student_friendly_impedance_output(argv, capsys):
    exit_code = main(argv)

    output = capsys.readouterr().out

    assert exit_code == 0
    assert "Rectangular:" in output
    assert "Magnitude:" in output
    assert "Phase:" in output
    assert "Formula:" in output
    assert "Explanation:" in output


def test_cli_resistor_command_reports_expected_values(capsys):
    main(["impedance", "resistor", "--R", "100"])

    output = capsys.readouterr().out

    assert "Z_R = R" in output
    assert "100 ohm" in output
    assert "0 deg" in output


def test_cli_rlc_resonance_reports_resonance_formula(capsys):
    main(["rlc", "resonance", "--R", "10", "--L", "0.01", "--C", "1e-6"])

    output = capsys.readouterr().out

    assert "f0 = 1/(2*pi*sqrt(L*C))" in output
    assert "At resonance" in output


def test_cli_reports_formula_input_errors_without_traceback(capsys):
    with pytest.raises(SystemExit) as exc_info:
        main(["impedance", "capacitor", "--C", "0", "--f", "1000"])

    captured = capsys.readouterr()

    assert exc_info.value.code == 2
    assert "C must be greater than zero" in captured.err
    assert "Traceback" not in captured.err
