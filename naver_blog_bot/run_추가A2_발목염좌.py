# -*- coding: utf-8 -*-
"""
[원고] 발목염좌, 발목 삐었을 때 붓고 디딜 때마다 아프다면 | 부천 발목염좌 한의원

첫 줄(# ...)이 실제 제목이라 그대로 쓴다.

내부 링크는 치료 기간 FAQ 한 곳이다 — 파서가 링크 카드로 변환한다.
초안에서는 그 URL이 문장 끝에 붙어 있어 링크 카드가 되지 않았고,
원고에서 줄 전체가 "(https://...)"가 되도록 분리했다.

[권장 사진] 지시대로 총 5장이다.

사진 설명칸은 IMAGE_ANCHORS의 세 번째 값으로 자동 입력된다(자리표시 사진
안에도 같은 문구가 적혀 있다).

사용법: python "run_추가A2_발목염좌.py"   (publish=False: 임시저장까지만)
"""

from manuscript_parser import parse_manuscript, insert_images_at_anchors
from publisher import publish_post

MANUSCRIPT = "manuscripts/추가_A2_발목염좌_원고.md"

# [권장 사진] 지시 기준 배치 (자리표시 이미지 — 발행 전 실제 사진으로 교체)
IMAGE_ANCHORS = [
    # 1. 도입부 아래
    ("어느 인대가 얼마나 다쳤는지를 구조적으로 짚어 치료합니다.", "stock_images/ankle_01.jpg",
     "빙판길에서 발목을 삐어 주저앉은 모습"),
    # 2. "발목 삐었을 때 어떻게 해야 하나요?" 섹션 끝
    ("통증을 참고 계속 걸으면 인대 손상이 커질 수 있습니다.", "stock_images/ankle_02.jpg",
     "삔 발목을 높이 올리고 얼음찜질하는 모습"),
    # 3. "발목염좌란 무엇인가요?" 섹션 끝
    ("그래서 바깥 복숭아뼈 아래와 앞쪽이 붓고 아픈 경우가 많습니다.", "stock_images/ankle_03.jpg",
     "발목 바깥쪽 인대가 늘어난 발목염좌 모식도"),
    # 4. 치료 섹션의 약침 문단 뒤
    ("손상된 지점에 정확히 약침을 넣어 염증을 가라앉힙니다.", "stock_images/ankle_04.jpg",
     "초음파로 발목 인대를 확인하며 시행하는 약침"),
    # 5. 마무리 (연락처 안내 바로 위)
    ("집에서 할 찜질법과 운동을 카톡편지로 정리해 보내드립니다.", "stock_images/ankle_05.jpg",
     "부천시청역 365경희성심한의원 진료실"),
]


if __name__ == "__main__":
    title, blocks, tags = parse_manuscript(MANUSCRIPT)
    blocks = insert_images_at_anchors(blocks, IMAGE_ANCHORS)

    print(f"제목: {title}")
    print(f"블록 수: {len(blocks)}, 태그: {tags}")

    publish_post(
        blog_id="littlerealhappy",
        title=title,
        blocks=blocks,
        tags=tags,
        publish=False,  # 임시저장까지만. 검토 후 발행은 별도 결정.
        headless=False,
        debug=True,
    )
