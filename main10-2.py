import pyautogui
import time
import pyperclip
import sys

search_x = 1286  # 네이버 검색창 좌표 (작성자 화면 1920x1080 기준, main10-1.py 로 찾은 값)
search_y = 266
붙여넣기키 = "command" if sys.platform == "darwin" else "ctrl"  # 맥은 command+v, 윈도우·리눅스는 ctrl+v

# 좌표가 내 화면 안에 있는지 먼저 확인합니다. 화면 밖이면 엉뚱한 곳을 클릭하게 됩니다.
화면_너비, 화면_높이 = pyautogui.size()
if not pyautogui.onScreen(search_x, search_y):
    print(f"지금 화면 크기는 {화면_너비}x{화면_높이}인데, 검색창 좌표 ({search_x}, {search_y})는 화면 밖에 있습니다.")
    print("main10-1.py 로 내 화면에서 검색창 좌표를 다시 찾아 search_x, search_y 값을 바꿔 주세요.")
    sys.exit(1)

print("멈추고 싶으면 마우스를 화면 모서리(네 귀퉁이 중 한 곳)로 재빨리 옮기세요. (FailSafe)")

try:
    pyautogui.moveTo(search_x, search_y, 0.2) # 네이버 검색창의 좌표로 0.2초 동안 이동
    pyautogui.click()  # 마우스 클릭
    time.sleep(0.5)  # 0.5초 기다리기

    pyperclip.copy("서울 날씨") # 클립보드에 서울날씨를 저장
    pyautogui.hotkey(붙여넣기키, "v")  # 클립보드에 저장된 내용을 붙여넣기
    time.sleep(0.5)

    pyautogui.write(["enter"])
    time.sleep(1)
except pyautogui.FailSafeException:
    print("마우스가 화면 모서리로 옮겨져서 자동화를 멈췄습니다. (FailSafe)")
    sys.exit(1)
except KeyboardInterrupt:
    print("\nCtrl+C 로 자동화를 멈췄습니다.")
    sys.exit(1)
