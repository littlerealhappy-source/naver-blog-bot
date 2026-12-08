# -*- coding: utf-8 -*-
"""
[원고] 생리통 심할 때, 진통제 없이는 못 버틸 만큼 아프다면 | 부천 생리통 한의원

첫 줄(# ...)이 실제 제목이라 그대로 쓴다.

내부 링크는 유형 섹션 끝의 수족냉증 글 한 곳이다 — 파서가 링크
카드로 변환한다.

[권장 사진] 3번은 사진이 두 장(맥파 검사, 뜸)이라 총 5장이다.
각각 진단 문단 뒤, 뜸 문단 뒤에 둔다.

사진 설명칸은 IMAGE_ANCHORS의 세 번째 값으로 자동 입력된다(자리표시 사진
안에도 같은 문구가 적혀 있다).

사용법: python "run_추가B5_생리통.py"   (publish=False: 임시저장까지만)
"""

from manuscript_parser import parse_manuscript, insert_images_at_anchors
from publisher import publish_post

MANUSCRIPT = "manuscripts/추가_B5_생리통_원고.md"

# [권장 사진] 지시 기준 배치 (자리표시 이미지 — 발행 전 실제 사진으로 교체)
IMAGE_ANCHORS = [
    # 1. 도입부 아래
    ("매달 반복되는 통증의 원인을 몸 전체의 흐름 속에서 진단해 치료합니다.", "stock_images/period_01.jpg",
     "생리통이 심해 아랫배를 감싸 쥔 모습"),
    # 2. 한의학 진단 섹션 (수족냉증 링크와 한 줄 떨어져 있다)
    ("아랫배가 차가운 분은 아랫배를 따뜻하게 하는 치료를 더합니다.", "stock_images/period_02.jpg",
     "아랫배 혈액순환이 정체된 생리통 한의학 진단"),
    # 3-1. 치료 섹션의 1:1 맞춤 진단 문단 뒤
    ("맥진기 검사와 생활 습관 설문, 문진을 거쳐 원장이 직접 상담합니다.", "stock_images/period_03.jpg",
     "맥파 검사로 스트레스와 자율신경 균형 확인"),
    # 3-2. 치료 섹션의 침·뜸 문단 뒤
    ("뜸으로 차가운 아랫배를 따뜻하게 합니다.", "stock_images/period_04.jpg",
     "아랫배를 따뜻하게 하는 뜸 치료"),
    # 4. 마무리 (연락처 안내 바로 위)
    ("생활 속 관리법을 카톡편지로 정리해 보내드립니다.", "stock_images/period_05.jpg",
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
