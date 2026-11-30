# Robotics / AI 독립 검토 — Round 1

검토일: 2026-11-30 (Asia/Seoul). 다른 Reviewer의 의견을 읽지 않고 수행. 이 문서는 연구 기획 심사이며 실험 성과나 신규성 확정 보고가 아니다.

## 직접 확인한 근거

아래 항목은 저자/연구실의 공식 코드 저장소에서 확인했다. 논문 원문을 읽었다는 의미는 아니며, 성능 수치·보장 조건·샘플 수는 검증하지 않았다. Crossref 및 arXiv 접속은 네트워크 프록시 403으로 실패했다. 출판사 메타데이터 교차검증은 미완료다.

| ID | 확인한 서지 및 링크 | 확인 범위 | 연구 해석 및 신규성 중복 위험 |
|---|---|---|---|
| R1 | Jesus Tordesillas, Jonathan P. How. **MADER: Trajectory Planner in Multi-Agent and Dynamic Environments**. 공식 BibTeX의 연도 2021, IEEE Transactions on Robotics. [공식 저장소](https://github.com/mit-acl/mader), [확인한 README](https://raw.githubusercontent.com/mit-acl/mader/master/Readme.md). DOI 미검증. | 저장소는 T-RO 게재 수락을 표기. ROS, Gurobi, CGAL/GLPK 의존성; NLOPT 대안 안내. | 다중 드론 동적 환경 궤적 계획 자체는 신규 주장 불가. B1은 높이 제한·병목·지속 임무가 기존 접근에 추가로 만드는 실패를 먼저 보여야 함. |
| R2 | Kota Kondo, Jesus Tordesillas, Reinaldo Figueroa, Juan Rached, Joseph Merkel, Parker C. Lusk, Jonathan P. How. **Robust MADER: Decentralized and Asynchronous Multiagent Trajectory Planner Robust to Communication Delay**. ICRA 2023, pp. 1687–1693. DOI **10.1109/ICRA48891.2023.10161244**. [공식 저장소](https://github.com/mit-acl/rmader), [README](https://raw.githubusercontent.com/mit-acl/rmader/master/Readme.md). | 공식 BibTeX 확인. 별도의 RA-L 관련 preprint 제목은 **Robust MADER: Decentralized Multiagent Trajectory Planner Robust to Communication Delay in Dynamic Environments**, arXiv:2303.06222 (2023); ICRA와 제목/저자 목록을 혼합하지 말 것. Ubuntu 20.04/ROS Noetic 및 Gurobi 요구 명시. | 통신 지연 강건성도 이미 연구됨. 단순 지연 실험 추가는 차별성 부족. 물리적 가용 높이와 상호 회피 가능성의 결합이 후보일 뿐 미검증. |
| R3 | Jiaoyang Li, Andrew Tinka, Scott Kiesel, Joseph W. Durham, T. K. Satish Kumar, Sven Koenig. **Lifelong Multi-Agent Path Finding in Large-Scale Warehouses**. AAAI 2021 (공식 README의 full paper 표기; 최종 서지/DOI 미검증). [RHCR](https://github.com/Jiaoyang-Li/RHCR), [README](https://raw.githubusercontent.com/Jiaoyang-Li/RHCR/master/README.md). | h 시점마다 w 구간의 충돌을 해결하는 rolling-horizon 방식; WHCA/ECBS/PBS 선택 지원; Boost/CMake; USC Research License. AAMAS 2020 extended abstract와 구분. | B1의 lifelong 임무와 교통 처리량 비교에 직접 관련. 2D 이산 경로를 3D 동역학 궤적과 동일한 문제처럼 비교하면 불공정. |
| R4 | Zhefan Xu, Xinming Han, Haoyu Shen, Hanyu Jin, Kenji Shimada. **NavRL: Learning Safe Flight in Dynamic Environments**. IEEE Robotics and Automation Letters 10(4), 3668–3675 (2025). DOI **10.1109/LRA.2025.3546069**. [공식 저장소](https://github.com/Zhefan-Xu/NavRL), [README](https://raw.githubusercontent.com/Zhefan-Xu/NavRL/main/README.md). | 공식 BibTeX 및 preprint arXiv:2409.15634 확인. 사전학습 모델/빠른 Python 데모/ROS 배포 안내. Isaac Sim 2023.1.0-hotfix.1 요구, 대규모 훈련 예시는 RTX 4090 명시. | 최신 동적 비행 회피 비교 후보. 대규모 RL 재훈련은 초기 필수로 두지 말고, 관측/행동 인터페이스와 제약을 맞출 수 있을 때 사전학습 모델 평가. |
| R5 | Abhijat Biswas, Allan Wang, Gustavo Silvera, Aaron Steinfeld, Henny Admoni. **SocNavBench: A Grounded Simulation Testing Framework for Evaluating Social Navigation**. 공식 README BibTeX는 arXiv:2103.00047 (2021). [공식 저장소](https://github.com/CMU-TBD/SocNavBench), [README](https://raw.githubusercontent.com/CMU-TBD/SocNavBench/master/README.md). | 실제 보행 데이터에서 구성한 시나리오와 지도 제공을 확인. THRI 논문 PDF 링크가 있으나 최종 저널 서지/DOI는 미검증. | B2의 독립적인 평가 설계 참고. 지상 2D 인간 궤적은 항공 로봇에 대한 실제 인간 반응 데이터가 아니므로 인간 편안함의 검증 자료로 바로 대체 불가. |

원문 접근 실패: https://arxiv.org/abs/2010.11061, Crossref 제목 검색. GitHub API는 403; GitHub 웹과 raw 콘텐츠는 접근 가능. GitHub 웹 저장소 검색에서 Safety-aware/UAV, Nonlinear Model Predictive Control/Handover, Low-altitude/Cooperative Delivery 조합을 확인했으나 요청된 논문의 정확한 서지를 확인하지 못했다. 이는 문헌 부재의 증거가 아니다. **Safety-aware Predictive Motion Planning for Close-range Human-UAV Collaboration (2026)**, **Nonlinear Model Predictive Control for Human-Robot Handover with Application to the Aerial Case (2022)**, **Evaluation of Socially-Aware Robot Navigation (2022)**, 최신 low-altitude cooperative delivery 연구는 미검증 상태로 유지한다.

## 연구별 독립 심사

### A1 — Proceed with Major Revision

- 강점: 개인화가 단순 집단 평균보다 언제 유용한지라는 검증 가능한 모델 질문이 있다.
- 주요 우려: 3D 시각화 자체는 계산 모델 기여가 아니다. 동일 참가자의 인접 궤적을 무작위로 나누면 공간 상관으로 예측 성능이 과장된다. 불편감과 충돌 위험의 척도를 합치면 모델 해석이 무너진다.
- 최소 RQ: **Does low-data personalization improve discomfort prediction for held-out trajectories beyond population and geometric models?**
- 필수 비교: 거리만 사용한 기준, 이방성 타원 모델, 계층 모델. 먼저 단순 계층 회귀로 개인별 보정 효과를 평가하고 필요할 때만 GP/GAM 확장.
- 최소 실험: 개인화 전/후 예측 오차, 개인별 보정 데이터 수에 따른 learning curve, 참가자 간 일반화와 동일 참가자의 미관측 궤적 일반화를 분리.
- 보류 기준: 독립 궤적에서 개인화 이득이 실질적으로 미미하면 집단 모델의 적용 범위 연구로 수정. 원문 중복검토 전 신규성 확정 금지.

### A2 — Proceed with Major Revision

- 강점: 기체 yaw와 실제 이동 방향의 불일치는 드론의 행동 예측 질문을 구체화한다.
- 주요 우려: Cue에 경로 정보가 더 많이 들어가서 당연히 예측이 쉬워진 결과와 새로운 인간 행동 원리를 구별해야 한다. 기하학 경로가 바뀌면 Cue의 인과 효과를 분리할 수 없다.
- 최소 RQ: **How does intent-cue accuracy affect trajectory prediction and avoidance under yaw–velocity mismatch?**
- 필수 비교: 같은 궤적, no cue / 방향 cue / 짧은 trajectory cue; 잘못된 cue는 별도 후속 실험으로 제한. 방향 불일치와 정보량 통제.
- 판단: A1 전체 개인화를 기다리지 않고 동일 시나리오 기반 독립 연구 가능. Cue가 편안함을 개선해도 물리적 이격 제한 불변.

### A3 — Defer

- 강점: 비용의 비가산성은 개별 드론 모델과 구분되는 가설.
- 우려: 대수·거리·배치·고도·소음·동시성 전체 요인 설계는 과대. 기존 Safe Zones 연구 원문과 후속 연구 미검증 상태에서 진행 결정 불가.
- 최소 RQ: 두 드론, 고정 거리/속도에서 동시 대 순차 통과의 최대/누적 불편감이 max/additive 기준으로 설명되는가?
- 필수 검증: A1 단일 드론 조건의 calibration 자료와 별도 다중 드론 평가자료. interaction 모델은 홀드아웃 예측력으로 정당화.
- Go: 주요 경쟁 연구와 겹치지 않고 단순 합/최대 기준의 반복 가능한 실패가 있을 때. 그렇지 않으면 B2 평가 조건에 통합.

### B1 — Proceed with Major Revision; 우선은 failure benchmark

- 강점: A1 데이터 없이 독립 추진 가능. 고도 자유도가 매우 적을 때 수직 전환의 비용과 이득이 역전되는 조건은 분명한 실험 문제.
- 주요 우려: “adaptive altitude + cost term”만으로 알고리즘 논문 가치 부족. 3D MADER와 이산 2D MAPF 간 입력정보·계산예산·동역학 차이를 숨기면 안 됨. 다운워시를 단순 원거리 구로 근사했다면 물리적 타당성 범위를 제한해야 함.
- RQ: **Under what height, demand, and clearance regimes do altitude transitions improve lifelong multi-UAV bottleneck throughput?** 이후 실패 원인에 맞춰 최소 알고리즘 제안.
- 시작 비교: (i) 단일고도 예약 방식, (ii) 고정 복수 고도 예약 방식, (iii) 시간 확장 그래프의 고도 전환 허용 방식. 예약 충돌은 정점/간선 swap/동시 수직 전환/유한 크기 충돌을 모두 검사. RHCR은 이산 상위계층 후보, MADER/RMADER는 연속 궤적 검증 단계 후보. 공식 3D 회피 구현이 없는 2D RVO2를 이름만 ORCA 3D로 부르지 않음.
- 환경: 양방향 병목 통로 1종에서 시작, 후속으로 교차로. 이용 가능한 높이를 안전 수직 이격으로 정규화. 동일 작업 도착률·paired seeds·최대 속도/가속도·예약 horizon·계산시간 제한·임무 수. 과포화 상태와 정상 상태 분리.
- 지표: collision/clearance 우선, throughput·완료시간·대기시간·starvation·deadlock timeout·고도 전환수·계산시간 분포. 성공한 실행만 모아 시간 계산하지 말고 실패를 함께 보고.
- Go: 동일 안전 조건에서 반복 가능한 baseline 실패 또는 상충관계가 나타나고 그 원인이 정책과 연결될 때. No-Go: 더 강한 기존 baseline 튜닝으로 사라지거나 단순 구현 버그 때문이면 새 알고리즘 개발 중단.
- 최소 출판 수준: 1개 병목의 데모가 아닌 환경/도착률/고도/밀도 일반화, 기존 방법 비교, 실패 분석, 독립 평가 시드, 동역학 재생 검증. 새 알고리즘 없이도 강한 벤치마크 기여 가능성은 있으나 게재 보장 아님.
- 구현 부담: Python 이산 예약 기준은 낮음; ROS1+Gurobi MADER/RMADER 재현은 중상. 상용 solver 라이선스 필요성을 비용 없는 개인 연구 환경과 별도 확인.

### B2 — Defer as standalone algorithm paper; staged integration

- 강점: 인간 데이터와 자율 계획을 연결하는 장기 목표가 명확함.
- 주요 우려: 학습 비용을 최소화한 뒤 같은 비용 감소로 성과를 주장하면 순환 평가. 단순 목적함수 추가는 새로운 planner라고 하기 어려움. Cue 공동 최적화는 현재 범위를 크게 초과.
- 최소 RQ: **Does an empirically learned discomfort model improve independent human outcomes without degrading physical safety or task completion?**
- 필수 비교: collision-only / fixed-clearance / heuristic anisotropic social cost / learned model; 동일 planner 및 안전 제약을 고정하고 cost만 교체. 별도 참가자 또는 독립 행동 실험에서 불편감·회피·예측 지표 평가. planning latency와 성공률 병기.
- Go: A1 모델이 홀드아웃 예측과 불확실성 calibration을 통과하고, 단순 이격/타원 heuristic보다 독립 참가자 결과를 개선할 때. 불충족 시 통합 데모로 보고, 독립 논문 분리 보류.
- 알고리즘 기여 후보: 불확실한 인간 모델 아래의 제약/성능 tradeoff. 그러나 기존 risk-sensitive social navigation과의 차별성을 별도 확인해야 함.

## 공통 기술 범위

Unity/VR는 인간 자극 및 추적용, Python은 분석 및 예약 기반 기준용으로 시작. 좌표계/단위/시간/seed/조건 ID/드론 위치·속도·yaw/인간 head-body pose/Cue 시작시간/응답을 명시해 기록한다. 물리 충돌 하드 제약과 심리 비용을 분리한다. 동역학 없는 실험은 kinematic simulation이라고 표기하고 안전 보장을 주장하지 않는다. Isaac Sim/PX4/실기체는 초기 필수가 아니다.

## 최종 독립 권고

A1을 주 연구, B1을 작은 baseline 실패 탐색으로 제한하여 병행할 수 있다. 한 명의 연구자라면 두 개의 완전한 플랫폼을 동시에 구축하지 않는다. A2는 A1 자극 플랫폼 재사용 후 별도의 좁은 인과 질문으로 진행. A3는 문헌/비가산성 근거가 확보될 때까지 보류. B2는 통합 검증으로 시작하고 독립 논문 여부는 데이터와 추가 신규성 근거로 결정. 논문별 SCIE/JCR 상태나 채택 가능성은 이 검토에서 확인하지 않았다.

## Round 2 — HCI 및 Methodology 검토와의 대조

다른 두 Reviewer의 Round 1을 읽은 뒤 작성했다. A1의 외삽/데이터 누출 우려, B1의 benchmark 우선 접근, A3/B2의 조건부 보류는 일치한다. HCI 검토에서 확인한 별도 Social Cues Unity 연구는 A2 중복 위험의 직접 근거로 수용한다. 단, README 존재가 동일 효과/실험의 존재를 입증하지는 않으므로 본문 차이를 확인하기 전 반론 또는 신규성 결론은 보류한다.

**남는 선택 차이:** A2의 최소 조건 수에 관해 HCI는 2 cue(no cue/motion direction), 방법론은 3 cue(no cue/body heading/motion direction)를 제안한다. Robotics 관점에서는 처음 제시한 trajectory cue까지 포함할 필요가 없다고 수정한다. 단순 feasibility에는 2 cue가 충분하나, “이동 정보가 단순한 기체 전방 표시보다 우월하다”는 확증 주장에는 body-heading 대비가 필요하다. PI가 선택한 2 cue 설계는 허용하되 주장도 그 두 조건의 효과로 제한해야 한다. 신뢰성 오류와 trajectory cue는 후속으로 미룬다.

**B2 평가 보완 수용:** Methodology의 효율 허용폭/Pareto 비교는 중요하다. 추가 우회만으로 불편감을 낮춘 planner가 더 좋은 인간 모델을 가진 것처럼 보이지 않도록 임무시간 또는 경로 길이의 tradeoff를 함께 비교해야 한다.

**우선순위의 해석:** A1 → A2 → B2를 연구 설명 순서로 사용할 수 있지만 A2는 A1 개인화 모델의 완성을 필요로 하지 않는다. B2 역시 Cue를 고정하면 A2 전체 완료 없이 A1의 검증된 모델로 착수 가능하다. 기술적 필수 의존성과 권장 작업 순서를 구분하는 것이 바람직하다.

## Round 4 — PI 수정 소개본 재심사

대상: `/workspace/Human_Centered_UAV_Path_Planning/research_brief.md`의 4쪽 구성 초안. **조건부 수용(연구 소개 문서로서)**. 연구 완결성 또는 논문 신규성에 대한 승인으로 해석하지 않는다. 단순 baseline 우선, 독립 인간 평가, 물리 안전 불변, 본실험 병렬 추진 억제, 원문 미검증 표시가 반영되었다.

구체 수정 권고:

1. B1에서 “Lifelong MAPF는 지속적 임무 할당 관점”을 “연속적으로 주어지는 목표에 대한 경로 재계획 관점”으로 바꿀 것. RHCR은 목표 할당 최적화 자체보다 지속적 MAPF 충돌 해결이 핵심이다.
2. B1의 하향풍 관련 이격은 초기 단계에서 “보수적 수직 분리 가정”임을 명시하면 공기역학 모델 검증으로 읽힐 위험을 줄인다. 비교 시 동일 계산시간 예산도 짧게 명시하면 좋다.
3. B2에 “효율 허용폭 또는 편안함–임무시간 tradeoff를 맞춰 비교” 문구를 추가할 것. 동일 안전성만으로 비용장 기여가 식별되지는 않는다.
4. A3 첫 실험에서 “시간 중첩과 시야 내 배치를 조절”은 두 요인으로 다시 커진다. “배치를 고정해 시간 중첩만 조절하고, 다른 배치는 일반화 평가에 사용”으로 축소 권고.
5. A2는 정확도와 응답시간을 모두 주지표로 단정하기보다 하나를 주지표, 다른 하나를 보조지표로 지정하거나 공동 주지표 보정 계획을 명시할 것. No Cue와 Cue의 표시 면적을 같게 만들 수 없으므로 면적/밝기 통제는 표시가 있는 대조조건 사이에 해당한다고 구별해야 한다.

이 수정은 새로운 자료 검증을 대신하지 않는다. 원문·후속 인용연구·정량 효과크기·최신 SCIE/JCR 상태는 계속 미완료이며, 공개 전 최종 소개본이 검증된 연구 결과를 암시하지 않는지 확인해야 한다.
