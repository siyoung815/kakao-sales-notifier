import requests

# ==============================================================================
# 🔑 [카카오 토큰 갱신용 링크] 
# 토큰이 만료(6시간)되었을 때 아래 주소를 복사해서 크롬(인터넷 시크릿 창) 주소창에 넣고 엔터 치세요!
#
# 👉 https://kauth.kakao.com/oauth/authorize?response_type=code&client_id=6e8a17276764092d92764438f325df04&redirect_uri=https://example.com
# ==============================================================================

# ⚠️ [보안 주의] 깃허브 업로드 시에는 실제 API 키를 "YOUR_REST_API_KEY"로 변경해 주세요.
REST_API_KEY = "YOUR_REST_API_KEY"
REDIRECT_URI = "https://example.com"

# ⚠️ [복구 완료] 지워졌던 변수 한 줄을 다시 안전하게 채워 넣었습니다!
# 크롬 시크릿 창에서 로그인하고 얻은 주소를 이 따옴표 사이에 붙여넣으면 돼!
changed_url = "https://example.com/?code=YOUR_AUTHORIZATION_CODE"

try:
    # 주소창에서 일회용 인가 코드(code=) 값만 정밀하게 추출
    if "code=" in changed_url:
        parsed_code = changed_url.split("code=")[1].split("&")[0].strip()
    else:
        parsed_code = changed_url.strip()
        
    token_url = "https://kauth.kakao.com/oauth/token"
    headers = {"Content-type": "application/x-www-form-urlencoded;charset=utf-8"}
    
    data = {
        "grant_type": "authorization_code",
        "client_id": REST_API_KEY,
        "redirect_uri": REDIRECT_URI,
        "code": parsed_code
    }
    
    # 보안 안전장치
    if "YOUR_" in REST_API_KEY:
        print("\n⚠️ [경고] REST_API_KEY를 실제 카카오 디벨로퍼스 값으로 입력한 뒤 실행해 주세요!")
    else:
        response = requests.post(token_url, headers=headers, data=data)
        res_json = response.json()
        
        print("\n" + "=" * 60)
        if "access_token" in res_json:
            print("🎉 [대성공] 드디어 진짜 카카오 토큰이 발급되었습니다!")
            print("=" * 60)
            print("아래 토큰을 복사해서 매출 알림 프로그램(main.py)에 넣으면 끝이야 !!!")
            print("-" * 60)
            print(res_json["access_token"])
        else:
            print("❌ 카카오 서버가 토큰 발급을 거절했습니다.")
            print("정확한 에러 원인:", res_json)
        print("=" * 60 + "\n")

except Exception as e:
    print(f"\n❌ 오류 발생: {e}")