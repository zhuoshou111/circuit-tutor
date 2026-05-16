"""Simplified Chinese Streamlit interface for CircuitTutor."""

from __future__ import annotations

import math
from collections.abc import Mapping
from typing import Any

import matplotlib.pyplot as plt

from circuit_tutor.impedance import (
    capacitor_impedance,
    impedance_polar,
    inductor_impedance,
    resistor_impedance,
)
from circuit_tutor.resonance import (
    parallel_rlc_admittance,
    parallel_rlc_impedance,
    series_bandwidth,
    series_quality_factor,
    series_resonance_frequency,
    series_rlc_impedance,
)
from circuit_tutor.schematics import (
    plot_component_circuit_diagram,
    plot_parallel_rlc_circuit_diagram,
    plot_series_rlc_circuit_diagram,
)
from circuit_tutor.visualization import (
    plot_series_rlc_current_response,
    plot_series_rlc_impedance_response,
    plot_series_rlc_phase_response,
)


def validate_positive_parameters(parameters: Mapping[str, float]) -> list[str]:
    """Return Chinese validation errors for parameters that must be positive."""

    errors: list[str] = []
    for name, value in parameters.items():
        try:
            number = float(value)
        except (TypeError, ValueError):
            errors.append(f"{name} 必须是数字。")
            continue
        if not math.isfinite(number):
            errors.append(f"{name} 必须是有限数值。")
        elif number <= 0:
            errors.append(f"{name} 必须大于 0。")
    return errors


def validate_nonnegative_parameters(parameters: Mapping[str, float]) -> list[str]:
    """Return Chinese validation errors for parameters that must not be negative."""

    errors: list[str] = []
    for name, value in parameters.items():
        try:
            number = float(value)
        except (TypeError, ValueError):
            errors.append(f"{name} 必须是数字。")
            continue
        if not math.isfinite(number):
            errors.append(f"{name} 必须是有限数值。")
        elif number < 0:
            errors.append(f"{name} 不能为负数。")
    return errors


def validate_frequency_sweep(
    f_min: float,
    f_max: float,
    num_points: int,
) -> list[str]:
    """Return Chinese validation errors for a frequency sweep."""

    errors = validate_positive_parameters({"起始频率": f_min, "终止频率": f_max})
    try:
        points = int(num_points)
    except (TypeError, ValueError):
        errors.append("采样点数必须是整数。")
        return errors

    try:
        f_min_value = float(f_min)
        f_max_value = float(f_max)
    except (TypeError, ValueError):
        f_min_value = math.nan
        f_max_value = math.nan

    if (
        math.isfinite(f_min_value)
        and math.isfinite(f_max_value)
        and f_min_value >= f_max_value
    ):
        errors.append("起始频率必须小于终止频率。")
    if points < 2:
        errors.append("采样点数必须至少为 2。")
    return errors


def format_complex_ohms(impedance: complex) -> str:
    """Format a complex impedance in a student-friendly rectangular form."""

    sign = "+" if impedance.imag >= 0 else "-"
    return f"{impedance.real:.6g} {sign} j{abs(impedance.imag):.6g} Ω"


def build_series_rlc_summary(
    R: float,
    L: float,
    C: float,
    frequency_hz: float,
    voltage_rms: float,
) -> dict[str, Any]:
    """Return calculated values for the Streamlit series RLC view."""

    impedance = series_rlc_impedance(R, L, C, frequency_hz)
    polar = impedance_polar(impedance)
    magnitude = polar["magnitude"]
    current_rms = math.inf if magnitude == 0 else voltage_rms / magnitude
    return {
        "impedance": impedance,
        "polar": polar,
        "current_rms": current_rms,
        "resonance_frequency_hz": series_resonance_frequency(L, C),
        "quality_factor": series_quality_factor(R, L, C),
        "bandwidth_hz": series_bandwidth(R, L),
    }


def build_parallel_rlc_summary(
    R: float,
    L: float,
    C: float,
    frequency_hz: float,
) -> dict[str, Any]:
    """Return calculated values for the Streamlit parallel RLC view."""

    admittance = parallel_rlc_admittance(R, L, C, frequency_hz)
    impedance = parallel_rlc_impedance(R, L, C, frequency_hz)
    return {
        "admittance": admittance,
        "impedance": impedance,
        "polar": impedance_polar(impedance),
        "resonance_frequency_hz": series_resonance_frequency(L, C),
    }


