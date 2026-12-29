# 중남미 연금, 증거만큼만 믿어라 — 파이썬 코드판 (퇴직연금 시리즈 10권)의 코드

지은이 Jason Lee. 책에 실린 실험 스크립트와 실행 결과를 장별로 모은 저장소입니다.

## 구성

| 폴더 | 장 | 스크립트 |
|---|---|---|
| `ch01/` | 1장 여섯 나라, 하나의 질문 | ch01_screen.py, ch01_setup.py |
| `ch02/` | 2장 규칙이 먼저, 숫자는 나중 | ch02_hash.py, ch02_registry.py |
| `ch03/` | 3장 자료 읽기 | ch03_carry.py, ch03_provenance.py |
| `ch04/` | 4장 현지 통화 실질 수익 블록 | ch04_blocks.py, ch04_bond.py |
| `ch05/` | 5장 블록 부트스트랩 | ch05_boot.py, ch05_paths.py |
| `ch06/` | 6장 생명표와 생존 | ch06_qx.py, ch06_survival.py |
| `ch07/` | 7장 종신연금 값 매기기 | ch07_check.py, ch07_price.py |
| `ch08/` | 8장 인출 규칙 | ch08_check.py, ch08_rules.py |
| `ch09/` | 9장 무엇을 재나 | ch09_ce.py, ch09_check.py |
| `ch10/` | 10장 판정기 | ch10_check.py, ch10_verdict.py |
| `ch11/` | 11장 칠레. 계획 인출과 종신연금 | ch11_read_cl.py, ch11_toy_cells.py |
| `ch12/` | 12장 멕시코. 최저 보장 연금과 함께 | ch12_read_mx.py, ch12_toy_floor.py |
| `ch13/` | 13장 종신연금이 더 비싸다면 | ch13_mw.py, ch13_toy_invert.py |
| `ch14/` | 14장 칠레 다중 펀드 기본 경로 | ch14_read_cl.py, ch14_toy_accum.py |
| `ch15/` | 15장 멕시코 세대별 SIEFORE | ch15_read_mx.py, ch15_toy_interp.py |
| `ch16/` | 16장 운용사 차이 | ch16_read.py, ch16_toy_spread.py |
| `ch17/` | 17장 페루. 95.5%를 꺼낼 수 있다면 | ch17_check.py, ch17_lump.py |
| `ch18/` | 18장 페루의 기본 경로. 고르지 않은 사람의 40년 | ch18_check.py, ch18_path.py |
| `ch19/` | 19장 페루의 조기 인출. 일찍 꺼낸 돈의 값 | ch19_check.py, ch19_withdraw.py |
| `ch20/` | 20장 콜롬비아. 개혁 아래의 인출과 기본 경로 | ch20_check.py, ch20_glide.py |
| `ch21/` | 21장 두 나라, 두 연금 | ch21_bridge.py, ch21_check.py |
| `ch22/` | 22장 물가와 통화 가치 하락 | ch22_repro.py, ch22_select.py |
| `ch23/` | 23장 종신연금인가, 지출 상하한 한도인가 | ch23_band.py, ch23_verify.py |
| `ch24/` | 24장 아르헨티나와 브라질: 모의실험하지 않는 두 나라 | ch24_check.py, ch24_fifo.py |
| `ch25/` | 25장 결과에서 화면까지 | ch25_check.py, ch25_render.py |
| `ch26/` | 26장 직접 다시 돌리기 | ch26_repro.py, ch26_seed.py |

각 장 폴더의 `out/` 에 저자의 환경에서 실제로 돌려 얻은 출력이 있습니다.

## 실행

환경: Python 3.10 이상. 연구 코드를 읽는 스크립트는 `numpy` 가 필요할 수 있습니다.

```
python -B ch01/ch01_screen.py
```

- 가상 입력을 쓰는 스크립트는 다른 자료 없이 돕니다.
- 연구 코드와 결과 파일을 읽는 스크립트는 환경변수 `AIPORT_ROOT`(연구 코드 루트)를 지정해야 돕니다. 이 저장소에는 연구 코드, 결과 파일, 시장 자료, 사이트 소스가 들어 있지 않습니다. 변수가 없으면 안내 한 줄을 찍고 종료 코드 2 로 끝납니다. 이때는 각 `out/` 의 출력을 읽으십시오.
- 교육용 계산이며 투자 권유나 연금 자문이 아닙니다.

## 영어·스페인어 판

`en/`, `es/` 폴더에 같은 스크립트의 영어·스페인어 판이 있습니다.

## 라이선스

MIT (LICENSE)
