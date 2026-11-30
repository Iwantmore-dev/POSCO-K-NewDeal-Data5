class person():
    def __init__(self,name):
        self.name = name

    def greet(self):
        return f"Hello, {self.name}"
    def __str__(self):
        return f"str:{self.name}"

def hi():
    print('여기는 hi 함수입니다.')

hello = '안녕하세요 hello!!!'