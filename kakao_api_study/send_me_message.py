import json
import requests

# ⚠️ [보안 주의] 깃허브에 올릴 때는 실제 토큰 값을 비우고 "YOUR_ACCESS_TOKEN" 상태로 올리세요!
# 로컬에서 테스트할 때는 본인의 진짜 활성화된 엑세스 토큰을 여기에 붙여넣어 실행하면 됩니다.
ACCESS_TOKEN = "YOUR_ACCESS_TOKEN"

# 보낼 메시지 본문 설정
message_text = "🔔 [매출 알림 시스템 테스트]\n\n카카오톡 메시지 전송에 성공했습니다! 대박 축하해! 🎉"

# 카카오톡 전송 API 주소 및 헤더 설정
send_url = "https://kapi.kakao.com/v2/api/talk/memo/default/send"
headers = {
    "Authorization": f"Bearer {ACCESS_TOKEN}",
    "Content-Type": "application/x-www-form-urlencoded"
}

# 카카오 템플릿 형식 데이터 조립
template_object = {
    "object_type": "text",
    "text": message_text,
    "link": {
        "web_url": "https://example.com",
        "mobile_web_url": "https://example.com"
    },
    "button_title": "확인하기"
}

data = {
    "template_object": json.dumps(template_object)
}

# 카카오 서버로 메시지 발송 요청
try:
    if ACCESS_TOKEN == "YOUR_ACCESS_TOKEN" or not ACCESS_TOKEN:
        print("\n⚠️ [경고] ACCESS_TOKEN이 설정되지 않았습니다. 실제 발급받은 토큰을 입력하고 실행해 주세요!")
    else:
        response = requests.post(send_url, headers=headers, data=data)
        
        print("\n" + "=" * 60)
        if response.status_code == 200:
            print("🚀 [전송 성공!] 지금 본인의 핸드폰 카톡을 확인해보세요!")
            print("='매출 알림이' 앱 이름으로 메시지가 도착해 있을거에요.")
        else:
            print("❌ 전송 실패...")
            print("에러 코드:", response.status_code)
            print("상세 원인:", response.text)
        print("=" * 60 + "\n")

except Exception as e:
    print(f"\n❌ 오류 발생: {e}")