# 독립 방법론 검토: 움직이는 사람–드론의 예측·의도 전달·경로 계획을 하나의 연구로 검증하기

작성: Methodology Reviewer. 검색·검토일: 2026-12-02 (Asia/Seoul; 실행 환경 UTC 2026-12-01). 1차 검토는 다른 리뷰어의 새 문서를 읽기 전에 수행했다. 아래 설계는 제안이며 인간 실험·비행 실험·학습 성능의 검증 결과가 아니다.

## 1. 단일 논문의 중심 주장과 범위

**작업 제목:** *Action- and Cue-Conditioned Human Motion Prediction for Reciprocal Human–Drone Navigation.*

핵심 시스템은 **계속 이동하는 보행자와 이동하는 드론이 교차·합류 상황에서 서로 반응하는 폐루프**다. 정지 참가자의 거리 평정은 장비/척도 calibration에만 쓸 수 있으며 주요 근거가 될 수 없다. 참가자가 충돌을 피하려고 멈추는 행동은 실제 결과로 기록한다. “moving human”을 유지하려고 멈춤을 금지하거나 멈춘 시행을 제외하지 않는다.

하나의 논문에서 다음 두 질문을 연결한다.

- **RQ1 — Mechanism:** 동일한 교차 상황과 초기 드론 행동에서, 의도 Cue가 보행자의 양보 시점·속도 조정·통과 순서 선택을 어떻게 바꾸는가? 그 반응은 드론의 후보 행동과 Cue를 함께 조건화하지 않는 예측 모형에서 체계적으로 누락되는가?
- **RQ2 — Integrated performance:** 동일한 물리적 제약·센서정보·계산예산에서, 그 반응 모형을 포함한 폐루프 계획이 강한 기존 예측–계획 기준보다 상호 이동 지연/불필요한 양보를 줄이고 인간 경험을 개선하는가?

RQ1은 별도 HCI 논문, RQ2는 별도 로보틱스 논문으로 미리 분리하지 않는다. **반응 변화 관찰 → 교차검증된 모형 → 독립 폐루프 검증**이라는 하나의 증거 사슬이다. 방향 Cue 자체의 효과와 새로운 planner의 효과를 혼동하지 않고, 단순한 조건화 모델 구현만으로 신규성을 주장하지 않는다.

## 2. 실제 확인한 공식 자료와 증거의 한계

현재 학술 출판사 접근 제한을 전제로 접근 가능한 연구실·저자 공식 GitHub를 확인했다. 아래는 저장소 문서/소스 직접 확인이며 논문 본문 전체 확인 또는 성능 재현이 아니다.

