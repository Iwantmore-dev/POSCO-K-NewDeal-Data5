import csv
import os

FILE = "../../hello/09_ict_inspection_dirty.csv"
REPORT = "09_report.txt"

# ── ① 읽기  파일이 없어도 멈추지 않게
def read_csv(name):
    try:
        with open(name, encoding="utf-8") as f:
            reader = csv.reader(f)
            header = next(reader)
            rows = list(reader)
        return header, rows
    except FileNotFoundError:
        print("파일 없음:", name)
        return [], []

# ── ② 부품별 분류  처음 보는 부품이면 빈 리스트 먼저
def group_by_part(rows):
   by_part={}
   for row in rows:
      try:
         p=row[1]  
         
      except IndexError as e:
         continue
      by_part.setdefault(p,[]).append(row)        
    
   return by_part   

# ── ③ 통계 함수  값이 없으면 None
#최소값, 최대값, 평균, 갯수
def calc_stats(rows, idx):
    values=[]

    for row in rows:
        try:
            values.append(float(row[idx]))  # 각줄의 2번째 

        except (ValueError, IndexError) as e:
           continue 

    if not values:
        return None

    return {'count':len(values), 'mean': round(sum(values)/len(values),2)
            , 'max': max(values), 'min': min(values)
            }

# ── ④ 불량 방어  정상 범위 밖이면 raise
def check_range(v, lo=0.0, hi=5000.0):
   if v < lo or v > hi:
       raise ValueError('범위 밖')
   return v 

def collect_valid(rows, idx=2, lo=0.0, hi=5000.0):
    valid = []
    for row in rows:
        try:
            check_range(float(row[idx]), lo, hi) 
            valid.append(row)
        except (ValueError, IndexError) as e:
            print(e)
            continue  
    return valid
# ── ⑤ 리포트 저장
def save_report(name, stat):
    lines=['===== 리포트 ========',
           f'측정값 평균:{stat["mean"]}',
           f'유효{stat['count']} 건, 최고:{stat["max"]}, 최소:{stat["min"]}'
           ]

    with open(name, 'w', encoding='utf-8') as fw:
      fw.write("\n".join(lines))

# ── ⑥ 통계 검증  부품별 개수 합 == 전체 유효 개수
def verify(by_part, valid):
    check_sum=0
    for p in sorted(by_part):
       s= calc_stats(by_part[p],2)
       if s:
            check_sum+=s['count'] 
    return check_sum== len(valid)

# ── 파이프라인 실행 (정답)
header, rows = read_csv(FILE)               # ①
by_part = group_by_part(rows)               # ②
#print(by_part)
stat = calc_stats(rows, 2)                  # ③ 측정값(2열) 통계
#print(stat)
valid = collect_valid(rows, 2)              # ④
#print(valid)
save_report(REPORT, stat)                   # ⑤
ok = verify(group_by_part(valid), valid)    # ⑥
print("열:", header)
print("부품:", sorted(by_part))
print("측정값 통계:", stat)
print("유효 행:", len(valid), "/ 전체:", len(rows))
print("검증 통과:", ok)

if os.path.exists(REPORT):
    os.remove(REPORT)
