# -*- coding: utf-8 -*-
"""
[원고] 역류성식도염 증상, 가슴이 쓰리고 신물이 올라온다면 | 부천 역류성식도염 한의원

첫 줄(# ...)이 실제 제목이라 그대로 쓴다.

내부 링크는 원고 본문에 직접 들어가 있다 (한의학 진단 섹션의 소화기 글,
비교 섹션의 매핵기 글) — 파서가 링크 카드로 변환한다.

[권장 사진] 지시대로 총 5장이다.

사진 설명칸은 IMAGE_ANCHORS의 세 번째 값으로 자동 입력된다(자리표시 사진
안에도 같은 문구가 적혀 있다).

사용법: python "run_추가B3_역류성식도염.py"   (publish=False: 임시저장까지만)
"""

from manuscript_parser import parse_manuscript, insert_images_at_anchors
from publisher import publish_post

MANUSCRIPT = "manuscripts/추가_B3_역류성식도염_원고.md"

# [권장 사진] 지시 기준 배치 (자리표시 이미지 — 발행 전 실제 사진으로 교체)
IMAGE_ANCHORS = [
    # 1. 도입부 아래
    ("역류를 식도만의 문제가 아니라 위장 기능의 문제로 진단해 치료합니다.", "stock_images/reflux_01.jpg",
     "식후 가슴이 쓰려 가슴을 짚는 역류성식도염"),
    # 2. "역류성식도염이란 무엇인가요?" 섹션 끝
    ("식도는 위산을 견디는 힘이 약해 쉽게 헐고 쓰립니다.", "stock_images/reflux_02.jpg",
     "위산이 식도로 거꾸로 올라오는 역류성식도염 모식도"),
    # 3. "왜 발생하나요?" 섹션 끝
    ("긴장하면 위장 운동이 떨어져 음식이 위에 오래 머뭅니다.", "stock_images/reflux_03.jpg",
     "야식 후 바로 눕는 습관"),
    # 4. 치료 섹션의 진단 문단 뒤
    ("맥파 검사로 스트레스와 자율신경 균형을 함께 살펴봅니다.", "stock_images/reflux_04.jpg",
     "맥진기로 위장 기능 상태 확인"),
    # 5. 마무리 (연락처 안내 바로 위)
    ("피해야 할 음식과 식사 습관을 카톡편지로 정리해 보내드립니다.", "stock_images/reflux_05.jpg",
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
