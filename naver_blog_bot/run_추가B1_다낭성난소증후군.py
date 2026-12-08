# -*- coding: utf-8 -*-
"""
[원고] 다낭성난소증후군 증상, 생리가 몇 달씩 건너뛰고 불규칙하다면 | 부천 생리불순 한의원

첫 줄(# ...)이 실제 제목이라 그대로 쓴다.

내부 링크는 원고 본문에 직접 들어가 있다 (비만형 문단의 다이어트 글) —
파서가 링크 카드로 변환한다. 원고 메모대로 10월4주 40대 다이어트 글
URL을 받으면 그 주소로 바꾸면 된다.

[권장 사진] 4번은 사진이 두 장(맥파 검사, 원내 탕전)이라 총 6장이다.
각각 진단 문단 뒤, 한약 문단 뒤에 둔다.

사진 설명칸은 IMAGE_ANCHORS의 세 번째 값으로 자동 입력된다(자리표시 사진
안에도 같은 문구가 적혀 있다).

사용법: python "run_추가B1_다낭성난소증후군.py"   (publish=False: 임시저장까지만)
"""

from manuscript_parser import parse_manuscript, insert_images_at_anchors
from publisher import publish_post

MANUSCRIPT = "manuscripts/추가_B1_다낭성난소증후군_원고.md"

# [권장 사진] 지시 기준 배치 (자리표시 이미지 — 발행 전 실제 사진으로 교체)
IMAGE_ANCHORS = [
    # 1. 도입부 아래
    ("아랫배의 혈액 흐름과 몸 전체의 균형을 함께 진단해 치료합니다.", "stock_images/pcos_01.jpg",
     "생리가 불규칙해 달력을 보며 걱정하는 모습"),
    # 2. "다낭성난소증후군이란 무엇인가요?" 섹션 끝
    ("인슐린이 잘 듣지 않는 상태가 함께 나타나기도 합니다.", "stock_images/pcos_02.jpg",
     "작은 난포가 줄지어 있는 다낭성 난소 모식도"),
    # 3. 한의학 진단 섹션 끝 (유형 설명과 링크 카드보다 뒤)
    ("아랫배가 차가운 분은 아랫배를 따뜻하게 하는 치료를 함께 합니다.", "stock_images/pcos_03.jpg",
     "아랫배 혈액순환이 정체된 다낭성난소증후군 한의학 진단"),
    # 4-1. 치료 섹션의 1:1 맞춤 진단 문단 뒤
    ("생활 습관 설문과 문진을 거쳐 원장이 직접 상담합니다.", "stock_images/pcos_04.jpg",
     "맥파 검사로 스트레스와 자율신경 균형 확인"),
    # 4-2. 치료 섹션의 한약 문단 뒤
    ("탕전하는 날에는 실제로 들어가는 약재 사진을 보내드립니다.", "stock_images/pcos_05.jpg",
     "원내에서 직접 탕전하는 다낭성난소증후군 한약"),
    # 5. 마무리 (연락처 안내 바로 위)
    ("생활 속 관리법을 카톡편지로 정리해 보내드립니다.", "stock_images/pcos_06.jpg",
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
