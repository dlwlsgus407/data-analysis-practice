#직각 삼각형 모양으로 별을 출력하는 프로그램.
#재귀함수를 사용하여 테스트 케이스 결과와 같은 출력이 나오도록 코드 작성 후 실행

def star_print(num):
    #재귀함수 종료 조건
    if num==1:
        return print("*")
    
    else:
        star_print(num-1)
        return print("*"*num)

#test_case
star_print(3)
print()
star_print(4)
print()
star_print(7)