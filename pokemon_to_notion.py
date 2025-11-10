import requests
import json
import os
from datetime import datetime
from dotenv import load_dotenv

# 환경 변수 로드
load_dotenv()

def get_pikachu_info():
    """포켓몬 API에서 피카츄 정보를 가져옵니다."""
    url = "https://pokeapi.co/api/v2/pokemon/pikachu"

    try:
        response = requests.get(url)
        response.raise_for_status()
        data = response.json()

        # 피카츄 정보 추출
        pikachu_info = {
            "name": data["name"].capitalize(),
            "id": data["id"],
            "height": data["height"] / 10,  # 데시미터를 미터로 변환
            "weight": data["weight"] / 10,  # 헥토그램을 킬로그램으로 변환
            "types": [t["type"]["name"] for t in data["types"]],
            "abilities": [a["ability"]["name"] for a in data["abilities"]],
            "stats": {stat["stat"]["name"]: stat["base_stat"] for stat in data["stats"]},
            "sprite_front": data["sprites"]["front_default"],
            "sprite_back": data["sprites"]["back_default"],
            "official_artwork": data["sprites"]["other"]["official-artwork"]["front_default"]
        }

        print("✓ 피카츄 정보를 성공적으로 가져왔습니다!")
        print(f"\n이름: {pikachu_info['name']}")
        print(f"도감 번호: #{pikachu_info['id']}")
        print(f"키: {pikachu_info['height']}m")
        print(f"몸무게: {pikachu_info['weight']}kg")
        print(f"타입: {', '.join(pikachu_info['types'])}")
        print(f"특성: {', '.join(pikachu_info['abilities'])}")
        print(f"\n능력치:")
        for stat_name, stat_value in pikachu_info['stats'].items():
            print(f"  - {stat_name}: {stat_value}")

        return pikachu_info

    except requests.exceptions.RequestException as e:
        print(f"❌ API 요청 오류: {e}")
        return None

def create_notion_dashboard(pikachu_info, notion_token, page_id):
    """노션 페이지에 피카츄 대시보드를 생성합니다."""

    if not pikachu_info:
        print("❌ 피카츄 정보가 없습니다.")
        return False

    headers = {
        "Authorization": f"Bearer {notion_token}",
        "Content-Type": "application/json",
        "Notion-Version": "2022-06-28"
    }

    # 노션 페이지에 블록 추가
    blocks = [
        # 제목
        {
            "object": "block",
            "type": "heading_1",
            "heading_1": {
                "rich_text": [{"type": "text", "text": {"content": f"⚡ {pikachu_info['name']} 대시보드"}}]
            }
        },
        # 이미지
        {
            "object": "block",
            "type": "image",
            "image": {
                "type": "external",
                "external": {"url": pikachu_info['official_artwork']}
            }
        },
        # 기본 정보 섹션
        {
            "object": "block",
            "type": "heading_2",
            "heading_2": {
                "rich_text": [{"type": "text", "text": {"content": "📊 기본 정보"}}]
            }
        },
        {
            "object": "block",
            "type": "bulleted_list_item",
            "bulleted_list_item": {
                "rich_text": [{"type": "text", "text": {"content": f"도감 번호: #{pikachu_info['id']}"}}]
            }
        },
        {
            "object": "block",
            "type": "bulleted_list_item",
            "bulleted_list_item": {
                "rich_text": [{"type": "text", "text": {"content": f"키: {pikachu_info['height']}m"}}]
            }
        },
        {
            "object": "block",
            "type": "bulleted_list_item",
            "bulleted_list_item": {
                "rich_text": [{"type": "text", "text": {"content": f"몸무게: {pikachu_info['weight']}kg"}}]
            }
        },
        {
            "object": "block",
            "type": "bulleted_list_item",
            "bulleted_list_item": {
                "rich_text": [{"type": "text", "text": {"content": f"타입: {', '.join(pikachu_info['types'])}"}}]
            }
        },
        {
            "object": "block",
            "type": "bulleted_list_item",
            "bulleted_list_item": {
                "rich_text": [{"type": "text", "text": {"content": f"특성: {', '.join(pikachu_info['abilities'])}"}}]
            }
        },
        # 능력치 섹션
        {
            "object": "block",
            "type": "heading_2",
            "heading_2": {
                "rich_text": [{"type": "text", "text": {"content": "💪 능력치"}}]
            }
        }
    ]

    # 능력치 추가
    for stat_name, stat_value in pikachu_info['stats'].items():
        blocks.append({
            "object": "block",
            "type": "bulleted_list_item",
            "bulleted_list_item": {
                "rich_text": [{"type": "text", "text": {"content": f"{stat_name}: {stat_value}"}}]
            }
        })

    # 생성 시간 추가
    blocks.append({
        "object": "block",
        "type": "divider",
        "divider": {}
    })
    blocks.append({
        "object": "block",
        "type": "paragraph",
        "paragraph": {
            "rich_text": [{
                "type": "text",
                "text": {
                    "content": f"생성 시간: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}"
                },
                "annotations": {"italic": True, "color": "gray"}
            }]
        }
    })

    try:
        url = f"https://api.notion.com/v1/blocks/{page_id}/children"
        response = requests.patch(url, headers=headers, json={"children": blocks})
        response.raise_for_status()

        print("\n✓ 노션 대시보드가 성공적으로 생성되었습니다!")
        return True

    except requests.exceptions.RequestException as e:
        print(f"\n❌ 노션 API 오류: {e}")
        if hasattr(e.response, 'text'):
            print(f"응답 내용: {e.response.text}")
        return False

