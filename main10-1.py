import pyautogui
import time

# 마우스 좌표 찾기 도우미
# 마우스를 검색창, 주소창, 캡쳐할 영역의 모서리 같은 곳에 올려 두면 그 자리의 좌표가 출력됩니다.
# 여기서 찾은 숫자를 main10-2.py ~ main10-4.py 의 좌표 값에 넣어서 사용합니다.

화면_너비, 화면_높이 = pyautogui.size()
print("마우스 좌표 찾기를 시작합니다. 마우스를 원하는 곳에 올려 보세요.")
print(f"지금 화면 크기: {화면_너비}x{화면_높이}")
print("끝내려면 Ctrl+C 를 누르세요.")

이전_위치 = None
try:
    while True:
        위치 = pyautogui.position()
        if 위치 != 이전_위치:  # 마우스가 움직였을 때만 출력
            print(f"마우스 위치: x={위치.x}, y={위치.y}")
            이전_위치 = 위치
        time.sleep(0.1)
except KeyboardInterrupt:
    print("\n좌표 찾기를 마칩니다.")
