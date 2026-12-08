# -*- coding: utf-8 -*-
"""
[원고] 갱년기 증상, 얼굴이 화끈거리고 밤마다 잠을 설친다면 | 부천 갱년기 한의원

첫 줄(# ...)이 실제 제목이라 그대로 쓴다.

내부 링크는 원고 본문에 직접 들어가 있다 (남성 갱년기 섹션의 번아웃 글)
— 파서가 링크 카드로 변환한다.

[권장 사진] 4번은 사진이 두 장(맥파 검사, 원내 탕전)이라 총 6장이다.
각각 진단 문단 뒤, 한약 문단 뒤에 둔다. 3번 남성 갱년기 사진은 링크
카드와 붙지 않도록 열감 문장 뒤에 두었다.

사진 설명칸은 IMAGE_ANCHORS의 세 번째 값으로 자동 입력된다(자리표시 사진
안에도 같은 문구가 적혀 있다).

사용법: python "run_추가B2_갱년기증상.py"   (publish=False: 임시저장까지만)
"""

from manuscript_parser import parse_manuscript, insert_images_at_anchors
from publisher import publish_post

MANUSCRIPT = "manuscripts/추가_B2_갱년기증상_원고.md"

# [권장 사진] 지시 기준 배치 (자리표시 이미지 — 발행 전 실제 사진으로 교체)
IMAGE_ANCHORS = [
    # 1. 도입부 아래
    ("갱년기 증상을 몸 전체의 균형 속에서 진단해 치료합니다.", "stock_images/meno_01.jpg",
     "갱년기 열감으로 얼굴이 달아오른 중년 여성"),
    # 2. "왜 몸이 뜨거워지나요?" 섹션 끝
    ("갱년기 증상도 심하게 나타납니다.", "stock_images/meno_02.jpg",
     "혈이 부족해 몸이 쉽게 뜨거워지는 갱년기 한의학 진단"),
    # 3. 남성 갱년기 섹션 (링크 카드와 붙지 않게 열감 문장 뒤)
    ("얼굴이 달아오르는 열감을 느끼는 분도 많습니다.", "stock_images/meno_03.jpg",
     "피로와 불면을 겪는 남성 갱년기"),
    # 4-1. 치료 섹션의 1:1 맞춤 진단 문단 뒤
    ("생활 습관 설문과 문진을 거쳐 원장이 직접 상담합니다.", "stock_images/meno_04.jpg",
     "맥파 검사로 자율신경 균형 확인"),
    # 4-2. 치료 섹션의 한약 문단 뒤
    ("식약처 GMP 인증 한약재만 쓰고 원내에서 직접 탕전합니다.", "stock_images/meno_05.jpg",
     "원내에서 직접 탕전하는 갱년기 한약"),
    # 5. 마무리 (연락처 안내 바로 위)
    ("생활 속 관리법을 카톡편지로 정리해 보내드립니다.", "stock_images/meno_06.jpg",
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
