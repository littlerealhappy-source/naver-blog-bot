# -*- coding: utf-8 -*-
"""
[원고] 후비루 증상, 콧물이 목 뒤로 넘어가 계속 헛기침이 난다면 | 부천 후비루 한의원

첫 줄(# ...)이 실제 제목이라 그대로 쓴다.

내부 링크는 원고 본문에 직접 들어가 있다 (원인 섹션의 비염 글, 매핵기
비교 섹션의 매핵기 글) — 파서가 링크 카드로 변환한다.

[권장 사진] 지시대로 총 5장이다. 4번 청비고 사진은 치료 섹션 첫 문단인
청비고 설명 뒤에 둬서 해당 설명 옆에 오게 했다.

사진 설명칸은 IMAGE_ANCHORS의 세 번째 값으로 자동 입력된다(자리표시 사진
안에도 같은 문구가 적혀 있다).

사용법: python "run_11월3주_후비루.py"   (publish=False: 임시저장까지만)
"""

from manuscript_parser import parse_manuscript, insert_images_at_anchors
from publisher import publish_post

MANUSCRIPT = "manuscripts/11월3주_B_후비루_원고.md"

# [권장 사진] 지시 기준 배치 (자리표시 이미지 — 발행 전 실제 사진으로 교체)
IMAGE_ANCHORS = [
    # 1. 도입부 아래 (청비고 소개 문단 뒤)
    ("원내에서 직접 만들어 쓰고 있습니다.", "stock_images/postnasal_01.jpg",
     "콧물이 목 뒤로 넘어가 헛기침하는 후비루"),
    # 2. "후비루란 무엇인가요?" 섹션 끝
    ("목 질환으로 오해하고 지내시는 분이 적지 않습니다.", "stock_images/postnasal_02.jpg",
     "코에서 목 뒤로 콧물이 넘어가는 후비루 모식도"),
    # 3. "왜 자꾸 반복되나요?" 섹션 끝
    ("비염과 후비루가 오래가는 경우가 많습니다.", "stock_images/postnasal_03.jpg",
     "소화기와 호흡기를 함께 보는 후비루 진찰"),
    # 4. 치료 섹션의 청비고 문단 뒤
    ("콧물이 목 뒤로 넘어가는 불편함을 덜어줍니다.", "stock_images/postnasal_04.jpg",
     "코 안에 바르는 한약 연고 청비고"),
    # 5. 마무리 (연락처 안내 바로 위)
    ("카톡편지로 정리해 보내드립니다.", "stock_images/postnasal_05.jpg",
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
