# NDL · Manual Simulator

Windows에서 연구실 장비의 조작 순서를 연습하는 오프라인 시뮬레이터입니다. 사진과 프로그램 화면에서 직접 조작하고, 스테이지 위치나 초점, 측정 조건을 바꾸며 결과를 확인할 수 있습니다.

**[최신 공개 릴리스와 다운로드](https://github.com/LWJ0604/Manual-simulator/releases/latest)** · [전체 버전](https://github.com/LWJ0604/Manual-simulator/releases)

이 안내는 **v2.4.0** 기준입니다. 다운로드 페이지에서 태그와 **Assets**의 파일명을 확인하세요.

| 필요한 파일 | v2.4.0의 파일명 |
| --- | --- |
| Windows x64에서 바로 실행 | `Lab-Offline-Trainer-Windows-x64-v2.4.0.zip` |
| 앱 소스, 교육 자료, 검사 및 패키징 도구 | `Lab-Offline-Trainer-Source-v2.4.0.zip` |

저장소에는 사용 안내를 두고, 실행판과 소스는 릴리스에 따로 첨부합니다. GitHub가 자동으로 생성하는 **Source code (zip)** 및 **Source code (tar.gz)**에는 저장소의 안내 문서만 들어 있습니다.

## 처음 실행하기

1. Windows x64용 ZIP을 쓰기 가능한 새 폴더에 **모두** 풉니다. 기존 버전을 덮어쓰지 마세요.
2. **Lab-Offline-Trainer.exe** 또는 **Start.cmd**를 실행합니다. 실행판에는 Node.js나 Python을 별도로 설치할 필요가 없습니다.
3. 처음에는 **바로 연습**으로 장비와 경로를 고르고 **실습 시작**을 누릅니다. 안내 연습에서 목표와 성공 신호를 읽은 뒤 사진이나 프로그램 화면을 직접 조작하세요.
4. 현재 단계가 끝나면 **다음**을 누릅니다. 중간에 멈추려면 **저장 후 나가기**, 다시 시작할 때는 같은 경로의 **이어 하기**를 선택합니다.
5. 손동작만 반복하려면 **조작 연습**을 여세요. 노브 테두리를 돌리거나 가운데를 위아래로 끌고, 휠로 미세 조정합니다. 관찰창에서는 기준점이 어떻게 움직이는지 확인하세요.

## 장비 5종과 정규 실습 7개 경로

| 장비 | 경로와 단계 수 | 화면에서 확인할 것 |
| --- | --- | --- |
| VPS 진공 챔버 | VPS 47단계 | 배기, 시료와 탐침의 접촉, Keithley 측정, 회수와 종료 분기 |
| AFM | XE / XEP 39단계 | 캔틸레버 끝의 위치와 홈의 선명도, Approach, 스캔 |
| E-beam 증착기 | 공동실험실 78단계 · 제작 공정 50단계 | 스위치 위치, 가상 계기, 전류와 출력 비율의 단위 차이 |
| Raman | RAON-Spec 36단계 | 시료의 V자 홈으로 위치, 가는 선으로 초점, 시야 크기로 배율 확인 |
| E-beam lithography | Elphy 45단계 · DrawBeam 40단계 | 정렬, 노광 조건, 쓰기 진행과 완료 상태 |

EBL에서 연구실 순서를 익힐 때는 **연구실 Elphy**를 선택하세요. 첫 화면에서 왼쪽 MiraTC와 오른쪽 Elphy의 역할을 차례로 확인하면 **2 / 2**가 되고 다음 단계가 열립니다. DrawBeam의 Process 화면은 **공개 DrawBeam**으로 연습할 수 있습니다. 두 과정은 같은 교육용 예제를 사용합니다.

## VPS에서 Keithley 4200-SCS 측정하기

**VPS 진공 챔버 → 4200 측정 연습**에서는 가상 시료가 접촉된 상태로 시작합니다. KITE의 주요 기능을 교육용으로 재구성했습니다.

1. 왼쪽에서 **vgs-id**를 선택하고 **Definition**에서 조건을 확인합니다.
2. **Run Test** 또는 **F6**를 누릅니다. **Sheet**에 쌓이는 측정점과 **Graph**의 곡선을 비교하세요.
3. **Status**에서 완료를 확인하고 필요하면 CSV를 저장합니다. **Abort** 또는 **Pause**로 중단하면 이번 연습의 취득값이 지워집니다.

## 내 GDSII로 노광과 현상 비교하기

상단 **GDS 실습**은 정규 과정의 채점 예제와 별개입니다. 내장 예제로 시작하거나 **GDS 열기** 또는 끌어 놓기로 로컬 파일을 읽으세요.

1. 상위 셀과 노광할 **Layer / Datatype**을 선택합니다. 같은 레이어의 서로 다른 Datatype도 따로 선택할 수 있습니다.
2. **마크 정렬**에서 이동 마크와 고정 기준을 한 쌍 지정하면 평행 이동을 맞춥니다. 두 번째 쌍으로 회전을 맞추고 잔차를 확인합니다. 이미 정렬된 도면은 설계 좌표를 그대로 쓸 수 있습니다.
3. 관찰할 부분을 확대하고 양성 또는 음성 레지스트, 상대 노광량 **Dose / D₀**, 노광점 간격 **Pitch**, 퍼짐 **σ**를 정합니다. **보이는 영역 모의 노광** 후 **현상 결과 보기**를 누릅니다.
4. 밝은 개구 영역과 설계 대비 초과·미달 영역을 확인하세요. **현재 결과를 A로 고정**한 다음 Dose 또는 Pitch 하나만 바꿔 다시 현상합니다. 비교선을 움직여 같은 위치의 차이를 확인하고 결과를 CSV로 저장할 수 있습니다.

바이너리 GDSII 파일은 최대 128 MiB까지 읽습니다. BOUNDARY, BOX, 폭이 있는 PATH, 셀 참조와 배열을 지원합니다. 문자, NODE, 폭이 0인 경로는 노광에서 제외됩니다. OASIS와 압축 파일은 지원하지 않습니다. 확대 수준에 따라 작은 도형이 생략될 수 있으므로 해상도 경고를 확인하세요.

## 기록과 백업

- **바로 연습**의 진도는 해당 PC의 공용 기록에 저장됩니다. 개인별 기록과 실전 평가에는 프로필과 4~12자리 숫자 PIN을 사용하세요.
- 기본 저장 위치는 실행 파일 옆의 `Lab-UserData/`입니다. 앱을 종료하고 폴더 전체를 백업하세요. 새 버전에서는 백업 복사본으로 재개 여부를 확인하세요. 절차 버전이 달라진 경우 재개가 제한될 수 있습니다.
- GDS 파일은 PC 안에서 읽고 계산하며 원본을 덮어쓰지 않습니다. 배포 ZIP에는 연습용 예제만 내장되어 있습니다. 기록 폴더와 직접 내보낸 결과는 따로 보관하세요.

## 소스로 실행하고 패키징하기

**Lab-Offline-Trainer-Source** ZIP을 푼 뒤 `app/`과 `tools/`가 있는 폴더에서 PowerShell을 엽니다. Node.js와 npm이 필요합니다. 실행판과 같은 Windows x64 Electron 44.7.0을 사용합니다.

```powershell
npm install --prefix .dev-tools --no-save --package-lock=false electron@44.7.0
node .\tools\check.cjs
$env:VPS_DATA_DIR = Join-Path (Get-Location).Path '.dev-data'
$env:ELECTRON_RUN_AS_NODE = ''
& .\.dev-tools\node_modules\electron\dist\electron.exe .\app
```

앱을 종료한 뒤 아래 명령으로 실행 폴더를 만듭니다. 별도로 설치한 Electron을 쓰려면 `ELECTRON_DIST`에 해당 `dist` 폴더를 지정하세요. 기존 `release/Lab-Offline-Trainer/` 폴더가 있으면 먼저 백업해 다른 위치로 옮기세요.

```powershell
Remove-Item Env:VPS_DATA_DIR -ErrorAction SilentlyContinue
node .\tools\package.cjs
& .\release\Lab-Offline-Trainer\Lab-Offline-Trainer.exe
```

`tools/check.cjs`는 앱 파일 목록과 스크립트 문법, JSON, 내장 GDS 예제의 레이어를 검사합니다. 앱에 파일을 추가한 경우 `tools/files.json`에도 경로를 등록하세요.

## 사용 범위

이 앱은 실제 장비와 연결되지 않습니다. 관찰 영상 일부는 교육용 재구성이며 전류, 스펙트럼과 현상 결과는 모의 계산값입니다. GDS 실습은 노광점의 퍼짐과 임계값을 이용해 조건에 따른 변화를 비교합니다. 실제 공정의 선폭이나 적정 노광량을 예측할 수 없습니다. 장비에서 작업하려면 최신 현장 SOP, 안전 교육, 실기 확인과 담당자 승인이 필요합니다.
