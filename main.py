import datetime
import json
import os
import requests

# ⚠️ [보안 주의] 깃허브에 올릴 때는 실제 토큰 값을 여기에 절대 직접 적지 마세요!
# 테스트할 때는 발급받은 진짜 토큰 문자열을 대입하여 실행하고, 
# 최종 깃 커밋 전에는 아래처럼 "YOUR_ACCESS_TOKEN" 상태로 되돌려놓고 올려야 안전합니다.
CUSTOM_TOKEN = "YOUR_ACCESS_TOKEN"

class StoreAlertSystem:

    def __init__(self, owner_name, store_name, phone_number):
        self.owner_name = owner_name
        self.store_name = store_name
        self.phone_number = phone_number
        self.raw_data = 0

    def set_today_revenue(self, amount):
        self.raw_data += amount

    def generate_message(self):
        current_time = datetime.datetime.now()
        formatted_time = current_time.strftime("%Y년 %m월 %d일 %H시 %M분")
        message = f"""
= [ {self.store_name} 매출 보고 ] =
▶ 일자 및 시각: {formatted_time}
▶ 대표님: {self.owner_name}님
▶ 연락처: {self.phone_number}

오늘 하루도 고생 많으셨습니다! 😊
금일 정산된 매출 내역을 안내해 드립니다.

💰 총 매출액: {self.raw_data:,}원
======================
"""
        return message.strip()

    def send_kakao_alert(self, text_content):
        # ⚠️ 토큰이 기본값 상태라면 전송을 시도하지 않고 경고를 띄웁니다.
        if CUSTOM_TOKEN == "YOUR_ACCESS_TOKEN" or not CUSTOM_TOKEN:
            print("\n⚠️ [경고] CUSTOM_TOKEN이 설정되지 않았습니다. 실제 발급받은 토큰을 입력하고 테스트해 주세요!")
            return

        url = "https://kapi.kakao.com/v2/api/talk/memo/default/send"

        headers = {
            "Authorization": f"Bearer {CUSTOM_TOKEN}",
            "Content-Type": "application/x-www-form-urlencoded",
        }

        template_object = {
            "object_type": "text",
            "text": text_content,
            "link": {
                "web_url": "https://example.com",
                "mobile_web_url": "https://example.com",
            },
        }

        payload = {"template_object": json.dumps(template_object)}

        try:
            response = requests.post(url, headers=headers, data=payload)
            print(f"\n📢 카카오 서버 응답 코드: {response.status_code}")
            if response.status_code == 200:
                print("🚀 사장님 카톡으로 오늘 최종 매출 보고서가 성공적으로 전송되었습니다!")
            else:
                print("❌ 매출 보고서 전송 실패...")
                print(f"상세 답변: {response.text}")
        except Exception as e:
            print(f"\n❌ 전송 중 시스템 오류 발생: {e}")


if __name__ == "__main__":
    print("--- [B2B SaaS 서비스 시작] 대표님 정보를 입력하세요 ---")
    name_input = input("1. 대표님 성함: ")
    store_input = input("2. 기업 이름: ")
    phone_input = input("3. 알림을 받으실 전화번호: ")

    alert_app = StoreAlertSystem(
        owner_name=name_input, store_name=store_input, phone_number=phone_input
    )

    while True:
        print("\n[메뉴] 1: 매출 등록 | 2: 퇴근 정산 및 종료")
        menu = input("원하는 작업 번호를 입력하세요: ")

        if menu == "1":
            raw_input = input("4. 매출액(콤마 기입): ")
            clean_input = raw_input.replace(",", "")
            try:
                revenue_input = int(clean_input)
                alert_app.set_today_revenue(revenue_input)
                print("💰 정상 등록되었습니다.")
            except ValueError:
                print("❌ 오타가 감지되었습니다! 숫자와 콤마만 입력해 주세요.")

        elif menu == "2":
            print("📢 퇴근 마감을 시작합니다.")
            break

    # 정산 메시지 생성 및 텍스트 파일 저장
    report_text = alert_app.generate_message()

    try:
        with open("report.txt", "w", encoding="utf-8") as f:
            f.write(report_text)
        print("\n성공적으로 입력하신 대표님 정보와 매출 파일(report.txt)이 저장되었습니다!")
    except Exception as e:
        print(f"\n❌ 파일 저장 중 오류 발생: {e}")
        
    # 카카오톡으로 최종 매출 정산 보고서 전송
    alert_app.send_kakao_alert(report_text)