import math

import streamlit as st


st.set_page_config(
    page_title="일차함수 그래프",
    page_icon="📈",
    layout="centered",
)


def format_number(value: float) -> str:
    rounded = round(value, 1)
    if rounded == 0:
        rounded = 0
    return f"{rounded:.1f}".rstrip("0").rstrip(".")


def format_equation(slope: float, intercept: float) -> str:
    if slope == 0:
        expression = ""
    elif slope == 1:
        expression = "x"
    elif slope == -1:
        expression = "-x"
    else:
        expression = f"{format_number(slope)}x"

    if intercept > 0:
        expression += f" + {format_number(intercept)}"
    elif intercept < 0:
        expression += f" - {format_number(abs(intercept))}"

    return f"y = {expression or '0'}"


def nice_tick_step(span: float, target_ticks: int = 8) -> float:
    raw_step = span / target_ticks
    magnitude = 10 ** math.floor(math.log10(raw_step))
    fraction = raw_step / magnitude
    if fraction <= 1:
        nice_fraction = 1
    elif fraction <= 2:
        nice_fraction = 2
    elif fraction <= 5:
        nice_fraction = 5
    else:
        nice_fraction = 10
    return nice_fraction * magnitude


def make_graph(slope: float, intercept: float) -> str:
    width, height = 900, 520
    left, right, top, bottom = 68, 28, 28, 52
    plot_width = width - left - right
    plot_height = height - top - bottom
    x_min, x_max = -10, 10

    endpoint_values = (slope * x_min + intercept, slope * x_max + intercept)
    data_min = min(*endpoint_values, 0)
    data_max = max(*endpoint_values, 0)
    padding = max((data_max - data_min) * 0.12, 2)
    y_step = nice_tick_step(data_max - data_min + 2 * padding)
    y_min = math.floor((data_min - padding) / y_step) * y_step
    y_max = math.ceil((data_max + padding) / y_step) * y_step

    def x_position(value: float) -> float:
        return left + (value - x_min) / (x_max - x_min) * plot_width

    def y_position(value: float) -> float:
        return top + (y_max - value) / (y_max - y_min) * plot_height

    grid = []
    for tick in range(-10, 11, 2):
        x = x_position(tick)
        grid.append(
            f'<line x1="{x:.2f}" y1="{top}" x2="{x:.2f}" y2="{height - bottom}" '
            'class="grid-line"/>'
        )
        if tick != 0:
            grid.append(
                f'<text x="{x:.2f}" y="{height - bottom + 24}" '
                f'class="tick-label" text-anchor="middle">{tick}</text>'
            )

    tick = math.ceil(y_min / y_step) * y_step
    while tick <= y_max + y_step * 0.001:
        y = y_position(tick)
        grid.append(
            f'<line x1="{left}" y1="{y:.2f}" x2="{width - right}" y2="{y:.2f}" '
            'class="grid-line"/>'
        )
        if abs(tick) > y_step * 0.001:
            grid.append(
                f'<text x="{left - 12}" y="{y + 4:.2f}" '
                f'class="tick-label" text-anchor="end">{format_number(tick)}</text>'
            )
        tick += y_step

    x_axis_y = y_position(0)
    y_axis_x = x_position(0)
    line_start = (x_position(x_min), y_position(endpoint_values[0]))
    line_end = (x_position(x_max), y_position(endpoint_values[1]))
    intercept_y = y_position(intercept)
    return f"""
    <svg class="graph" viewBox="0 0 {width} {height}" role="img"
         aria-label="{format_equation(slope, intercept)} 그래프">
      <defs>
        <clipPath id="plot-area">
          <rect x="{left}" y="{top}" width="{plot_width}" height="{plot_height}"/>
        </clipPath>
      </defs>
      {''.join(grid)}
      <line x1="{left}" y1="{x_axis_y:.2f}" x2="{width - right}" y2="{x_axis_y:.2f}"
            class="axis-line"/>
      <line x1="{y_axis_x:.2f}" y1="{top}" x2="{y_axis_x:.2f}" y2="{height - bottom}"
            class="axis-line"/>
      <g clip-path="url(#plot-area)">
        <line x1="{line_start[0]:.2f}" y1="{line_start[1]:.2f}"
              x2="{line_end[0]:.2f}" y2="{line_end[1]:.2f}" class="function-line"/>
        <circle cx="{y_axis_x:.2f}" cy="{intercept_y:.2f}" r="6" class="intercept-dot"/>
      </g>
      <text x="{width - right}" y="{x_axis_y - 10:.2f}" class="axis-label"
            text-anchor="end">x</text>
      <text x="{y_axis_x + 12:.2f}" y="{top + 14}" class="axis-label">y</text>
      <text x="{y_axis_x + 13:.2f}" y="{intercept_y - 12:.2f}" class="point-label">
        (0, {format_number(intercept)})
      </text>
    </svg>
    """


