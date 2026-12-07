"""09_04 종합 통합과 응용 - 교육생 실습 시작 코드.

PPT 슬라이드 7~8에서 analyze()를 완성한 다음,
RUN_TO_STEP을 1 → 2 → 3 → 4로 바꾸며 실습을 이어가세요.
1=8장, 2=10장, 3=15장, 4=18장.
"""
from pathlib import Path
import os

os.chdir(Path(__file__).resolve().parent)
CLEAN = "data/09_ict_inspection.csv"
DIRTY = "data/09_ict_inspection_dirty.csv"
MISSING = "data/09_없는파일.csv"  # 일부러 만들지 않습니다
RUN_TO_STEP = 4


# [실습 1 / PPT 7~8장] TODO: 아래 통합 함수를 완성하세요.
def analyze(name, col_idx=2, lo=0, hi=5000):
    """{'total','valid','excluded','skipped','mean','max','min'} 반환 또는 None.

    힌트:
    - try: with open(name, encoding='utf-8') as f: rows = f.readlines()[1:]
    - except FileNotFoundError: return None
    - enumerate(rows, 2)로 실제 CSV 줄 번호 기록
    - float(line.strip().split(',')[col_idx])
    - 범위 밖은 raise ValueError(...)로 처리
    - except (ValueError, IndexError) as e: skipped.append((no, str(e)))
    - 유효값이 있을 때만 평균/최대/최소 추가
    """
    
    try:
        with open(name, 'r', encoding='utf-8') as f:
            rows = f.readlines()[1:]

    except FileNotFoundError as e:
        print('파일이 존재하지 않습니다.')
        return None

    values = []
    skipped = []

    for no, line in enumerate(rows, 2):

        try:
            value = float(line.strip().split(',')[col_idx])

            if value < lo or value > hi:
                raise ValueError('정상 범위를 벗어났습니다.')

            values.append(value)

        except (ValueError, IndexError) as e:
            skipped.append((no, str(e)))

    result = {'total': len(rows), 'valid': len(values), 'excluded': len(skipped),'skipped': skipped}

    if len(values) > 0:
        result['mean'] = sum(values) / len(values)
        result['max'] = max(values)
        result['min'] = min(values)

    return result

def main():
    print("[8장] 통합 함수 동작 확인")
    result = analyze(DIRTY)
    print("분석 결과:", result)

    if RUN_TO_STEP == 1:
        return


    # [실습 2 / PPT 9~10장] TODO: 없는 파일을 가운데 넣고 모두 처리하세요.
    print("[10장] 여러 파일 견고성 점검")
    test_files = [CLEAN, MISSING, DIRTY]
    # for name in test_files:
    #     # TODO: analyze(name)을 호출하고 None이면 안내 후 continue
    #     # TODO: 성공하면 total, valid, excluded, mean을 출력
    #     raise NotImplementedError("실습 2: 10장 여러 파일 점검 코드를 완성하세요")
    
    for name in test_files:
        result = analyze(name)
   
        if result is None:
            print('분석할 수 없는 파일:', name)
            continue

        print('파일명:', name)
        print('전체 데이터:', result['total'])
        print('유효 데이터:', result['valid'])
        print('제외 데이터:', result['excluded'])

        if 'mean' in result:
            print('평균:', result['mean'])

        print()

    if RUN_TO_STEP == 2:
        return

    # # [로그 예제 / PPT 15장] TODO: skipped를 txt 파일로 저장하세요.
    # print("[15장] 제외 사유 기록")
    # # TODO: result = analyze(DIRTY)
    # # TODO: skipped = result['skipped'] if result is not None else []
    # # TODO: with open('09_error_log.txt', 'w', encoding='utf-8') as f:
    # #          for no, reason in skipped: f.write(f'{no}행 제외 — {reason}\n')
    # raise NotImplementedError("로그 예제: 15장 코드로 09_error_log.txt를 만드세요")
    # if RUN_TO_STEP == 3:
    #     return
 # [로그 예제] 제외 사유 기록
    print("[15장] 제외 사유 기록")

    result = analyze(DIRTY)

    if result is not None:
        skipped = result['skipped']
    else:
        skipped = []

    with open('09_error_log.txt', 'w', encoding='utf-8') as f:
        for no, reason in skipped:
            f.write(f'{no}행 제외 — {reason}\n')

    if RUN_TO_STEP == 3:
        return

#     # [실습 3 / PPT 17~18장] TODO: 열 번호와 범위만 바꿔 두 통계를 비교하세요.
#     print("[18장] 기준값 분석")
#     # TODO: a = analyze(DIRTY)
#     # TODO: b = analyze(DIRTY, col_idx=3, lo=0, hi=12000)
#     # TODO: 측정값과 기준값 total/valid/mean 비교 출력
#     raise NotImplementedError("실습 3: 18장 기준값 분석 코드를 완성하세요")
        # [실습 3 / PPT 17~18장] 기준값 분석
    print("[18장] 기준값 분석")

    a = analyze(DIRTY)
    b = analyze(DIRTY, col_idx=3, lo=0, hi=12000)

    print('측정값 분석 결과')
    print('전체 데이터:', a['total'])
    print('유효 데이터:', a['valid'])
    print('제외 데이터:', a['excluded'])
    print('평균:', a['mean'])

    print()

    print('기준값 분석 결과')
    print('전체 데이터:', b['total'])
    print('유효 데이터:', b['valid'])
    print('제외 데이터:', b['excluded'])
    print('평균:', b['mean'])


if __name__ == "__main__":
    main()