def build_component_summary(
    component_type: str,
    R: float,
    L: float,
    C: float,
    frequency_hz: float,
) -> dict[str, Any]:
    """Return calculated values for a single ideal component."""

    if component_type == "电阻":
        impedance = resistor_impedance(R)
        formula = r"Z_R = R"
    elif component_type == "电感":
        impedance = inductor_impedance(L, frequency_hz)
        formula = r"Z_L = j\omega L"
    elif component_type == "电容":
        impedance = capacitor_impedance(C, frequency_hz)
        formula = r"Z_C = \frac{1}{j\omega C}"
    else:
        raise ValueError("component_type must be 电阻, 电感, or 电容")
    return {"impedance": impedance, "polar": impedance_polar(impedance), "formula": formula}


def chinese_series_derivation() -> str:
    """Return the Chinese derivation shown for a series RLC circuit."""

    return """
### 中文公式推导：串联 RLC 电路

总阻抗由电阻、电感和电容的串联阻抗相加得到：

$$
Z = R + j(\\omega L - \\frac{1}{\\omega C})
$$

串联谐振时，阻抗的虚部为零：

$$
\\operatorname{Im}(Z) = 0
$$

因此：

$$
\\omega L = \\frac{1}{\\omega C}
$$

两边同乘以 $\\omega C$：

$$
\\omega^2LC = 1
$$

所以谐振角频率为：

$$
\\omega_0 = \\frac{1}{\\sqrt{LC}}
$$

普通频率与角频率的关系是 $\\omega = 2\\pi f$，因此：

$$
f_0 = \\frac{1}{2\\pi\\sqrt{LC}}
$$

在串联 RLC 电路中，谐振时电感电抗和电容电抗互相抵消，
总阻抗最小，等于电阻 $R$。在电压有效值固定时，电流幅值达到最大。
""".strip()


def chinese_parallel_derivation() -> str:
    """Return a concise Chinese explanation for the parallel RLC view."""

    return """
### 中文公式说明：并联 RLC 电路

并联电路更适合先写导纳：

$$
Y = \\frac{1}{R} + \\frac{1}{j\\omega L} + j\\omega C
$$

其中 $1/R$ 是电阻支路导纳，$1/(j\\omega L)$ 是电感支路导纳，
$j\\omega C$ 是电容支路导纳。等效阻抗为：

$$
Z = \\frac{1}{Y}
$$

理想并联 RLC 的电感支路和电容支路虚部在 $\\omega_0 = 1/\\sqrt{LC}$
附近抵消。与串联 RLC 不同，并联谐振附近等效阻抗通常达到较大值。
""".strip()


def chinese_component_derivation(component_type: str) -> str:
    """Return a concise Chinese explanation for an ideal component."""

    explanations = {
        "电阻": """
### 电阻阻抗

理想电阻的电压和电流同相，因此阻抗是实数：

$$
Z_R = R
$$
""",
        "电感": """
### 电感阻抗

理想电感中电压相位超前电流 $90^\\circ$，阻抗为正虚数：

$$
Z_L = j\\omega L
$$
""",
        "电容": """
### 电容阻抗

理想电容中电流相位超前电压 $90^\\circ$，阻抗为负虚数：

$$
Z_C = \\frac{1}{j\\omega C} = -\\frac{j}{\\omega C}
$$
""",
    }
    return explanations[component_type].strip()


def chinese_common_mistakes() -> str:
    """Return Chinese reminders for common student mistakes."""

    return """
### 常见错误提醒

- 混淆角频率 $\\omega$ 和普通频率 $f$。
- 忘记 2\\pi：从 $f$ 换成 $\\omega$ 时必须使用 $\\omega = 2\\pi f$。
- 电容单位使用 $\\mu F$ 时没有换算成 $F$。
- 混淆串联 RLC 电路和并联 RLC 电路的谐振现象。
- 把复阻抗当成普通实数，只看大小而忽略相角。
""".strip()


