# -*- coding: utf-8 -*-
"""
[원고] 공진단 효능과 먹는 법, 아침 공복에 먹어야 하는 이유 | 부천 공진단 한의원

첫 줄(# ...)이 실제 제목이라 그대로 쓴다.

내부 링크는 원고 본문에 직접 들어가 있다 (효능 섹션의 공진단·피로 글,
비교 섹션의 추석 공진단·경옥고 비교 글) — 파서가 링크 카드로 변환한다.

[권장 사진] 3번은 사진이 두 장(사향 묻히기, 금박)이라 총 6장이다.
제법 설명 안에서 해당 문장 뒤에 각각 둔다.

사진 설명칸은 IMAGE_ANCHORS의 세 번째 값으로 자동 입력된다(자리표시 사진
안에도 같은 문구가 적혀 있다).

사용법: python "run_추가B6_공진단먹는법.py"   (publish=False: 임시저장까지만)
"""

from manuscript_parser import parse_manuscript, insert_images_at_anchors
from publisher import publish_post

MANUSCRIPT = "manuscripts/추가_B6_공진단먹는법_원고.md"

# [권장 사진] 지시 기준 배치 (자리표시 이미지 — 발행 전 실제 사진으로 교체)
IMAGE_ANCHORS = [
    # 1. 도입부 아래
    ("오늘은 공진단의 효능과 먹는 법을 정리해 드리겠습니다.", "stock_images/gongjin_01.jpg",
     "아침 공복에 따뜻한 물과 먹는 공진단"),
    # 2. 고르는 법 섹션의 3종 소개 끝
    ("1환에 사향 30mg이 들어갑니다.", "stock_images/gongjin_02.jpg",
     "사향 함량이 다른 공진단 3종"),
    # 3-1. 제법 문단 (사향을 겉에 묻히는 이유 뒤)
    ("사향의 향을 살리기 위해서입니다.", "stock_images/gongjin_03.jpg",
     "환 겉에 사향을 한 알씩 묻히는 수제 성심 공진단"),
    # 3-2. 제법 문단 끝 (금박)
    ("마지막으로 금박을 싸서 마무리합니다.", "stock_images/gongjin_04.jpg",
     "금박을 싼 성심 공진단"),
    # 4. 사향 검사성적서 문단
    ("상담 때는 정품 사향의 검사성적서를 직접 보여드립니다.", "stock_images/gongjin_05.jpg",
     "정품 사향 검사성적서"),
    # 5. 마무리 (연락처 안내 바로 위)
    ("카톡편지로 정리해 보내드립니다.", "stock_images/gongjin_06.jpg",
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
