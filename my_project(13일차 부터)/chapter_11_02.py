#10_mct_tool.csv파일을 읽어서 _Peek 파일에 저장하도록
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


F = dp('10_mct_tool.csv')

def col():
    return np.genfromtxt(F, delimiter=',', skip_header=1,encoding='utf-8-sig')


a = col()
print(a, a.dtype, a.shape)
#지금 40행 6열의 어레이다.
#위의 소스코드는 외부에서 파일을 읽어서 여는과정을 보여주고 있으므로 숙지해야한다.

print('--------------------')

x = np.array([2.0, np.nan, 4.0,np.nan])
#nan 값이 몇개인지
print('nan 값의 개수:', np.count_nonzero(np.isnan(x)))
#만약 .count_nonzero를 사용하기 싫다면 np.isnan(x).sum()을 사용해도 된다.
print('nan 값의 개수:', np.isnan(x).sum())

#nan값이 있을때도 평균을 계산할때
print('nan 값이 있는 경우의 평균:', np.nanmean(x))