def _load_streamlit():
    try:
        import streamlit as st
    except ModuleNotFoundError as exc:
        raise RuntimeError(
            "Streamlit is not installed. Install it with: "
            'python -m pip install -e ".[app]"'
        ) from exc
    return st


def _sidebar_inputs(st) -> dict[str, Any]:
    st.sidebar.header("参数设置")
    circuit_type = st.sidebar.selectbox(
        "电路类型选择",
        ["串联 RLC 电路", "并联 RLC 电路", "基本元件阻抗"],
    )
    component_type = "电阻"
    if circuit_type == "基本元件阻抗":
        component_type = st.sidebar.selectbox("元件类型", ["电阻", "电感", "电容"])

    st.sidebar.subheader("参数输入")
    R = st.sidebar.number_input("电阻 R / Ω", min_value=0.0, value=10.0, format="%.6g")
    L = st.sidebar.number_input("电感 L / H", min_value=0.0, value=0.01, format="%.6g")
    C = st.sidebar.number_input("电容 C / F", min_value=0.0, value=1e-6, format="%.6g")
    frequency_hz = st.sidebar.number_input(
        "频率 f / Hz",
        min_value=0.0,
        value=1_000.0,
        format="%.6g",
    )
    voltage_rms = st.sidebar.number_input(
        "电压有效值 U / V",
        min_value=0.0,
        value=5.0,
        format="%.6g",
    )

    st.sidebar.subheader("频率扫描范围")
    f_min = st.sidebar.number_input("起始频率", min_value=0.0, value=100.0, format="%.6g")
    f_max = st.sidebar.number_input("终止频率", min_value=0.0, value=10_000.0, format="%.6g")
    num_points = st.sidebar.number_input(
        "采样点数",
        min_value=2,
        max_value=10_000,
        value=800,
        step=1,
    )

    return {
        "circuit_type": circuit_type,
        "component_type": component_type,
        "R": R,
        "L": L,
        "C": C,
        "frequency_hz": frequency_hz,
        "voltage_rms": voltage_rms,
        "f_min": f_min,
        "f_max": f_max,
        "num_points": int(num_points),
    }


def _show_errors(st, errors: list[str]) -> None:
    st.error("请先修正以下输入：")
    for error in errors:
        st.write(f"- {error}")


def _show_parameter_summary(st, values: Mapping[str, Any]) -> None:
    st.subheader("参数汇总")
    st.table(
        {
            "参数": ["R", "L", "C", "f", "U"],
            "数值": [
                f"{values['R']:.6g} Ω",
                f"{values['L']:.6g} H",
                f"{values['C']:.6g} F",
                f"{values['frequency_hz']:.6g} Hz",
                f"{values['voltage_rms']:.6g} V",
            ],
        }
    )


def _show_impedance_result(st, impedance: complex, polar: Mapping[str, float]) -> None:
    st.subheader("计算结果")
    col1, col2, col3 = st.columns(3)
    col1.metric("复阻抗直角坐标形式", format_complex_ohms(impedance))
    col2.metric("阻抗模值", f"{polar['magnitude']:.6g} Ω")
    col3.metric("阻抗相角", f"{polar['phase_deg']:.6g}°")


def _show_circuit_diagram(st, fig) -> None:
    st.subheader("电路图")
    st.pyplot(fig)
    plt.close(fig)


