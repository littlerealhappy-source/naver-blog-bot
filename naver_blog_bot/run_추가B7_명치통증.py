# -*- coding: utf-8 -*-
"""
[원고] 명치통증, 명치가 답답하고 쓰리다면 어디가 문제일까 | 부천 소화불량 한의원

첫 줄(# ...)이 실제 제목이라 그대로 쓴다.

내부 링크는 원인 섹션의 소화기 글 한 곳이다 — 파서가 링크 카드로
변환한다.

[권장 사진] 지시대로 총 5장이다. 3번은 응급 섹션 끝에 두었다.

사진 설명칸은 IMAGE_ANCHORS의 세 번째 값으로 자동 입력된다(자리표시 사진
안에도 같은 문구가 적혀 있다).

사용법: python "run_추가B7_명치통증.py"   (publish=False: 임시저장까지만)
"""

from manuscript_parser import parse_manuscript, insert_images_at_anchors
from publisher import publish_post

MANUSCRIPT = "manuscripts/추가_B7_명치통증_원고.md"

# [권장 사진] 지시 기준 배치 (자리표시 이미지 — 발행 전 실제 사진으로 교체)
IMAGE_ANCHORS = [
    # 1. 도입부 아래
    ("명치 통증이 어디에서 오는지부터 구분해 치료합니다.", "stock_images/epigast_01.jpg",
     "식후 명치가 답답해 가슴 아래를 짚는 모습"),
    # 2. '명치는 어디이고, 왜 아픈가요?' 섹션 끝
    ("위염과 역류성식도염, 기능성 소화불량이 대표적인 원인입니다.", "stock_images/epigast_02.jpg",
     "명치 위치와 바로 안쪽의 위"),
    # 3. 응급 섹션 끝 (내시경 기준 문단 뒤)
    ("토혈이 있거나 변이 검게 나올 때입니다.", "stock_images/epigast_03.jpg",
     "심장 검사가 필요한 가슴 통증과 명치 통증의 구분"),
    # 4. 치료 섹션의 진단 문단 뒤
    ("맥파 검사로 스트레스와 자율신경 균형을 함께 살펴봅니다.", "stock_images/epigast_04.jpg",
     "맥진기로 위장 기능 상태 확인"),
    # 5. 마무리 (연락처 안내 바로 위)
    ("식사 습관을 카톡편지로 정리해 보내드립니다.", "stock_images/epigast_05.jpg",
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