def main():
    """메인 함수"""
    print("=" * 60)
    print("🎮 포켓몬 정보를 노션 대시보드로 변환")
    print("=" * 60)

    # 1. 피카츄 정보 가져오기
    print("\n[1단계] 포켓몬 API에서 피카츄 정보 가져오기...")
    pikachu_info = get_pikachu_info()

    if not pikachu_info:
        print("\n프로그램을 종료합니다.")
        return

    # 2. 노션 연결 정보 입력
    print("\n" + "=" * 60)
    print("[2단계] 노션 연결 정보 확인")
    print("=" * 60)

    # 환경 변수에서 먼저 시도
    notion_token = os.getenv('NOTION_API_TOKEN')
    page_id = os.getenv('NOTION_PAGE_ID')

    if notion_token and page_id:
        print("\n✓ 환경 변수에서 노션 연결 정보를 찾았습니다.")
    else:
        print("\n노션 API 토큰과 페이지 ID가 필요합니다.")
        print("- API 토큰: https://www.notion.so/my-integrations 에서 생성")
        print("- 페이지 ID: 노션 페이지 URL의 마지막 부분 (32자리 문자열)")
        print("  예: https://notion.so/My-Page-[페이지ID]")
        print("\n.env 파일을 생성하거나 아래에 직접 입력하세요:")

        if not notion_token:
            notion_token = input("\n노션 API 토큰을 입력하세요: ").strip()
        if not page_id:
            page_id = input("노션 페이지 ID를 입력하세요: ").strip()

    if not notion_token or not page_id:
        print("\n❌ 노션 연결 정보가 입력되지 않았습니다.")
        print("\n.env 파일을 생성하려면 .env.example을 참고하세요:")
        print("  cp .env.example .env")
        print("  그런 다음 .env 파일을 편집하여 정보를 입력하세요.")
        return

    # 3. 노션 대시보드 생성
    print("\n" + "=" * 60)
    print("[3단계] 노션 대시보드 생성")
    print("=" * 60)

    success = create_notion_dashboard(pikachu_info, notion_token, page_id)

    if success:
        print("\n" + "=" * 60)
        print("✨ 모든 작업이 완료되었습니다!")
        print("=" * 60)
    else:
        print("\n" + "=" * 60)
        print("⚠️ 일부 작업이 실패했습니다.")
        print("=" * 60)

if __name__ == "__main__":
    main()
