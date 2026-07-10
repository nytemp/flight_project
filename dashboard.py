import os

print("="*40)
print("공항 항공편 데이터 파이프라인")
print("="*40)

print("\n1. API 데이터 수집")
os.system("python3 test_api.py")

print("\n2. CSV 생성")
os.system("python3 csv_save.py")

print("\n3. 그래프 생성")
os.system("python3 graph.py")

print("\n완료!")
print("graph.html을 열어 확인하세요.")
