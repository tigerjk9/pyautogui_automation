import pyautogui
import time
import pyperclip
import sys
from pathlib import Path

try:
    import PIL  # 스크린샷을 저장할 때 쓰는 Pillow 모듈입니다.
except ImportError:
    print("스크린샷 저장에 필요한 Pillow 가 설치되어 있지 않습니다.")
    print("pip install -r requirements.txt (또는 pip install pillow) 로 설치한 뒤 다시 실행해 주세요.")
    sys.exit(1)

날씨 = ["서울 날씨","시흥 날씨","청주 날씨","부산 날씨","강원도 날씨", "대전 날씨"]

addr_x = 1204  # 브라우저 주소창 좌표 (작성자 화면 1920x1080 기준)
addr_y = 83
start_x = 982   # 스크린샷의 시작 좌표와 종료 좌표
start_y = 145
end_x = 1878
end_y = 1004

로딩_대기 = 2  # 페이지가 뜰 때까지 기다리는 시간(초). 인터넷이 느리면 3~5초로 늘려 주세요.
붙여넣기키 = "command" if sys.platform == "darwin" else "ctrl"  # 맥은 command+v, 윈도우·리눅스는 ctrl+v
결과폴더 = Path(__file__).resolve().parent / "결과"  # 이 파일이 있는 폴더 안의 '결과' 폴더

# 좌표가 내 화면 안에 있는지 먼저 확인합니다. 화면 밖이면 엉뚱한 곳을 클릭하거나 검은 그림이 저장됩니다.
화면_너비, 화면_높이 = pyautogui.size()
문제 = []
if not pyautogui.onScreen(addr_x, addr_y):
    문제.append(f"주소창 좌표 ({addr_x}, {addr_y})")
if not pyautogui.onScreen(start_x, start_y) or end_x > 화면_너비 or end_y > 화면_높이:
    문제.append(f"캡쳐 영역 ({start_x}, {start_y}) ~ ({end_x}, {end_y})")
if 문제:
    print(f"지금 화면 크기는 {화면_너비}x{화면_높이}인데, 다음 좌표가 화면 밖에 있습니다: " + ", ".join(문제))
    print("main10-1.py 로 내 화면에서 좌표를 다시 찾아 위의 숫자들을 바꿔 주세요.")
    sys.exit(1)

print("멈추고 싶으면 마우스를 화면 모서리(네 귀퉁이 중 한 곳)로 재빨리 옮기세요. (FailSafe)")
결과폴더.mkdir(exist_ok=True)

try:
    for 지역날씨 in 날씨:
        pyautogui.moveTo(addr_x,addr_y,1)
        time.sleep(0.2)
        pyautogui.click()
        time.sleep(0.2)
        # 주소를 write 로 한 글자씩 치면 한/영 키가 '한글'일 때 엉뚱한 글자로 바뀌므로, 클립보드로 붙여넣습니다.
        pyperclip.copy("www.naver.com")
        pyautogui.hotkey(붙여넣기키, "v")
        time.sleep(0.5)
        pyautogui.write(["enter"])
        time.sleep(로딩_대기)

        pyperclip.copy(지역날씨)
        pyautogui.hotkey(붙여넣기키, "v")
        time.sleep(0.5)
        pyautogui.write(["enter"])
        time.sleep(로딩_대기)
        저장경로 = 결과폴더 / (지역날씨 + '.png')
        img = pyautogui.screenshot(region=(start_x, start_y, end_x-start_x, end_y-start_y))
        img.save(저장경로)
        print(f"스크린샷을 저장했습니다: {저장경로}")
except pyautogui.FailSafeException:
    print("마우스가 화면 모서리로 옮겨져서 자동화를 멈췄습니다. (FailSafe)")
    sys.exit(1)
except KeyboardInterrupt:
    print("\nCtrl+C 로 자동화를 멈췄습니다.")
    sys.exit(1)
