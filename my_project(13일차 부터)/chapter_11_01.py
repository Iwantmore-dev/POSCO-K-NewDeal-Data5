import numpy as np
import os

def dp(name):
    here = os.path.dirname(os.path.abspath(__file__))
    for c in (os.path.join('data', name),
              os.path.join(here,'data',name),
              os.path.join(here,'..','data',name)):
        if os.path.exists(c):
            return c
    return os.path.join('data', name)


F = dp('11_diecasting_series.csv')

print(F,'aaa')

def col(c):
    return np.genfromtxt(F, delimiter=',', skip_header=1, usecols=c,encoding='utf-8-sig')
#utf -8-sig : BOM(Byte Order Mark) 제거 utf-8과 비교했을때 거의 차이 없음. 다만 BOM이 포함된 파일을 읽을 때 문제가 발생할 수 있음. 따라서 BOM 제거를 위해 utf-8-sig 사용


cyc = col(0)
ct = col(1)

print('데이터 크기 : ', ct.shape, ct.dtype)
print('3개의 사이클 타임', ct[:3])

