# -*- coding: utf-8 -*-
"""
[원고] 오십견 증상, 팔이 위로 안 올라가고 밤마다 어깨가 쑤신다면 | 부천 오십견 한의원

첫 줄(# ...)이 실제 제목이라 그대로 쓴다.

내부 링크는 원고 본문에 직접 들어가 있다 (비교 섹션의 석회성 건염 글,
치료 기간 FAQ의 자주 받는 질문 글) — 파서가 링크 카드로 변환한다.
초안에서는 FAQ 쪽 URL이 문장 끝에 붙어 있어 링크 카드가 되지 않았고,
원고에서 줄 전체가 "(https://...)"가 되도록 분리했다.

[권장 사진] 4번은 사진이 두 장(약침, 추나)이라 총 6장이다. 각각 해당
치료 문단 뒤에 둔다.

사진 설명칸은 IMAGE_ANCHORS의 세 번째 값으로 자동 입력된다(자리표시 사진
안에도 같은 문구가 적혀 있다).

사용법: python "run_11월2주_오십견.py"   (publish=False: 임시저장까지만)
"""

from manuscript_parser import parse_manuscript, insert_images_at_anchors
from publisher import publish_post

MANUSCRIPT = "manuscripts/11월2주_A_오십견_원고.md"

# [권장 사진] 지시 기준 배치 (자리표시 이미지 — 발행 전 실제 사진으로 교체)
IMAGE_ANCHORS = [
    # 1. 도입부 아래
    ("구조적으로 짚어 치료합니다.", "stock_images/frozen_01.jpg",
     "팔이 위로 안 올라가는 오십견으로 어깨를 잡는 모습"),
    # 2. "오십견이란 무엇인가요?" 섹션
    ("당뇨나 갑상선 질환이 있는 분에게 더 잘 생깁니다.", "stock_images/frozen_02.jpg",
     "어깨 관절낭이 두꺼워지고 달라붙은 오십견 모식도"),
    # 3. "오십견은 어떻게 진행되나요?" 섹션 (3단계 설명 뒤)
    ("단계에 맞춰 관리하는 것이 중요합니다.", "stock_images/frozen_03.jpg",
     "오십견 통증기·굳는 시기·풀리는 시기 3단계"),
    # 4-1. 치료 섹션의 약침 문단 뒤
    ("그 지점에 정확히 약침을 넣어 염증을 가라앉힙니다.", "stock_images/frozen_04.jpg",
     "초음파로 어깨 염증 부위를 확인하며 시행하는 약침"),
    # 4-2. 치료 섹션의 추나 문단 뒤
    ("줄어든 움직임의 범위를 조금씩 넓혀 갑니다.", "stock_images/frozen_05.jpg",
     "오십견 추나 치료"),
    # 5. 마무리 (연락처 안내 바로 위)
    ("카톡편지로 정리해 보내드립니다.", "stock_images/frozen_06.jpg",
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
