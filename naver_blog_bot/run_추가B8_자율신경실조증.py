# -*- coding: utf-8 -*-
"""
[원고] 자율신경실조증 증상, 검사는 정상인데 몸 여기저기가 불편하다면 | 부천 자율신경실조증 한의원

첫 줄(# ...)이 실제 제목이라 그대로 쓴다.

내부 링크는 원고 본문에 직접 들어가 있다 (원인 섹션의 번아웃 글,
매핵기 FAQ의 매핵기 글) — 파서가 링크 카드로 변환한다.

[권장 사진] 4번은 사진이 두 장(추나, 천추메가약침)이라 총 6장이다.
각각 해당 치료 문단 뒤에 둔다.

사진 설명칸은 IMAGE_ANCHORS의 세 번째 값으로 자동 입력된다(자리표시 사진
안에도 같은 문구가 적혀 있다).

사용법: python "run_추가B8_자율신경실조증.py"   (publish=False: 임시저장까지만)
"""

from manuscript_parser import parse_manuscript, insert_images_at_anchors
from publisher import publish_post

MANUSCRIPT = "manuscripts/추가_B8_자율신경실조증_원고.md"

# [권장 사진] 지시 기준 배치 (자리표시 이미지 — 발행 전 실제 사진으로 교체)
IMAGE_ANCHORS = [
    # 1. 도입부 아래
    ("자율신경의 균형을 검사로 확인하고 몸의 구조와 함께 치료합니다.", "stock_images/ans_01.jpg",
     "가슴 두근거림과 불면으로 지친 모습"),
    # 2. 정의 섹션 끝
    ("그래서 균형이 무너지면 증상이 온몸 곳곳에서 나타납니다.", "stock_images/ans_02.jpg",
     "교감신경과 부교감신경의 균형"),
    # 3. 맥파 검사 섹션 끝
    ("심장과 갑상선 검사를 먼저 받아 다른 질환이 없는지 확인해야 합니다.", "stock_images/ans_03.jpg",
     "맥파 검사로 자율신경 균형을 수치로 확인"),
    # 4-1. 치료 섹션의 상부경추·두개천골 추나 문단 뒤
    ("몸이 긴장 상태에서 벗어날 수 있는 바탕을 만듭니다.", "stock_images/ans_04.jpg",
     "상부경추·두개천골 추나 치료"),
    # 4-2. 치료 섹션의 천추메가약침 문단 뒤
    ("지친 몸의 기운과 컨디션을 끌어올립니다.", "stock_images/ans_05.jpg",
     "배꼽 옆 천추혈에 놓는 천추메가약침"),
    # 5. 마무리 (연락처 안내 바로 위)
    ("생활 리듬 관리법을 카톡편지로 정리해 보내드립니다.", "stock_images/ans_06.jpg",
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