st.markdown(
    """
    <style>
      .stApp {
        background:
          radial-gradient(ellipse at 8% 0%, rgba(119, 160, 255, .13), transparent 34%),
          #f6f8fc;
      }
      .block-container { max-width: 930px; padding-top: 3rem; padding-bottom: 4rem; }
      .eyebrow {
        color: #64748b; font-size: .78rem; font-weight: 700;
        letter-spacing: .12em; text-transform: uppercase; margin-bottom: .35rem;
      }
      h1 { color: #172554; letter-spacing: -.04em; }
      .subtitle { color: #64748b; margin: -.45rem 0 1.8rem; }
      .control-card, .graph-card {
        background: rgba(255,255,255,.92); border: 1px solid #e6eaf2;
        border-radius: 20px; box-shadow: 0 12px 35px rgba(32, 52, 94, .06);
      }
      .control-card { padding: 1.25rem 1.5rem .4rem; margin-bottom: 1rem; }
      .equation {
        color: #1d4ed8; background: #eff5ff; border: 1px solid #dce8ff;
        border-radius: 14px; padding: 1rem 1.2rem; text-align: center;
        font-size: 1.65rem; font-weight: 750; letter-spacing: -.03em;
        margin: .25rem 0 1.2rem;
      }
      .graph-card { padding: 1rem 1rem .5rem; }
      .graph { display: block; width: 100%; height: auto; }
      .grid-line { stroke: #e9edf4; stroke-width: 1; }
      .axis-line { stroke: #94a3b8; stroke-width: 1.5; }
      .tick-label, .axis-label {
        fill: #8491a5; font: 12px sans-serif;
      }
      .axis-label { font-weight: 700; font-style: italic; }
      .function-line {
        stroke: #4169e1; stroke-width: 4; stroke-linecap: round;
      }
      .intercept-dot { fill: #fff; stroke: #4169e1; stroke-width: 3; }
      .point-label { fill: #4169e1; font: 600 12px sans-serif; }
      .caption { color: #8491a5; font-size: .82rem; text-align: center; padding: .5rem 0 0; }
      [data-testid="stMetric"] {
        background: #fff; border: 1px solid #e6eaf2; border-radius: 14px;
        padding: .9rem 1rem;
      }
      @media (max-width: 640px) {
        .block-container { padding: 2rem 1rem 3rem; }
        .control-card { padding: 1rem 1rem .3rem; }
        .graph-card { padding: .4rem; }
      }
    </style>
    """,
    unsafe_allow_html=True,
)

st.markdown('<div class="eyebrow">MATH · INTERACTIVE</div>', unsafe_allow_html=True)
st.title("일차함수 그래프")
st.markdown(
    '<p class="subtitle">슬라이더를 움직여 기울기와 y절편이 그래프에 미치는 변화를 살펴보세요.</p>',
    unsafe_allow_html=True,
)

st.markdown('<div class="control-card">', unsafe_allow_html=True)
left_col, right_col = st.columns(2)
with left_col:
    slope = st.slider("기울기  a", min_value=-5.0, max_value=5.0, value=1.0, step=0.1)
with right_col:
    intercept = st.slider("y절편  b", min_value=-10.0, max_value=10.0, value=0.0, step=0.5)
st.markdown("</div>", unsafe_allow_html=True)

st.markdown(
    f'<div class="equation">{format_equation(slope, intercept)}</div>',
    unsafe_allow_html=True,
)
metric_a, metric_b, metric_note = st.columns([1, 1, 1.5])
metric_a.metric("기울기 · a", format_number(slope))
metric_b.metric("y절편 · b", format_number(intercept))
metric_note.metric("y절편 좌표", f"(0, {format_number(intercept)})")

st.markdown('<div class="graph-card">', unsafe_allow_html=True)
st.markdown(make_graph(slope, intercept), unsafe_allow_html=True)
st.markdown(
    '<div class="caption">파란 점은 y절편 (0, b)을 나타냅니다.</div>',
    unsafe_allow_html=True,
)
st.markdown("</div>", unsafe_allow_html=True)
