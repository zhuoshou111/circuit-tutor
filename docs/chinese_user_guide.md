# CircuitTutor 中文可视化界面使用指南

CircuitTutor 提供一个基于 Streamlit 的中文学习界面，帮助本科电路分析课程中的学生交互式理解复阻抗、相角、RLC 谐振、品质因数和频率响应。

这个界面是第一版 GUI，目标是教学辅助，不是完整电路仿真器。

## 安装

在项目根目录运行：

```bash
python -m pip install -e ".[app]"
```

如果你还需要运行测试：

```bash
python -m pip install -e ".[dev,app]"
```

## 启动界面

```bash
streamlit run src/circuit_tutor/app.py
```

浏览器打开后，页面标题为：

```text
CircuitTutor 电路分析学习工具
```

## 侧边栏参数

侧边栏可以选择三类内容：

- 串联 RLC 电路
- 并联 RLC 电路
- 基本元件阻抗

常用输入包括：

- 电阻 `R / Ω`
- 电感 `L / H`
- 电容 `C / F`
- 频率 `f / Hz`
- 电压有效值 `U / V`
- 起始频率、终止频率、采样点数

注意：电容如果题目给的是 `μF`，需要先换算成 `F`。例如 `1 μF = 1e-6 F`。

## 串联 RLC 电路

串联 RLC 的总阻抗为：

$$
Z = R + j(\omega L - \frac{1}{\omega C})
$$

界面会显示：

- 串联 RLC 电路图
- 复阻抗直角坐标形式
- 阻抗模值
- 阻抗相角
- 谐振频率
- 品质因数 `Q`
- 带宽
- 当前频率下的电流有效值
- 阻抗模值-频率曲线
- 阻抗相角-频率曲线
- 电流幅值-频率曲线

串联谐振条件是：

$$
\operatorname{Im}(Z) = 0
$$

因此：

$$
\omega L = \frac{1}{\omega C}
$$

得到：

$$
\omega_0 = \frac{1}{\sqrt{LC}}
$$

再由 $\omega = 2\pi f$ 得：

$$
f_0 = \frac{1}{2\pi\sqrt{LC}}
$$

在串联 RLC 电路中，谐振时阻抗最小；如果电压有效值固定，电流幅值最大。

## 并联 RLC 电路

并联 RLC 更适合从导纳开始分析：

$$
Y = \frac{1}{R} + \frac{1}{j\omega L} + j\omega C
$$

等效阻抗为：

$$
Z = \frac{1}{Y}
$$

第一版界面会显示并联导纳、等效阻抗和理想谐振频率。并联 RLC 的品质因数和带宽会随课程采用的模型和定义变化，后续版本会单独扩展。

界面也会显示并联 RLC 电路图，帮助区分“元件并联”与“元件串联”的连接方式。

## 基本元件阻抗

电阻：

$$
Z_R = R
$$

电感：

$$
Z_L = j\omega L
$$

电容：

$$
Z_C = \frac{1}{j\omega C} = -\frac{j}{\omega C}
$$

界面会显示每种元件的复阻抗、模值和相角。

当你切换电阻、电感或电容时，界面会同步显示对应的基本元件电路图。

## 常见错误

- 混淆角频率 $\omega$ 和普通频率 $f$。
- 忘记使用 $\omega = 2\pi f$。
- 电容单位从 `μF` 换算到 `F` 时出错。
- 把串联谐振和并联谐振的现象混为一谈。
- 只看阻抗大小，忽略复数相角。

## 输入错误处理

如果参数不合法，界面会用中文提示错误。例如：

- `R`、`L`、`C`、`f` 在需要参与计算时必须大于 0。
- 电压有效值不能为负。
- 起始频率必须小于终止频率。
- 采样点数必须至少为 2。

这些限制用于避免除零、无意义频率扫描和不符合课程理想模型的输入。

## 新增命令行学习功能

除 Streamlit 界面外, CircuitTutor 还提供了一组适合课堂验算的命令行功能。

### 分压与分流

串联电路的分压公式为:

$$
V_k = V_s \frac{Z_k}{Z_1 + Z_2 + \cdots + Z_n}
$$

并联电路的分流公式使用导纳:

$$
I_k = I_s \frac{Y_k}{Y_1 + Y_2 + \cdots + Y_n}, \quad Y_k = \frac{1}{Z_k}
$$

示例:

```bash
circuit-tutor divider voltage --V-real 12 --V-imag 0 --Z-real 2 --Z-imag 0 --Z-real 4 --Z-imag 0
circuit-tutor divider current --I-real 3 --I-imag 0 --Z-real 6 --Z-imag 0 --Z-real 3 --Z-imag 0
```

### 交流功率与功率因数

复功率使用有效值相量:

$$
S = V_{rms} I_{rms}^*
$$

其中实部是有功功率 $P$, 虚部是无功功率 $Q$, 模长是视在功率 $|S|$。

```bash
circuit-tutor power ac --V-real 120 --V-imag 0 --I-real 10 --I-imag -5
```

输出会给出有功功率、无功功率、视在功率、功率因数以及超前或滞后判断。

### RMS 与峰值换算

正弦量的有效值和峰值满足:

$$
V_{peak} = V_{rms}\sqrt{2}
$$

```bash
circuit-tutor convert rms-peak --rms 10
circuit-tutor convert peak-rms --peak 14.1421356237
```

### 并联 RLC 的 Q、带宽与半功率点

理想并联 RLC 使用:

$$
Q = \frac{R}{\omega_0 L}
$$

$$
\Delta f = \frac{1}{2\pi R C}
$$

示例:

```bash
circuit-tutor rlc parallel --R 1000 --L 0.1 --C 10e-6 --f 159.15494309189535
circuit-tutor rlc half-power parallel --R 1000 --L 0.1 --C 10e-6
```

半功率点用于观察谐振曲线的宽窄。串联 RLC 和并联 RLC 的半功率点物理含义不同, 使用时要注意电路连接方式。
