user_settings={}
#help=사용 가능한 플래그 목록을 출력
#verbose=동작 로그를 상세히 출력
#dry_run=실제로 변경하지 않고 시뮬레이션만 수행
#reset=모든 설정을 기본값으로 초기화
#user = 사용자 이름을 저장 user_settings라는 전역 딕셔너리에 저장

def run_command(**command):
    if 'help' in command:
        print("사용 가능한 플래그 목록:")
        print("- help: 사용 가능한 플래그 목록을 출력")
        print("- verbose: 동작 로그를 상세히 출력")
        print("- dry_run: 실제로 변경하지 않고 시뮬레이션만 수행")
        print("- reset: 모든 설정을 기본값으로 초기화")
        print("- user: 사용자 이름을 저장")
    if 'verbose' in command:
        print("동작 로그를 상세히 출력합니다.")
    if 'dry_run' in command:
        print("실제로 변경하지 않고 시뮬레이션만 수행합니다.")
    if 'reset' in command:
        global user_settings
        user_settings = {}
        print("모든 설정이 기본값으로 초기화되었습니다.")
    if 'user' in command:
        user_settings['name'] = command['user']
        print(f"사용자 이름이 '{command['user']}'로 저장되었습니다.")
    else:
        print("! 알 수 없는 플래그: [debug]")
print("case1:"); run_command(help=True)
print("case2:"); run_command(user="kim", verbose=True)
print("case3:"); run_command(test=True,abc=123)
