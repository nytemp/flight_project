# ✈️ Flight Data Pipeline Project

## 1. 서비스 소개

공공데이터포털 항공편 API를 이용하여 항공편 정보를 수집하고,
OCI 환경에서 데이터를 저장·가공한 뒤 웹 대시보드 형태로 제공하는 프로젝트입니다.

사용자는 항공사별 운항 횟수와 평균 지연시간을 한눈에 확인할 수 있습니다.

---

## 2. 사용 시나리오

1. 공공데이터 API에서 항공편 정보를 수집합니다.
2. 데이터를 CSV와 MySQL에 저장합니다.
3. Python으로 데이터를 가공하여 평균 지연시간을 계산합니다.
4. Plotly를 이용하여 웹 대시보드를 생성합니다.
5. 브라우저에서 graph.html을 실행하여 결과를 확인합니다.

---

## 3. 아키텍처

![시스템 아키텍처](IMG_6994.jpeg)

### 사용한 OCI 리소스

- OCI VM Instance
- Block Volume
- Oracle Linux
- MySQL
- Python
- GitHub

---

## 4. 설치 및 실행 방법

저장소 복제

```bash
git clone https://github.com/nytemp/flight_project.git
cd flight_project
