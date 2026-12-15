# 정식 출시 체크리스트 — 썸네일 일괄 생성기

- 예정 도메인: **malangstudio.kr** (2026-12-15 결정, 아직 구매 전)
- 현재 주소: https://tmddjs1111-ops.github.io/thumbnail/
- 출시 후 주소: https://malangstudio.kr/thumbnail/ (말랑키 소개 페이지는 https://malangstudio.kr/)

## 1. 도메인 사기 (출시 직전)
- 가비아 기준(2026-12-15, 부가세 포함): 첫해 17,600원 → 2년차부터 매년 24,200원
- 1년만 결제하고 **자동 연장**을 켜 두기. 연장을 놓쳐 만료되면 다른 사람이 가져갈 수 있어요.
- 선택: 오타 방지용 mallangstudio.kr(l 두 개)도 같이 사서 본 주소로 넘기기

## 2. GitHub에 도메인 먼저 등록 (DNS보다 먼저!)
1. GitHub 저장소 `tmddjs1111-ops.github.io` → Settings → Pages → Custom domain 에 `malangstudio.kr` 입력 → Save
   (저장소에 `CNAME` 파일이 자동으로 생겨요)
2. 권장: GitHub 계정 Settings → Pages 에서 도메인 소유 확인(verify) — 남이 하위 주소를 가로채는 것 방지

## 3. 가비아 DNS 설정
| 종류 | 호스트 | 값 |
|---|---|---|
| A | @ | 185.199.108.153 |
| A | @ | 185.199.109.153 |
| A | @ | 185.199.110.153 |
| A | @ | 185.199.111.153 |
| AAAA (선택) | @ | 2606:50c0:8000::153 / 8001 / 8002 / 8003 (::153) |
| CNAME | www | tmddjs1111-ops.github.io. |

- DNS 반영은 최대 24시간. 반영되면 Settings → Pages 에서 **Enforce HTTPS** 켜기
- 예전 주소(tmddjs1111-ops.github.io)로 들어오면 GitHub가 새 주소로 자동으로 넘겨줘요

## 4. 사이트 안 주소 바꾸기
```
python3 thumbnail/dev/set-domain.py malangstudio.kr
```
→ 대표 주소(canonical·og:url)와 sitemap.xml 이 바뀜. 커밋 후 푸시.

## 5. 바깥 서비스 주소 바꾸기
- **Play Console → 앱 → 스토어 설정 → 개발자 웹사이트**를 `https://malangstudio.kr` 로 변경
  (AdMob이 그 도메인의 `/app-ads.txt` 를 확인함 — 파일은 이미 저장소 맨 위에 있음)
- 광고 회사(Adsterra/Monetag 등)에 새 사이트 주소 등록·승인 (광고 코드가 사이트 단위로 묶여 있으면 새로 받기)
- 검색 등록: Google Search Console, 네이버 서치어드바이저에 `https://malangstudio.kr/thumbnail/sitemap.xml` 제출

## 6. 확인
- https://malangstudio.kr/thumbnail/ 열기 → 엑셀 올리기·ZIP 저장·폰트 바꾸기 한 번씩
- https://malangstudio.kr/app-ads.txt 열리는지 확인
