"""
최초 1회 실행용 스크립트.

이 스크립트는 아이디/비밀번호를 절대 입력하지 않습니다.
브라우저 창이 열리면 사용자가 직접 네이버에 로그인하세요 (2단계 인증 포함).
로그인이 완료되면 크롬 프로필 폴더(naver_profile)에 로그인 상태가 남고,
이후 publisher.py 는 같은 프로필로 브라우저를 열어 재로그인 없이 동작합니다.

예전에는 쿠키만 naver_session.json 으로 저장했는데, 네이버가 그 상태를
오래 인정해 주지 않아 엿새 만에 만료되는 일이 있었습니다. 프로필을 통째로
유지하면 실제 크롬에 로그인해 둔 것과 같아 훨씬 오래갑니다.
(naver_session.json 도 같이 써 둡니다. inspect_*.py 같은 예전 도구가
그 파일을 쓰기 때문입니다.)
"""

import traceback
from pathlib import Path

from playwright.sync_api import sync_playwright

SESSION_FILE = "naver_session.json"
PROFILE_DIR = "naver_profile"
ERROR_LOG = "login_error.txt"


def main():
    with sync_playwright() as p:
        # publisher.py 와 같은 프로필 폴더를 쓴다. 폴더가 없으면 새로 만든다.
        context = p.chromium.launch_persistent_context(
            user_data_dir=PROFILE_DIR,
            headless=False,
        )
        page = context.pages[0] if context.pages else context.new_page()
        page.goto("https://nid.naver.com/nidlogin.login")

        print("=" * 60)
        print("브라우저 창에서 직접 네이버 아이디로 로그인해주세요.")
        print()
        print("  ★ 로그인 화면의 '로그인 상태 유지'를 꼭 체크하세요. ★")
        print("    체크하지 않으면 네이버가 만료일 없는 쿠키를 주어")
        print("    며칠 만에 로그인이 풀립니다. 무인 실행이 실패하는")
        print("    가장 흔한 원인입니다.")
        print()
        print("(2단계 인증/캡차가 뜨면 화면 안내에 따라 직접 처리)")
        print("로그인 완료 후 이 터미널로 돌아와 Enter를 누르면")
        print(f"로그인 상태가 {PROFILE_DIR} 폴더에 저장됩니다.")
        print("=" * 60)
        input("로그인을 마쳤으면 Enter >> ")

        try:
            # 페이지 이동 없이 현재 컨텍스트의 쿠키만 확인 (이동 시 로그인 리다이렉트와
            # 충돌해 오류가 나는 문제를 피하기 위함)
            print(f"현재 페이지 주소: {page.url}")
            cookies = context.cookies()
            has_session_cookie = any(c["name"] == "NID_SES" for c in cookies)

            if not has_session_cookie:
                print("로그인 세션이 확인되지 않았습니다.")
                print("브라우저 창이 아직 로그인 화면/인증 화면에 머물러 있지 않은지 확인 후")
                print("완전히 로그인된 상태(네이버 메인이나 내 블로그 화면)에서 다시 실행해주세요.")
                return

            # 예전 도구들과의 호환용. 프로필 방식에서는 없어도 동작한다.
            context.storage_state(path=SESSION_FILE)
            print(f"로그인 완료. 프로필 저장: {Path(PROFILE_DIR).resolve()}")
            print("이제 run_*.py 나 자동실행.bat 을 그대로 쓰시면 됩니다.")
        except Exception:
            with open(ERROR_LOG, "w", encoding="utf-8") as f:
                f.write(traceback.format_exc())
            print(f"오류가 발생했습니다. 자세한 내용은 {ERROR_LOG} 파일에 저장했습니다.")
        finally:
            # 프로필 방식에서는 context 를 닫아야 로그인 상태가 디스크에 온전히 기록된다.
            context.close()


if __name__ == "__main__":
    main()
