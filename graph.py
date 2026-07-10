import pandas as pd
import plotly.express as px
from plotly.subplots import make_subplots

# CSV 읽기
df = pd.read_csv("flight_info.csv")

# --------------------
# 운항 횟수
# --------------------
count = df["airlineKorean"].value_counts().reset_index()
count.columns = ["항공사", "운항횟수"]

fig1 = px.bar(
    count,
    x="항공사",
    y="운항횟수",
    color="운항횟수",
    color_continuous_scale="Viridis",
    text="운항횟수"
)

fig1.update_traces(
    textposition="outside",
    marker_line_color="white",
    marker_line_width=2
)

# --------------------
# 평균 지연시간
# --------------------
delay = df.groupby("airlineKorean")["delay"].mean().reset_index()
delay.columns = ["항공사", "평균지연시간"]

fig2 = px.bar(
    delay,
    x="항공사",
    y="평균지연시간",
    color="평균지연시간",
    color_continuous_scale="Turbo",
    text="평균지연시간"
)

fig2.update_traces(
    texttemplate="%{text:.0f}분",
    textposition="outside",
    marker_line_color="white",
    marker_line_width=2
)

# --------------------
# 두 그래프 합치기
# --------------------
fig = make_subplots(
    rows=2,
    cols=1,
    subplot_titles=(
        "항공사별 운항 횟수",
        "항공사별 평균 지연시간"
    )
)

for trace in fig1.data:
    fig.add_trace(trace, row=1, col=1)

for trace in fig2.data:
    fig.add_trace(trace, row=2, col=1)

fig.update_layout(
    title="✈ 공항 항공편 데이터 분석 대시보드",
    title_x=0.5,
    template="plotly_dark",
    height=900,
    showlegend=False,
    font=dict(size=15),
    paper_bgcolor="#1f2937",
    plot_bgcolor="#111827"
)

fig.write_html("graph.html")

print("시각화 완료! graph.html 생성")
