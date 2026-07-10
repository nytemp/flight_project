import pandas as pd
import mysql.connector

conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Adlrjsahfmwl3801",
    database="flightdb"
)

query = "SELECT * FROM flight_info"

df = pd.read_sql(query, conn)

# 시간을 4자리 문자열로 맞춤
df["std"] = df["std"].astype(str).str.zfill(4)
df["etd"] = df["etd"].astype(str).str.zfill(4)

# 분 단위로 변환
df["std_min"] = df["std"].str[:2].astype(int) * 60 + df["std"].str[2:].astype(int)
df["etd_min"] = df["etd"].str[:2].astype(int) * 60 + df["etd"].str[2:].astype(int)

# 예상 지연시간 계산
df["delay"] = df["etd_min"] - df["std_min"]

# 임시 컬럼 삭제
df.drop(["std_min", "etd_min"], axis=1, inplace=True)

df.to_csv("flight_info.csv", index=False, encoding="utf-8-sig")

print("CSV 저장 완료!")

conn.close()