def _render_series_page(st, values: Mapping[str, Any]) -> None:
    errors = []
    errors.extend(
        validate_positive_parameters(
            {
                "电阻 R": values["R"],
                "电感 L": values["L"],
                "电容 C": values["C"],
                "频率 f": values["frequency_hz"],
            }
        )
    )
    errors.extend(validate_nonnegative_parameters({"电压有效值 U": values["voltage_rms"]}))
    errors.extend(
        validate_frequency_sweep(values["f_min"], values["f_max"], values["num_points"])
    )
    if errors:
        _show_errors(st, errors)
        return

    _show_parameter_summary(st, values)
    _show_circuit_diagram(st, plot_series_rlc_circuit_diagram())
    summary = build_series_rlc_summary(
        values["R"],
        values["L"],
        values["C"],
        values["frequency_hz"],
        values["voltage_rms"],
    )
    _show_impedance_result(st, summary["impedance"], summary["polar"])

    col1, col2, col3 = st.columns(3)
    col1.metric("谐振频率", f"{summary['resonance_frequency_hz']:.6g} Hz")
    col2.metric("品质因数 Q", f"{summary['quality_factor']:.6g}")
    col3.metric("带宽", f"{summary['bandwidth_hz']:.6g} Hz")
    st.metric("当前频率下电流有效值", f"{summary['current_rms']:.6g} A")

    st.subheader("频率响应曲线")
    fig1 = plot_series_rlc_impedance_response(
        values["R"], values["L"], values["C"], values["f_min"], values["f_max"], values["num_points"]
    )
    st.pyplot(fig1)
    plt.close(fig1)

    fig2 = plot_series_rlc_phase_response(
        values["R"], values["L"], values["C"], values["f_min"], values["f_max"], values["num_points"]
    )
    st.pyplot(fig2)
    plt.close(fig2)

    fig3 = plot_series_rlc_current_response(
        values["R"],
        values["L"],
        values["C"],
        values["voltage_rms"],
        values["f_min"],
        values["f_max"],
        values["num_points"],
    )
    st.pyplot(fig3)
    plt.close(fig3)

    st.markdown(chinese_series_derivation())
    st.markdown(chinese_common_mistakes())


def _render_parallel_page(st, values: Mapping[str, Any]) -> None:
    errors = validate_positive_parameters(
        {
            "电阻 R": values["R"],
            "电感 L": values["L"],
            "电容 C": values["C"],
            "频率 f": values["frequency_hz"],
        }
    )
    if errors:
        _show_errors(st, errors)
        return

    _show_parameter_summary(st, values)
    _show_circuit_diagram(st, plot_parallel_rlc_circuit_diagram())
    summary = build_parallel_rlc_summary(
        values["R"], values["L"], values["C"], values["frequency_hz"]
    )
    _show_impedance_result(st, summary["impedance"], summary["polar"])
    st.write(f"并联导纳：`{summary['admittance'].real:.6g} + j{summary['admittance'].imag:.6g} S`")

    col1, col2, col3 = st.columns(3)
    col1.metric("理想谐振频率", f"{summary['resonance_frequency_hz']:.6g} Hz")
    col2.metric("品质因数 Q", "首版暂不输出")
    col3.metric("带宽", "首版暂不输出")

    st.markdown(chinese_parallel_derivation())
    st.info("并联 RLC 的 Q 和带宽定义会随课程模型和等效形式变化，后续版本会单独补充。")
    st.markdown(chinese_common_mistakes())


def _render_component_page(st, values: Mapping[str, Any]) -> None:
    component_type = values["component_type"]
    required = {"电阻 R": values["R"]}
    if component_type == "电感":
        required = {"电感 L": values["L"], "频率 f": values["frequency_hz"]}
    elif component_type == "电容":
        required = {"电容 C": values["C"], "频率 f": values["frequency_hz"]}

    errors = validate_positive_parameters(required)
    if errors:
        _show_errors(st, errors)
        return

    _show_parameter_summary(st, values)
    _show_circuit_diagram(st, plot_component_circuit_diagram(component_type))
    summary = build_component_summary(
        component_type,
        values["R"],
        values["L"],
        values["C"],
        values["frequency_hz"],
    )
    _show_impedance_result(st, summary["impedance"], summary["polar"])
    st.latex(summary["formula"])
    st.markdown(chinese_component_derivation(component_type))
    st.markdown(chinese_common_mistakes())


def main() -> None:
    """Run the Streamlit app."""

    st = _load_streamlit()
    st.set_page_config(page_title="CircuitTutor 电路分析学习工具", layout="wide")
    st.title("CircuitTutor 电路分析学习工具")
    st.write(
        "面向本科电路分析课程的交互式学习界面。"
        "你可以改变元件参数，观察复阻抗、谐振频率和频率响应曲线的变化。"
    )

    values = _sidebar_inputs(st)
    circuit_type = values["circuit_type"]
    if circuit_type == "串联 RLC 电路":
        _render_series_page(st, values)
    elif circuit_type == "并联 RLC 电路":
        _render_parallel_page(st, values)
    else:
        _render_component_page(st, values)


if __name__ == "__main__":
    main()
