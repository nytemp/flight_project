import pandas as pd
import plotly.express as px
from plotly.subplots import make_subplots

# CSV 읽기
df = pd.read_csv("flight_info.csv")

# ----------------------------
# 그래프1 : 항공사별 운항 횟수
# ----------------------------
count = df["airlineKorean"].value_counts().reset_index()
count.columns = ["항공사", "운항횟수"]

fig1 = px.bar(
    count,
    x="항공사",
    y="운항횟수",
    text="운항횟수",
    title="항공사별 운항 횟수",
    color_discrete_sequence=["#3B82F6"]
)

fig1.update_traces(
    textposition="outside",
    marker_line_color="white",
    marker_line_width=2
)

# ----------------------------
# 그래프2 : 항공사별 평균 지연시간
# ----------------------------
delay = df.groupby("airlineKorean")["delay"].mean().reset_index()
delay.columns = ["항공사", "평균지연시간"]

fig2 = px.bar(
    delay,
    x="항공사",
    y="평균지연시간",
    text="평균지연시간",
    title="항공사별 평균 지연시간",
    color_discrete_sequence=["#10B981"]
)

fig2.update_traces(
    texttemplate="%{text:.0f}분",
    textposition="outside",
    marker_line_color="white",
    marker_line_width=2
)

# ----------------------------
# 대시보드 생성
# ----------------------------
fig = make_subplots(
    rows=2,
    cols=1,
    subplot_titles=(
        "📊 항공사별 운항 횟수",
        "⏱ 항공사별 평균 지연시간"
    )
)

for trace in fig1.data:
    fig.add_trace(trace, row=1, col=1)

for trace in fig2.data:
    fig.add_trace(trace, row=2, col=1)

fig.update_layout(
    title={
        "text": "✈️ 항공편 데이터 분석 대시보드",
        "x": 0.5,
        "font": {"size": 30}
    },
    template="plotly_dark",
    height=850,
    showlegend=False,
    font=dict(
        family="Malgun Gothic",
        size=15
    ),
    paper_bgcolor="#1f2937",
    plot_bgcolor="#111827",
    margin=dict(t=100, b=50)
)

fig.write_html("graph.html")

print("시각화 완료! graph.html 생성")
