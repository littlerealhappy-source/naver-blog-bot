# -*- coding: utf-8 -*-
"""
[원고] 거위발건염 증상, 계단 내려갈 때 무릎 안쪽 아래가 아프다면 | 부천 무릎통증 한의원

첫 줄(# ...)이 실제 제목이라 그대로 쓴다.

내부 링크는 원고 본문에 직접 들어가 있다 (관절염 비교 섹션의 무릎
통증 글, 치료 기간 FAQ의 자주 받는 질문 글) — 파서가 링크 카드로 변환한다.

[권장 사진] 3번은 사진이 두 장(약침, 체외충격파)이라 총 6장이다.
각각 해당 치료 문단 뒤에 둔다.

사진 설명칸은 IMAGE_ANCHORS의 세 번째 값으로 자동 입력된다(자리표시 사진
안에도 같은 문구가 적혀 있다).

사용법: python "run_추가A3_거위발건염.py"   (publish=False: 임시저장까지만)
"""

from manuscript_parser import parse_manuscript, insert_images_at_anchors
from publisher import publish_post

MANUSCRIPT = "manuscripts/추가_A3_거위발건염_원고.md"

# [권장 사진] 지시 기준 배치 (자리표시 이미지 — 발행 전 실제 사진으로 교체)
IMAGE_ANCHORS = [
    # 1. 도입부 아래
    ("무릎 통증도 정확히 어느 자리가 아픈지부터 짚어 치료합니다.", "stock_images/pes_01.jpg",
     "계단을 내려가다 무릎 안쪽을 짚는 모습"),
    # 2. 정의 섹션 끝
    ("이 주머니를 점액낭이라고 부르는데, 여기에 염증이 함께 발생하는 경우가 많습니다.", "stock_images/pes_02.jpg",
     "무릎 안쪽 아래 세 힘줄이 모이는 거위발 위치"),
    # 3-1. 치료 섹션의 약침 문단 뒤
    ("그 지점에 정확히 약침을 넣어 염증을 가라앉힙니다.", "stock_images/pes_03.jpg",
     "초음파로 거위발 힘줄 부착부를 확인하며 시행하는 약침"),
    # 3-2. 치료 섹션의 체외충격파 문단 뒤
    ("회복 반응을 깨워 통증을 줄입니다.", "stock_images/pes_04.jpg",
     "무릎 안쪽 체외충격파 치료"),
    # 4. FAQ '무릎끼리 닿아 아프면' 답변 뒤
    ("옆으로 누울 때 무릎 사이에 베개를 끼우면 통증을 줄일 수 있습니다.", "stock_images/pes_05.jpg",
     "무릎 사이에 베개를 끼우고 옆으로 누운 자세"),
    # 5. 마무리 (연락처 안내 바로 위)
    ("집에서 할 수 있는 스트레칭을 카톡편지로 정리해 보내드립니다.", "stock_images/pes_06.jpg",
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
