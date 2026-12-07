# 젤리 어항

작은 흰동가리 젤리가 계속 떨어지는 어항에서 같은 젤리끼리 합쳐 고래까지 키우는 편안한 물리 게임입니다.
PC와 모바일 브라우저에서 모두 플레이할 수 있습니다.

**▶ 플레이: https://umgeunchan.github.io/jelly-aquarium/**

![젤리 어항 화면](images/screenshot.png)

흰동가리 → 불가사리 → 해마 → 게 → 복어 → 해파리 → 문어 → 고래

## 조작

| 입력 | 동작 |
| --- | --- |
| 마우스 · 터치 | 떨어지는 방향 조준 |
| ← → / A D | 각도 조절 |
| Space | 일시정지 |
| M | 소리 켜기 · 끄기 |

화면 위 버튼으로 젤리가 떨어지는 **흐름 속도**를 바꾸거나 **새 어항**으로 다시 시작할 수 있습니다. 최고 점수는 브라우저에 저장됩니다.

## 구조

- `index.html` — 게임 원본 (Claude 아티팩트 형식, `<head>` 없음)
- `build.py` — 원본을 독립 실행 페이지로 감싸 `docs/index.html` 생성
- `docs/` — GitHub Pages·Vercel 배포 폴더 (`build.py`가 생성)
- `images/` — README 스크린샷

수정 후에는 `python build.py`를 실행해 `docs/index.html`을 다시 만든 뒤 커밋하세요.

물리 엔진은 [Matter.js](https://brm.io/matter-js/) 0.19.0, 소리는 Web Audio API로 실시간 합성합니다.