| ID | 공식 자료 | 실제 확인 내용 | 이 연구에 대한 해석 및 제한 |
|---|---|---|---|
| M1 | [StanfordASL/Trajectron-plus-plus README](https://raw.githubusercontent.com/StanfordASL/Trajectron-plus-plus/master/README.md), [mgcvae.py](https://github.com/StanfordASL/Trajectron-plus-plus/blob/master/trajectron/model/mgcvae.py) | 제목 *Trajectron++: Dynamically-Feasible Trajectory Forecasting With Heterogeneous Data*; Tim Salzmann, Boris Ivanovic, Punarjay Chakravarty, Marco Pavone. README의 ECCV2020 branch 설명, 모델 표의 `Maps, Robot Future`, `--incl_robot_node`, 소스의 `encode_robot_future(mode, robot_present, robot_future)` 및 조건 입력 연결 확인. | 로봇의 후보 미래에 조건화한 주변 행동 예측이라는 발상은 이미 존재한다. 이를 처음 제안한다고 하면 안 된다. 소스에 해당 입력이 있다는 사실이 UAV–보행자 반응의 인과 모델·일반화·안전성을 입증하지 않는다. 이 문헌의 DOI/논문 본문/수치 재현은 미확인. |
| M2 | [StanfordASL/MATS README](https://raw.githubusercontent.com/StanfordASL/MATS/master/README.md) | *MATS: An Interpretable Trajectory Forecasting Representation for Planning and Control*, Boris Ivanovic, Amine Elhafsi, Guy Rosman, Adrien Gaidon, Marco Pavone; README가 CoRL2020 논문이라고 명시. particle/nuScenes 학습·평가 및 `MATS + Model Predictive Control`의 Julia1.2 구현/노트북 경로 확인. | 예측과 MPC 연결 자체도 기존 연구와 차별화가 필요하다. UAV·Cue 입력 또는 인간 대상 개입 효과가 검증되었다고 해석할 수 없다. 원문·DOI·최종 proceedings 서지 교차검증 미완료. |
| M3 | [NVlabs/adaptive-prediction README](https://raw.githubusercontent.com/NVlabs/adaptive-prediction/main/README.md) | *Expanding the Deployment Envelope of Behavior Prediction via Adaptive Meta-Learning*, Boris Ivanovic, James Harrison, Marco Pavone; 제공 BibTeX의 ICRA2023, arXiv:2209.11820. `full_per_agent_eval.py` online adaptive 평가, `full_uncorrelated_eval.py` offline 평가, calibration notebook 설명 확인. 같은 README가 M1 ECCV2020 서지도 제공. | 배포 중 행동 분포 변화와 예측 적응은 이미 다뤄진 문제다. 본 연구에서는 Cue 및 planner 개입으로 생기는 행동 분포 변화에 대한 구체적 검증이 필요하다. 이 README만으로 intervention robustness 또는 HRI signaling 효과를 주장할 수 없다. |

접근 결과: 위 네 raw 문서/소스 모두 HTTP200. GitHub repository search의 `human robot implicit communication` 및 `action conditioned human prediction`은 HTTP429로 검색 실패했다. 일부 가정한 연구실 저장소 주소는 HTTP404여서 문헌으로 채택하지 않았다. 검색 실패·404를 해당 연구의 부재로 해석하지 않는다. **행동 조건화와 Cue의 인과적 피드백을 직접 다루는 최신 HRI 원문은 아직 충분히 확보하지 못했다.** 최신성/최초성 판정은 보류한다. 이 상태에서 사용 가능한 기여 가설은 드론 환경의 구체적인 상호 적응 메커니즘과 공정한 폐루프 증거이며, 문헌 확인으로 수정될 수 있다.

## 3. 인과 구조와 반드시 분리할 추론

기록할 순서는 `과거 사람/드론 상태 → 후보 드론 계획·표시 상태 → 사람이 관측한 자극 → 사람 반응 → 다음 드론 재계획`이다. Cue가 행동을 바꾸고, planner가 그 바뀐 행동을 관측하여 다시 움직이므로 장기 궤적은 상호 적응의 결과다.

- **조건부 예측은 인과적 반응 함수와 같지 않다.** 로그에서 학습한 `p(H_future | history, drone_plan, cue)`는 특정 planner가 특정 사람 상태에서 선택한 행동에 조건화된 분포다. 사람의 숨은 의도·현재 위험·지도 등에 의해 행동 선택이 교란될 수 있다.
- RQ1에서는 안전한 사전 정의 계획군 안에서 Cue와 초기 계획/양보 정책을 무작위 배정한다. 개입 배정과 실제 실행 시각을 기록하고 표준화된 짧은 초기 구간으로 대응을 측정한다. 이후 안전상 경로 수정은 허용하며, 동일 궤적이라는 주장은 수정 전 공통 구간에만 한정한다.
- 같은 드론 궤적을 재생해 Cue 효과를 분리할 수 있지만 그 재생은 인간 반응에 적응하지 않는다. 따라서 이를 폐루프 통합 성능으로 보고하지 않는다. 반대로 폐루프 조건에서는 동일 초기 상태·정책·제약만 맞출 수 있으며 동일한 최종 궤적을 강제하면 안 된다.
- Cue 효과의 평균 또는 planner×Cue 상호작용이 유의해도 전체 작동기전의 mediation이 식별되었다고 표현하지 않는다. 경로·주의·신뢰 변화는 treatment 이후 변수이며 무분별한 공변량 조정은 편향을 만들 수 있다.
- `robot_future` 입력은 후보/이미 발표한 계획이어야 한다. 사후에 실제 실행된 미래 드론 위치를 입력하여 예측하면 정보 누출이다. 실제 미래 인간 위치·목표는 모든 planner에 공개하지 않는다.

## 4. 작은 규모의 통합 실험 설계

### 4.1 개발 자료: 움직이는 교차 과제

한 명의 보행자가 목적지로 걷고 드론도 독립된 목적지로 이동한다. 초기 환경은 하나의 충분히 넓은 교차 구간으로 제한하며 head-on/추월/다중 사람을 동시에 추가하지 않는다. 시간 도착차와 접근 각도는 명시적으로 설정한다. 속도 프로파일·시작 거리·HMD 지연과 눈높이를 기록한다. 동일한 지면 경로를 걷더라도 드론은 허용된 높이 범위 안에서 비행하며 머리 위 통과는 금지한다.

첫 자료는 연구윤리 승인 후 안전한 균형화된 **정책 혼합**으로 수집한다. 한 planner의 행동만 학습하면 다른 planner가 만드는 분포에 곧바로 외삽할 위험이 있다. Cue off/on과 안전한 유지/양보/우회 행동을 충분히 포함하되, 무의미한 임의 궤적 또는 위험한 접근을 생성하지 않는다. Cue는 발표한 계획에 대해 정확하게 동작하며, 오류 Cue는 본 통합 연구의 필수 요인이 아니다.

RQ1 1차 지표는 예를 들어 **보행자의 양보 개시 시각(정의된 속도/진행 기준에 따른 event time)**으로 사전 선택한다. 무양보는 임의의 최대시간으로 대체하지 말고 censoring 또는 별도 통과 전략 범주로 처리한다. 통과 순서·속도 변화·최소 거리·불편감은 별도 결과다. 걷는 도중 매번 방향 퀴즈에 응답하게 하면 주의와 행동을 바꾸므로 주요 보행 trial에서는 피하고, 이해도 확인은 연습/제한된 이동 catch trial로 분리한다.

### 4.2 확증 폐루프 평가: 동일 논문의 2×2 요인 설계

| 조건 | 예측–계획 | Cue |
|---|---|---|
| C00 | 강한 conventional predictor + 공통 MPC | Off |
| C01 | 동일 conventional predictor + 동일 MPC | On |
| C10 | action/cue-conditioned 반응 예측 + 동일 MPC | Off |
| C11 | 동일 반응 예측 + 동일 MPC | On |

`conventional`은 정지 장애물/직선 비행만을 뜻하지 않는다. **속도·불확실성을 반영한 보행 예측과 양보 가능한 social-force/reciprocal 모델 중 사전 benchmark에서 강한 기준**을 공통 receding-horizon planner에 연결한다. 단순 CV/Kalman 모델은 필수 sanity baseline이지만 유일한 대조군으로 쓰지 않는다. 문헌 기반 기준의 정확한 구현·라이선스·동역학 적합성은 후속 확인 사항이다. 동일 참가자의 시험 결과로 baseline을 약하게 고르거나 제안법만 튜닝하지 않는다.

네 조건 모두 동일한 사람 상태 관측, 드론 상태, 지도, 후보 경로, 안전 제약, 목적함수의 비학습 항, 재계획 빈도, 계획 지평선 및 계산예산을 사용한다. conventional 방법도 드론의 현재 위치/속도와 상호 회피 가능성을 볼 수 있어야 한다. Cue의 on/off는 센서정보나 미래 정답을 추가하는 조건이 아니다. **같은 planner 계열 내에서는 Cue만 바꾸고 planner·predictor 가중치는 그대로 고정한다.** Cue 상태를 명시적 입력으로 받는 predictor에는 off도 유효한 입력값이다. 입력을 사용하지 않는 기준에는 그것을 숨겨 유리함을 만든 것이 아니라 그 방법의 가정상 사용하지 않는다고 기록한다.

주된 RQ2 대비는 C11 대 C01(의도 표시가 모두 있을 때 반응 모델의 추가 가치)이다. C01 대 C00은 conventional 시스템에서의 표시 효과, C10 대 C00은 표시 없이 반응 예측의 가치, interaction은 결합효과를 보여 준다. C11 대 C00만 보고 전체 이득을 모델 기여라고 주장하지 않는다.

**RQ2 1차 결과 후보:** 각 주체의 무상호작용 기준 대비 정규화한 *공동 이동 지연* 또는 *상호 불필요한 양보 사건* 중 하나를 사전 선택한다. 인간을 더 많이 양보시켜 드론만 빨라지는 편향을 막도록 사람/드론 지연은 반드시 따로 병기한다. 불편감은 주요 인간 경험의 2차 결과로 두고, 안전 제약 위반·최소 거리·중단·계산시간을 함께 보고한다. 지연 감소와 불편감 개선을 모두 논문의 확증 주장으로 삼으려면 공동 주지표와 다중검정/검정력 계획을 별도로 정한다.

### 4.3 학습 모형 ablation은 사람 실험의 조건 폭증 없이 수행

독립 로그에서 `(history only)`, `(+ drone candidate action)`, `(+ cue state)`, `(+ action×cue interaction)`을 같은 용량/학습 예산으로 비교한다. 단순 계층 회귀 또는 mixture 기반 반응 모형부터 시작하고 복잡 모델은 독립 예측과 runtime 이점이 있을 때만 사용한다. NLL/적절한 proper scoring rule, calibration, 궤적오차를 같이 본다. best-of-K error만 작게 만드는 모델을 채택하지 않는다.

오프라인 ablation은 관측된 행동 아래 예측의 기여를 보여 줄 뿐, **대안 행동의 결과를 맞추는 counterfactual 평가가 아니다.** 로봇 행동 개입으로 생기는 배포 분포에서 제한된 별도 검증이 필요하다. 인간 실험을 8–16조건으로 늘리는 대신 4개 핵심 조건과 사전에 선택한 대표 상황으로 유지한다.

## 5. 상호 적응·분포 변화·정보 누출 대책

1. **분할 단위:** 참가자·session·scenario family를 구분한다. 같은 궤적의 인접 프레임을 train/test로 무작위 분할하지 않는다. RQ1 개발 자료와 RQ2 확증 참가자는 분리하는 것이 가장 명료하다. 자원상 동일 참가자를 써야 하면 그 한계와 순서/기억 영향을 명시하고 외부 평가 근거를 약화하지 않도록 설계를 재검토한다.
2. **배포 분포:** 반응 모형을 학습한 안전한 행동 범위를 문서화한다. planner가 학습 분포 밖 후보를 악용하여 낙관적인 사람 반응을 예측하지 않도록 support/uncertainty 검사와 보수적 fallback을 둔다. 불확실성 점수만으로 causal validity를 보장할 수 없다.
3. **교대 개발:** `균형 정책 로그 수집 → 반응모형 학습 → frozen planner 평가 → 실패분포 확인 → 별도 개발 데이터로 업데이트`를 버전별로 수행한다. 사람과 모델을 같은 trial 중 동시에 계속 학습시키는 것은 초기 연구에서 제외한다.
4. **확증 시 고정:** 최종 predictor와 planner 가중치/규칙을 동결한다. 관측에 따른 매 시점 posterior/state update와 온라인 weight adaptation은 다르다. 후자를 포함하면 별도 요인·washout·배포 위험 검증이 필요하다.
5. **사람의 적응:** 조건 순서를 균형화하고 block/trial index를 기록한다. Cue와 planner를 익히는 carryover는 무작위화만으로 사라지지 않는다. 짧은 표준 연습, 사전 정의된 순서 효과 분석, 피로 휴식을 사용한다. 첫 시행과 안정화 이후 효과는 사전 지정 시 별도 추정한다.
6. **표시의 약속:** Cue가 실제 채택된 단기 계획과 동기화되어야 한다. 표시 latency·계획 변경 시각·유효기간을 저장한다. 안전 재계획으로 약속을 변경하면 Cue를 즉시 갱신/무효화하고 불일치율을 분석한다. '정확한 Cue'가 실제 폐루프에서 어느 시간 범위까지 정확했는지 측정한다.

## 6. 머리 위 비행 금지와 심리적 공간의 분리

모든 조건의 공통 안전 레이어는 비행체의 유한 크기·추적오차·반응지연·가능한 인간 이동을 고려한다. **비행 높이를 사람 키보다 높게 두었다고 머리 위 통과가 허용되는 것이 아니다.** 지면상의 사람 점유 영역을 신체 폭과 오차로 팽창하고, 그 영역 위의 수직 column과 드론 swept volume이 중첩하지 않도록 non-overflight 제약을 적용한다. 실제 제한 높이/여유/제동거리 수치는 장비·역학·윤리 검토 후 결정한다.

이 제약은 planner 입력에 따라 매 시간 검증하며, Cue가 신뢰/편안함을 높여도 완화하지 않는다. 불편감·체감 안전·신뢰는 별도 척도이고 non-overflight 충족만으로 추락·로터·소음·하향풍 안전 전체가 보장되지 않는다. VR의 물리 충돌 계산은 실제 안전 인증이 아니다. 예측 외 움직임·제약 불가능 상황에는 안전한 hover/yield/abort가 필요하며, 과제 중단도 실패/부담 결과에 포함한다.

## 7. 통계·표본수·진행 기준

- 반복측정은 participant random effects와 scenario effects를 반영한다. 양보 시간은 survival/mixed event-time 모델 또는 명확한 유무+시간의 2단계 분석, 연속 지연은 적합한 mixed model, 순서형 불편감은 ordinal mixed model을 후보로 둔다. 실제 분포와 사건 빈도에 맞춰 사전 분석계획을 확정한다.
- 모델 효과·Cue 효과·interaction을 모두 주장하려면 각각 필요한 정밀도를 검토한다. 주효과 power만으로 interaction power를 대신하지 않는다.
- 표본수는 임의로 정하지 않는다. 최소 의미 지연 차이/반응 차이를 정의하고 파일럿의 참가자 분산·반복 상관·무양보/중단 비율과 실제 설계로 power simulation을 수행한다. 시행 수를 늘려 참가자 수 부족을 숨기지 않는다.
- 검증 참가자의 결과를 보고 제안법·baseline·Cue timing을 조절하면 확증 표본이 개발 표본으로 바뀐다. version freeze와 사전 정의 대비가 필요하다.
- **진행:** 안전한 moving–moving 과제가 반복 가능하고, Cue 의미와 실행 계획의 일치가 확인되며, 반응모형이 강한 단순 기준보다 독립 배포조건에서 실용적인 예측/보정 이득을 제공할 때 통합 평가로 간다.
- **축소/중단:** 안전 제약 때문에 선택 가능한 경로가 사실상 하나이면 planner 비교가 식별되지 않는다. Cue 효과가 표현 이해 실패에서만 발생하거나, 이득이 baseline 튜닝 후 사라지거나, 계획 지연이 제어 예산을 초과하면 해당 기여 주장을 수정한다.
- **부정 결과의 처리:** Cue 단독은 유효하지만 conditioned model의 이득이 없으면 그 결과를 동일 연구의 한계/기전 분석으로 보고할 수 있다. 결과를 나눠 두 논문 성과를 미리 약속하지 않는다.

## 독립 판정

**Proceed with Major Revision, 하나의 통합 연구로 한정.** 인간·드론 동시 이동과 상호 적응을 중심에 두고, RQ1에서 얻은 반응 근거를 RQ2에서 같은 안전 레이어와 강한 conventional baseline에 대조해야 한다. 현재 가장 큰 미해결 문제는 최신 HRI signaling·action-conditioned planning 원문 중복 확인, 데이터의 개입 범위, 공정한 conventional 구현, 실제 참가자 세션 및 표본수다. 위 문헌 접근으로 신규성·실험 성능·실제 안전성을 확정하지 않는다.

## Round 2 — HCI·Robotics 독립 검토와의 교차검토

2026-12-02 KST에 `agent_hci.md`, `agent_robotics.md`를 읽었다. HCI가 저자판 원문에서 확인한 *Get out of the way!*의 표시–행동 불일치는 통합 연구의 직접 동기를 보강한다. 그러나 해당 연구는 차량 조향/보행자 지시 화살표이고, 자율 드론의 진행 의도 표시와 다르다. 충돌 감소가 유의하지 않았다는 구분을 보존해야 하며, 표시를 통합하면 안전해진다는 결론으로 전환하면 안 된다. 내가 직접 확인한 예측 코드와 이 HCI 원문은 **서로 다른 연결 고리의 근거**이지 이미 전체 피드백 시스템이 검증되었다는 증거가 아니다.

Robotics가 제안한 robot-future-conditioned 기준은 필요하다. History-only/CV 모델만 이기면 로봇 행동을 반영한 이득과 신호를 반영한 이득을 구별할 수 없다. 다만 모든 predictor를 인간 조건으로 교차하는 것은 부담이 크므로 action-only 대 action+signal을 강한 핵심 비교로 만들고, CV/Kalman·기타 모델은 별도 오프라인/시뮬레이션 benchmark에 두는 편이 적합하다. *driving-interactions*의 nested optimization 소스 확인은 행동 영향 모델 자체의 선행 존재를 보강하지만 정확 논문 서지/효과를 단정하지 않는 리뷰의 판단을 수용한다.

의견 차이: RQ2를 “전체 시스템이 conventional 대비 좋은가”로 정의하면 B11 대 B01의 package 비교가 가능하다. 그러나 “signal-conditioning 때문에 좋아졌다”가 핵심이면 action conditioning과 predictor 학습 여부까지 함께 바뀌는 비교로는 부족하다. PI는 둘 중 어떤 기여를 확증할지 제목·RQ·대비를 맞춰야 한다. 나는 초기 단일 논문에서 **motion-only action-conditioned 기준에 signal을 더한 차이**를 주된 메커니즘 비교로 두고 conventional 기준은 외부 성능 기준으로 유지할 것을 권한다.

## Round 4 — PI `integrated_study.md` 재심사

검토한 초안은 moving–moving, 단일 연구, 데이터 수집→학습→독립 폐루프 평가의 연결을 정확하게 반영했다. 표시 의미, 물리/심리 안전 구분, 일관성 규칙의 공통 적용, frozen model, 학습 분포 밖 fallback, 성공 trial만 남기지 않는 원칙도 수용 가능하다. **Proceed with targeted revisions**로 판단한다. 아래 다섯 항목을 수정하면 해석의 모호성을 상당히 줄일 수 있다.

### 필수 수정 1 — 2×2 요인과 주된 기여의 해석을 맞출 것

§4는 CV/Kalman을 초기 기준으로, §7은 '강한 기준'으로 표현한다. 학습 여부·action conditioning·signal conditioning이 B01→B11에서 동시에 변하면 그 차이는 전체 패키지 효과이지 signal-conditioning 고유 효과가 아니다. 구현 착수 전 강한 기준을 **동일 MPC에 연결한 상호 회피 가능한 conventional 예측**, 그리고 **동일 학습구조의 action-only 기준**으로 구체화한다. 인간 4조건을 유지한다면 action-only 대 action+signal을 주 예측 요인으로 사용하는 안을 우선 검토하고 conventional 성능 비교를 별도의 사전 지정 benchmark에 둔다. 현재 4조건을 유지할 경우 B11/B01은 package 효과라고 명시하고, signal의 추가 가치는 matched action-only ablation의 독립 예측 결과까지만 주장한다. 두 해석을 섞지 않는다.

### 필수 수정 2 — Cue 선택 최적화와 예측 효과를 한 대비에 숨기지 말 것

시스템 그림은 '행동과 신호 후보'의 공동 선택을 암시하지만 B01은 실행 계획에 맞춘 표시, B11은 선택 행동과 표시로 적혀 있다. B11만 Cue 의미/시점까지 최적화하면 predictor 조건화 효과와 표시 정책 효과가 함께 변한다. **초기 본실험에서는 두 방법 모두 동일한 행동→표시 매핑, 표시 시점/유지/갱신 규칙을 사용**하고, B11만 사람이 그 표시를 보았을 때의 반응 예측을 계획 선택에 반영한다. 즉 action 선택이 달라지면 표시도 달라질 수 있지만, 동일 action에 대해 표시 정책은 같다. 진정한 독립 Cue 최적화는 이 연구의 필수 기여에서 제외하거나 별도 ablation으로 명시한다.

### 필수 수정 3 — Timeout·중단을 주지표와 연결해 구체적으로 정의할 것

사람 추가 이동시간은 완료한 trial에서만 계산하면 실패가 많은 시스템이 유리해질 수 있다. 모든 조건에 동일한 고정 `T_max`를 적용하고, 완료까지 시간의 right-censoring과 `T_max` 시점 미완료율을 별도 보고한다. 가능하면 제한 평균 완료시간(RMST) 또는 사전 정의한 time-to-event 대비를 사용하고 비상호작용 기준시간은 표준화/공변량으로 활용한다. '추가 이동시간'을 유지한다면 미완료 처리와 sensitivity analysis를 명시한다. 멀미·동의 철회·장비실패는 단순 행정 timeout과 다르며 이유별 결측/중단으로 기록한다. 안전 abort를 정상 완료로 코딩하지 않는다. 사람 시간 개선은 사전 정한 드론 효율 허용폭·미완료 기준 충족과 함께 해석한다.

### 필수 수정 4 — 입력 누출 금지와 머리 위 통과 제약을 실행 가능하게 명시할 것

예측기에 주는 future drone motion은 **현재 시점에서 계획기가 생성한 후보**만 허용하며 사후 실제 미래 실행 궤적/미래 인간 위치/실험자가 아는 인간 목표를 사용하지 않는다. 목표를 사용해야 하는 과제라면 모든 조건에 동일하게 공개하고 문제 정의를 바꾼다. 상공 통과 회피는 선택적 심리 비용이 아니라 모든 조건의 공통 hard constraint로 명시한다. 사람 몸 점유영역+오차를 팽창한 수직 column과 유한 크기 드론의 swept volume 중첩을 검사하고, 지연·예측 실패 시 hover/yield/abort를 기록한다. 실제 안전성 보장이라는 표현은 사용하지 않는다.

### 필수 수정 5 — RQ1 무작위화 가능한 조합과 폐루프 범위를 분명히 할 것

'후보 행동과 일관된 신호 조합'에서 행동과 신호 의미가 완전히 결합되어 있으면 신호 효과를 따로 식별하지 못한다. 같은 안전한 행동에서 **Cue off/on**을 무작위화하고, 그 안에서 행동 정책의 안전한 subset을 균형화한다. 서로 모순되는 대기/이동 신호를 생성할 필요는 없다. 초기 공통 행동 구간 또는 대응 시점까지만 matched-motion 비교라고 부르고, 그 뒤 안전 재계획으로 달라진 궤적은 총 폐루프 효과로 다룬다. 반복 노출과 carryover를 고려하여 표준 연습·조건 순서·trial index를 기록한다. 사람의 자발적 정지/양보는 실패한 'moving human' trial로 제외하지 않는다.

**최종 제한:** 이 설계 심사는 문헌 공백 확정, HMD 구현 작동, human model 학습 성공, 통계적 검정력 확보 또는 실제 비행 안전 입증을 뜻하지 않는다. 방법론을 구체화한 단일 연구 착수안이며 검증 전제와 기준이 남아 있다.

## 최종 재심사 — 수정된 통합안 (2026-12-02 KST)

수정된 `integrated_study.md`를 다시 읽었다. **방법론 설계는 조건부 수용**한다. B01의 행동 조건부 예측, 양측 Cue-enabled 모드 제공, 동일 표시 매핑·갱신, B10/B00의 negative control 해석, 미래 정답 금지, 초기 구간 무작위화, 사유별 중단과 우측 검열, non-overflight hard constraint 및 hover 예외가 이전 다섯 우려를 실질적으로 해결한다. 새로운 센서정보의 이득이 아닌 신호 이력·노출의 표현 방식이 주는 이득이라는 제한도 적절하다.

남은 **필수 수정은 표기 일관성 두 곳**이다.

1. §4 '학습 모델은 동일 이력과 상태를 받고, **제안 모델에서만 후보 행동·신호의 조건부 반응을 추가**'는 최신 §7과 모순이다. '두 핵심 모델 모두 후보 행동을 조건화하며, 기준에는 Cue-enabled 모드를 제공하고 제안 모델은 동일 원자료에서 신호 이력·노출을 명시적으로 표현한다. CV/Kalman은 별도 사전 기준이다'로 정리한다.
2. §1의 중심 질문은 여전히 '단방향 예측과 표시 부착 방식보다'를 주 비교로 삼는다. 최신 주요 대비 B11/B01은 이미 action-conditioned한 강한 기준이므로, 이를 '드론 행동에 대한 인간 반응을 이미 고려하고 실행 계획을 정확히 표시하는 기준보다, 표시 이력·노출 표현이 추가 이득을 주는가'로 바꾼다. 단방향 모델은 역사적 동기/사전 benchmark로 남길 수 있다.

추가 권고: §7의 `action-only`는 Cue-enabled 입력을 받는 최신 기준과 글자 그대로 같지 않으므로 `action + cue-enabled mode` 대 `action + mode + explicit signal history/exposure`라고 한 번 정의하고 이후 축약한다. 기준에 상세 원자료를 동일하게 제공한다면 구체적으로 어떤 raw sequence를 받고 어떤 engineered representation만 다른지 구현표로 동결해야 한다. 현재 개념 설계 단계에서 가능한 표현이지만, 실제 구현 전에는 정보 동등성 audit가 필요하다.

이 재심사는 결과나 신규성의 승인과 다르다. 현재 파일은 단일 moving–moving 연구를 시작하기 위한 검토된 잠정 설계이며, 원문 중복·실험 환경·표본수·예측 성능·폐루프 효용은 여전히 검증 대상이다.
