# HCI / HRI 독립 검토 (Round 1)

검토일: 2026-11-30. 다른 Reviewer의 의견을 읽기 전에 작성. 본 문서는 연구 설계 검토이며 문헌 완전 검증 또는 연구 결과 보고서가 아니다.

## 실제 확인한 근거

| ID | 자료 및 접근 URL | 직접 확인 내용 | 확인 수준 / 한계 |
|---|---|---|---|
| H1 | [Co-existing-With-A-Drone](https://github.com/RobinBretin/Co-existing-With-A-Drone), [README](https://raw.githubusercontent.com/RobinBretin/Co-existing-With-A-Drone/main/README.md) | 저장소 작성자가 자신의 연구 “Co-existing With Drones: A Virtual Exploration of Proxemic Behaviours and Users’ Insights on Social Drones”의 공개 데이터 아카이브라고 설명한다. README는 IPQ, RoSAS, demographics 및 proxemic 데이터를 설명한다. 후자는 height condition, framing condition, 참가자/드론 xyz, 거리, 참가자 속도, 시간을 포함한다. | 연구 관련 저장소 README 직접 확인. 논문 원문·출판연도·DOI·표본수·효과크기·동료심사 여부 미확인. README상 자료 설명은 실제 데이터 품질 검증과 다르다. |
| H2 | [VR_Social_Drones_Proxemics](https://github.com/RobinBretin/VR_Social_Drones_Proxemics), [README](https://raw.githubusercontent.com/RobinBretin/VR_Social_Drones_Proxemics/main/README.md) | README가 “Harnessing Social Cues in Human–Drone Interaction: A Virtual Reality Proxemic Exploration” 연구를 위한 Unity 프로젝트라고 명시한다. | 연구 관련 저장소 README 직접 확인. Cue 종류·결과·출판서지·구현 실행 여부 미확인. 유사 연구가 존재할 가능성을 보여 주며 A2와의 정확한 중복은 원문 확인이 필요하다. |

검색: GitHub repository search에서 정확 제목/핵심 구문 검색. “Co-existing with Drones” 1건 및 “Social Drones” 검색 결과에서 H1/H2 발견. “Mapping Safe Zones”, “Aerial Flight Paths for Communication”, “Preferred Distance” + drone은 저장소 검색 결과가 0건이었다. 이는 논문 부재를 의미하지 않는다. “Above and Beyond” + drone의 비학술 보험 저장소는 제외했다.

접근 실패: `https://arxiv.org/abs/2409.01768`, Crossref works 제목 검색, OpenAlex works 제목 검색 모두 HTTPS CONNECT 403 Forbidden. 오류는 해당 자료원의 미존재가 아니라 현 네트워크 접근 제한이다. Social Drones: A Review and Research Agenda, Above and Beyond, Preferred Distance, Mapping Safe Zones 및 Aerial Flight Paths의 서지/본문/후속·인용 연구는 검증하지 못했다. 요청서의 연도는 확정 서지로 인용하면 안 된다.

## 독립 심사

### A1 — Proceed with Major Revision (조건부)

- 강점: 연구자의 Unity/VR, 행동실험, Python 모델링 경험과 직접 연결되며 하드웨어 없이 최소 실행 가능하다.
- 주요 우려: H1은 고도·framing과 3차원 위치/거리 기록이 이미 연구 자료에 포함됨을 보여 준다. 고도별 선호 거리나 3D 시각화 자체는 충분한 신규성 근거가 아니다. 전 방향·고도·속도·개인화 동시 추정은 참가자 부담과 모델 식별 가능성 문제를 낳는다.
- 수정 RQ: “동적 통과 상황에서 소량의 개인 보정 데이터가 집단 모델에 비해 **새로운 통과 궤적**의 불편감과 회피 행동 예측을 개선하는가?”
- 최소 범위: 하나의 드론, 고정된 기체/음향 표현, 소수의 높이와 접근 방향, 고정 속도에서 시작. spherical/ellipsoidal model 및 hierarchical regression을 비교하고 복잡한 모델은 근거가 있을 때 추가한다.
- 필수 실험: 동일 참가자의 보정용/평가용 궤적 분리, 별도 참가자 일반화 평가, 개인별 보정량 학습곡선, rating과 보행 편위의 수렴/불일치 확인. 불편감은 연속 또는 ordinal 응답으로 측정하되 stop distance와 혼동하지 않는다.
- 탈락 가능 사유: 이미 존재하는 모델 재현, 개인화 효과의 데이터 누출, VR 결과를 실제 안전 거리로 해석.
- Go 조건: 원문 중복 검토 및 파일럿에서 단순 집단 모델 대비 개인화 평가를 식별할 수 있는 분산·신뢰도 확보. 효과가 없으면 개인화 우월성을 주장하지 않고 비용 대비 한계 결과의 가치 재평가.

### A2 — Proceed with Major Revision; A1 공통 플랫폼 활용

- 강점: 기체 방향과 이동 방향을 분리할 수 있는 드론의 특성을 다룰 수 있다.
- 주요 우려: H2는 VR, social cues, proxemics의 직접적 선행연구 후보이다. “cue가 거리를 줄이는가”만으로 시작하면 반복 연구 위험이 높다. Cue 효과에는 시각적 복잡성, 정보량, 학습, 신뢰성 차이가 혼재한다.
- 수정 RQ: “기체 방향–이동 방향 불일치 상황에서 예정 이동방향 cue가 예측 정확도와 회피 행동에 미치는 영향은 무엇이며, 잘못된 cue에서 그 관계가 어떻게 달라지는가?”
- 최소 범위: no cue / motion-direction cue의 핵심 비교와 방향 일치/불일치. 신뢰성 조작은 별도 후속 블록 또는 실험으로 분리하여 대규모 요인설계를 피한다. Trajectory cue 및 cue timing 전체 탐색은 연기.
- 필수 실험: 동일 궤적의 조건별 비교, cue 이해도 manipulation check, 예측 정확도/반응시간과 회피 행동의 별도 분석, 학습·순서 통제. 잘못된 cue 평가에서는 VR만 사용하고 사후 설명한다.
- Go 조건: H2 원문 대비 정보 정의·조작·행동 결과의 차이가 명확할 것. 겹치면 A1의 제한적 확장으로 통합하거나 독립 연구 보류.

### A3 — Defer; 핵심 원문 확인 뒤 축소

- 강점: 개별 비용의 단순 합이 다중 드론 상황을 설명하는지 검증하는 계산적 질문은 유용하다.
- 주요 우려: 필수 출발 논문 Mapping Safe Zones의 본문을 확인하지 못했으므로 신규성 결론을 내릴 수 없다. 대수·배치·고도·중첩·가림·소음 전부를 조작하는 설계는 실행 불가능에 가깝다.
- 수정 RQ: “드론 수와 최근접 거리가 같은 두 드론 통과에서 동시성에 따른 반응 차이가 단일 드론 비용의 합/최대로 설명되는가?”
- 최소 범위: 2대, 고정 고도/거리, 동시 대 순차 통과. 단일 드론 반응과 matched exposure 비교. 전후방 배치나 가림은 다음 연구로 분리.
- 필수 실험: nearest/max/additive/saturating model과 interaction model의 held-out 조건 예측 비교. 최대 불편감과 누적 불편감 구분. 시야 변화, 노출시간, 음향 에너지의 동시 변화 기록/통제.
- Go 조건: 핵심 문헌과의 차이 확인, 같은 단일 드론 모델로도 설명 가능한 현상인지 파일럿 확인. 상호작용 모형의 추가 복잡성이 일반화 오차를 개선하지 않으면 새 상호작용 비용을 주장하지 않는다.

### B1 — HCI 독립 기술 검증은 가능; 본 리뷰는 Robotics 신규성 판정 보류

인간이 없는 benchmark에서 throughput을 높였다는 사실을 인간 친화성 증거로 해석하면 안 된다. 하향풍과 실제 수직 분리가 무시된 층 이동의 효율 향상은 실제 안전성 증거가 아니다. B1은 별도 baseline benchmark로 먼저 feasibility를 확인하고 A1과 전면 병렬 연구를 시작해 소규모 연구자의 역량을 분산하지 않는 편이 타당하다.

### B2 — Defer (A1 측정/모형 외적 타당성 이후)

A1에서 학습한 cost를 objective와 평가 점수 양쪽에 사용하면 순환 검증이다. 새 참가자와 미사용 궤적으로 계획 결과를 평가하고, 인간 불편감·회피행동과 임무 성능을 함께 보고한다. 심리적 비용은 물리적 clearance 및 추락/접촉 제약을 대체하지 않는다. 초기 B2는 trajectory planning만 평가하고 cue 공동 최적화는 별도의 효과와 알고리즘 필요성이 확인될 때 진행한다.

## 추가 후보와 공통 주의

추가 후보는 “수직 가림/시야 이탈 후 재등장에 대한 드론 이동 예측”으로 제한하여 탐색할 수 있다. 3D 특징과 연결되지만 신규성은 미검증이므로 A2 대체 가설 수준으로 유지한다. Handover는 VR에서 접근·제시 위치/시점 선호를 다루는 인간 실험과, 물체 전달 동역학·접촉 안전을 다루는 하드웨어 연구를 분리해야 한다.

어떤 A 연구도 VR의 거리·반응 측정만으로 실제 드론 소음·하향풍·상해 위험에 대한 타당성을 주장할 수 없다. 실제 검증을 추가한다면 통제된 환경의 경량 보호기체로 최소 trajectory 조건을 비교하고 별도 안전·윤리 승인을 전제로 한다. 현재 인간 실험 또는 모집은 수행하지 않았다.

## PI에 대한 권고

첫 착수는 A1의 **문헌 차별화 확인 + 측정/개인화 파일럿 설계**로 제한한다. B1은 작은 baseline 재현을 독립적인 범위 점검으로 허용하되 두 연구의 본 실험을 동시에 약속하지 않는다. A2는 H2를 우선 비교한 뒤 A1 확장/독립 논문 여부를 결정한다. A3와 B2는 조건부 후속 후보이다. 확인되지 않은 문헌 때문에 “가장 신규성이 높다”, “SCI 게재 가능성이 높다”는 순위는 현재 근거가 없다.

재현용 원격 HEAD 조회도 성공했다: H1 `5638574502a712bf8897477f9f34fdfd712d1a8a`, H2 `09f47b432d4997969d90b6fce9ad40ed474ca93d`. 해당 커밋의 README를 사용하는 고정 링크로 향후 인용을 유지할 수 있다. 이는 저장소 실행·데이터 검증을 의미하지 않는다.

## Round 2 — 상호 검토와 반론

Robotics 및 Methodology의 Round 1 문서를 읽고 검토했다. 단순 baseline 우선, 개인화의 참가자/조건 분리, A3·B2 후속화에는 동의한다. Robotics의 B1 독립 착수 가능성은 인정하지만, 이는 “작은 baseline audit를 병행 가능”이라는 뜻으로 한정하며 개인 연구자가 두 개의 본연구를 동시에 완료할 수 있다는 판단은 아니다.

A2에서 Robotics는 no cue / direction / short trajectory의 세 조건을, Methodology는 no cue / orientation / direction의 세 조건을 권고했다. 내 최초 권고는 no cue / direction의 두 조건이다. 이는 남아 있는 설계 선택이다. 두 조건은 실행 부담은 작지만 cue 존재/현저성과 정보 종류 효과가 혼재할 수 있다. 따라서 **정보 종류의 인과 효과**가 최종 주장이라면 기체 전방 표시 또는 비정보성 시각표시 같은 비교군을 추가해야 한다. 반대로 최소 연구의 주장을 “표시 전체 효과”로 제한한다면 두 조건부터 시작할 수 있다. Trajectory cue는 정보량 차이가 크므로 첫 연구에서 제외하는 편을 지지한다.

A1 전체 개인화 결과가 A2의 필수 선행조건이라는 해석은 수용하지 않는다. A2에는 궤적·로그·VR 자극 플랫폼을 공유할 실무적 의존성만 있으며, A1 모델이 성공하지 않아도 별도의 좁은 인과 질문으로 진행 가능하다.

## Round 4 — PI 수정 소개본 재심사

`/workspace/Human_Centered_UAV_Path_Planning/research_brief.md`를 재검토했다. A1의 미관측 조건 예측, A2 범위 축소, A3 조건부 확장, B2 외부 평가, VR/실물의 주장 범위 구분 및 미검증 문헌 표시를 수용한다. **연구 소개본으로 조건부 적합**이며 연구 기획 전체의 완료나 신규성 확정에 대한 승인이 아니다.

제안하는 두 가지 구체 수정:

1. A2의 “방향 예측 정확도·응답시간을 주지표”는 두 primary outcomes처럼 읽힌다. 정확도를 주지표, 응답시간을 보조지표로 명시하거나 두 주지표의 다중검정 계획이 필요하다. cue 유무만 비교하면 정보 효과가 완전히 분리되지 않으므로, 시각적 비교군 추가 또는 주장 범위 제한도 간단히 명시하면 좋다.
2. A3 최소 설계에서 “시간 중첩과 시야 내 배치를 조절”하면 처음 권고한 한 요인 설계보다 범위가 넓어진다. 처음에는 배치를 고정하고 시간 중첩만 바꾸며, 배치 변화는 미관측 일반화 검증 단계로 옮기는 편이 명확하다.

잔여 불확실성: 필수 원문, 후속·인용 문헌, 실제 효과크기, 학술지 등재정보. 핵심 논문 접근 차단 상태를 해소하지 않은 채 최종 Go/No-Go의 확정 판단으로 승격할 수 없다.
