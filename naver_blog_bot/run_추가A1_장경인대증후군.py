# -*- coding: utf-8 -*-
"""
[원고] 장경인대증후군 증상, 달리다 보면 무릎 바깥쪽이 찌릿하다면 | 부천 무릎통증 한의원

첫 줄(# ...)이 실제 제목이라 그대로 쓴다.

내부 링크는 원고 본문에 직접 들어가 있다 (비교 섹션의 무릎 통증 글,
치료 기간 FAQ의 자주 받는 질문 글) — 파서가 링크 카드로 변환한다.
초안에서는 FAQ 쪽 URL이 문장 끝에 붙어 있어 링크 카드가 되지 않았고,
원고에서 줄 전체가 "(https://...)"가 되도록 분리했다.

[권장 사진] 4번은 사진이 두 장(체외충격파, 약침)이라 총 6장이다. 각각
해당 치료 문단 뒤에 둔다. '집에서 확인하는 방법' 섹션에는 사진을 두지
않았다 — 원고의 [권장 사진] 지시에 없고, 11월1주 테니스엘보에서도
자가진단 컷 없이 6장으로 정리했다.

사진 설명칸은 IMAGE_ANCHORS의 세 번째 값으로 자동 입력된다(자리표시 사진
안에도 같은 문구가 적혀 있다).

사용법: python "run_추가A1_장경인대증후군.py"   (publish=False: 임시저장까지만)
"""

from manuscript_parser import parse_manuscript, insert_images_at_anchors
from publisher import publish_post

MANUSCRIPT = "manuscripts/추가_A1_장경인대증후군_원고.md"

# [권장 사진] 지시 기준 배치 (자리표시 이미지 — 발행 전 실제 사진으로 교체)
IMAGE_ANCHORS = [
    # 1. 도입부 아래
    ("구조적으로 짚어 치료합니다.", "stock_images/itb_01.jpg",
     "달리다 무릎 바깥쪽 통증으로 멈춘 러너"),
    # 2. "장경인대증후군이란 무엇인가요?" 섹션 끝
    ("띠와 뼈 사이가 쓸리며 염증이 발생합니다.", "stock_images/itb_02.jpg",
     "골반에서 무릎 바깥쪽까지 이어지는 장경인대 위치"),
    # 3. "왜 발생하나요?" 섹션 끝
    ("닳은 운동화나 기울어진 길을 오래 달리는 습관도 부담을 키웁니다.", "stock_images/itb_03.jpg",
     "엉덩이 옆 근육이 약해 무릎이 안쪽으로 무너지는 모습"),
    # 4-1. 치료 섹션의 체외충격파 문단 뒤
    ("회복 반응을 깨우고 통증을 줄입니다.", "stock_images/itb_04.jpg",
     "무릎 바깥쪽 장경인대 체외충격파 치료"),
    # 4-2. 치료 섹션의 약침 문단 뒤
    ("그 지점에 정확히 약침을 넣어 염증을 가라앉힙니다.", "stock_images/itb_05.jpg",
     "초음파로 장경인대 염증 부위를 확인하며 시행하는 약침"),
    # 5. 마무리 (연락처 안내 바로 위)
    ("카톡편지로 정리해 보내드립니다.", "stock_images/itb_06.jpg",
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
