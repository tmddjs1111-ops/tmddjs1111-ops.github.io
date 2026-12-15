#!/usr/bin/env python3
"""썸네일 일괄 생성기 — 사이트 주소(도메인) 바꾸기

정식 출시 때 도메인을 산 뒤, 저장소 맨 위 폴더에서 한 번만 실행하세요.

    python3 thumbnail/dev/set-domain.py malangstudio.kr

  → index.html · guide.html · privacy.html · terms.html 의 대표 주소(canonical, og:url)와
    sitemap.xml 주소가 https://malangstudio.kr/thumbnail/ 로 바뀌어요.
  → 페이지 안의 링크·폰트·광고 설정은 모두 상대 경로라 손댈 필요가 없어요.

되돌리기:  python3 thumbnail/dev/set-domain.py tmddjs1111-ops.github.io

※ 도메인을 사기 전에는 실행하지 마세요. 검색엔진과 공유 링크가 없는 주소를 가리키게 돼요.
※ 자세한 순서는 같은 폴더의 LAUNCH.md 를 보세요.
"""
import re
import sys
from pathlib import Path

PLANNED = 'malangstudio.kr'          # 2026-12-15 정한 예정 도메인 (아직 구매 전)
SUB = 'thumbnail/'                    # 사이트 안 경로 (도메인/thumbnail/)
HERE = Path(__file__).resolve().parent.parent   # thumbnail 폴더
PAGES = ['index.html', 'guide.html', 'privacy.html', 'terms.html']
NAMES = r'(?:guide\.html|privacy\.html|terms\.html)?'


def main():
    if len(sys.argv) < 2:
        print(__doc__)
        print(f'예정 도메인: {PLANNED}')
        return
    host = sys.argv[1].strip().removeprefix('https://').removeprefix('http://').strip('/')
    if not re.fullmatch(r'[a-z0-9.-]+\.[a-z]{2,}', host):
        sys.exit(f'도메인 모양이 이상해요: {host}')
    base = f'https://{host}/{SUB}'
    changed = 0
    for name in PAGES + ['sitemap.xml']:
        p = HERE / name
        s = p.read_text(encoding='utf-8')
        t = re.sub(r'(rel="canonical" href="|<meta property="og:url" content="|<loc>)https?://[^"<]*?/'
                   + re.escape(SUB) + '(' + NAMES + r')(?=["<])',
                   lambda m: m.group(1) + base + m.group(2), s)
        if t != s:
            p.write_text(t, encoding='utf-8')
            changed += 1
            print('바꿈:', name)
    print(f'완료 — {changed}개 파일, 새 주소 {base}')


if __name__ == '__main__':
    main()
