import requests
import xmltodict
import mysql.connector

# -------------------------------
# 공공데이터 API
# -------------------------------
url = "https://apis.data.go.kr/B551178/flight-search/info"

params = {
    "serviceKey": "632127b6be2fa8fbb23ceec7c30de47900dc22a93ef72de6f81adc99b9b77d24",
    "schLineType": "D",
    "schIOType": "O",
    "schAirCode": "GMP"
}

response = requests.get(url, params=params)

data = xmltodict.parse(response.text)
body = data["response"]["body"]

if int(body["totalCount"]) == 0:
    print("조회된 항공편이 없습니다.")
    exit()

items = body["items"]["item"]

# -------------------------------
# MySQL 연결
# -------------------------------
conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Adlrjsahfmwl3801",
    database="flightdb"
)

cursor = conn.cursor()

items = data["response"]["body"]["items"]["item"]

# item이 하나만 와도 리스트처럼 처리
if isinstance(items, dict):
    items = [items]

for item in items:

    sql = """
    INSERT INTO flight_info
    (
        airFln,
        airlineKorean,
        airlineEnglish,
        boardingKor,
        boardingEng,
        arrivedKor,
        arrivedEng,
        std,
        etd,
        gate,
        airport,
        city,
        line,
        io,
        rmkKor,
        rmkEng
    )
    VALUES
    (%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)
    """

    values = (
        item.get("airFln"),
        item.get("airlineKorean"),
        item.get("airlineEnglish"),
        item.get("boardingKor"),
        item.get("boardingEng"),
        item.get("arrivedKor"),
        item.get("arrivedEng"),
        item.get("std"),
        item.get("etd"),
        item.get("gate"),
        item.get("airport"),
        item.get("city"),
        item.get("line"),
        item.get("io"),
        item.get("rmkKor"),
        item.get("rmkEng")
    )

    cursor.execute(sql, values)

conn.commit()

print(cursor.rowcount, "개의 데이터 저장 완료!")

cursor.close()
conn.close()
