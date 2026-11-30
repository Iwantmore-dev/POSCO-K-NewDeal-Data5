import hello
from hello import person
def user_prt():
    print('user-prt 함수입니다.')

if __name__=='__main__':
    print('hello world')
    user_prt()
    hello.hi() #import 하지 않은 경우 name hi가 정의 되지 않았다고 함.
    #다른 파일에서 만든 함수나 내용을 사용 할 수 가 없음.
    # p1 = hello.person('aa')
    #위 내용은 메인 화면을 만들어줌.
    print(hello.hello)
    p2 = person('홍길동')
    print(p2)
    #hello.을 매번 쓰고 싶지 않다면 from hello import person을 해주어야함.


