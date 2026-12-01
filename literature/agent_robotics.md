# Robotics / AI 문헌 검토 — 상호작용을 반영한 인간 예측과 로봇 계획

작성: Robotics Reviewer, 2026-12-02 (Asia/Seoul). 새 범위는 **이동하는 사람과 이동하는 UAV의 상호작용에서 인간 예측·로봇 경로 계획·의도 표시를 연결하는 단일 연구**다. 독립 1차 검토이며 다른 Reviewer의 이번 검토 결과를 읽기 전에 작성했다.

## 확인 범위와 핵심 결론

공식 저자/연구실 GitHub에서 네 논문의 제목·저자·학회 연도와 공개 구현을 확인했다. Trajectron++는 robot future를 입력하는 소스 부분까지 읽었다. MATS는 이후 PMLR 공식 출판 저장소의 원문을 확보해 §1–7, 참고문헌, 부록의 방법·평가 내용을 읽었다. **코드를 실행하지 않았으며 성능을 재현하지 않았다. MATS를 제외한 나머지 논문은 PDF 전문을 읽지 않았다.** 아래 논문 링크는 공식 저장소에 실린 링크이며, arXiv 본문 접근 또는 최신 판본 검증을 의미하지 않는다. DOI는 이번에 직접 확인하지 못해 모두 미기재한다.

가장 중요한 구분은 다음 세 가지다.

1. 여러 사람의 과거 궤적을 보고 미래를 예측하는 것과, **후보 로봇 행동에 따라 사람의 미래가 달라질 것으로 예측**하는 것은 다르다.
2. 후보 로봇 궤적을 입력한 조건부 예측이 가능하다는 사실만으로 그 예측이 인과적으로 타당하거나 새로운 행동에 일반화한다고 할 수 없다.
3. 온라인 예측·MPC 구현의 존재와, **사람이 실제로 반응하는 폐루프 인간 실험**의 검증 완료는 다르다.

따라서 “인간 예측 모델을 UAV planner 앞에 붙인다” 또는 “robot future를 예측기에 넣는다”만으로 신규성을 주장하기 어렵다. 연구 후보는 **로봇 움직임과 표시된 의도에 대한 인간 반응을 함께 모델링할 필요가 실제로 있는지**, 그리고 그 모델이 독립 참가자와 폐루프 조건에서 도움이 되는지를 확인하는 것으로 좁혀야 한다. 동일한 문제를 이미 해결한 선행연구가 없는지는 현재 접근 범위로 확정할 수 없다.

## 문헌별 확인 및 비교

### R1. Trajectron++: Dynamically-Feasible Trajectory Forecasting With Heterogeneous Data

- **저자:** Tim Salzmann, Boris Ivanovic, Punarjay Chakravarty, Marco Pavone.
- **연도/출판:** ECCV 2020 — 공식 README에서 `eccv2020` 버전과 저자·제목 확인. 출판사 최종 서지/DOI 미검증.
- **논문:** https://arxiv.org/abs/2001.03093
- **공식 구현:** https://github.com/StanfordASL/Trajectron-plus-plus
- **직접 읽은 소스:** https://github.com/StanfordASL/Trajectron-plus-plus/blob/master/trajectron/model/mgcvae.py
- **확인 수준:** README + 모델 소스 일부. PDF full-text: **아니오**.

README는 ETH/UCY pedestrian data와 nuScenes를 구별하고, `+Dynamics Integration, Maps, Robot Future` 설정을 따로 제공한다. `mgcvae.py`의 `incl_robot_node`, `robot_future_encoder`, `robot[..., 1:, :]`와 조건 벡터 연결 코드를 직접 확인했다. 따라서 **로봇 미래 궤적을 조건으로 사용하는 구현이 존재**한다는 판단은 README 주장에만 의존하지 않는다. 이 설정이 새 UAV–보행자 조건에서 타당한 반응 예측을 제공한다는 증거는 아니다.

- **사람/로봇 이동:** 움직이는 pedestrian/vehicle forecasting을 위한 데이터 경로 확인. 실제 UAV와 보행자 실험은 확인하지 못함.
- **Action-conditioned?:** robot-future conditioning 구현 있음. 특정 데이터셋 실험에서 사람이 로봇 계획에 반응하는 인과적 효과까지 검증했는지는 미확인.
- **의도 Cue?:** 읽은 README/소스 범위에서 별도 시각적 표시 입력·실험을 확인하지 못함. 논문 전체에 없다고 단정하지 않음.
- **폐루프?:** README는 streaming input의 online execution을 설명함. 이것을 폐루프 인간–UAV 상호작용 평가라고 부르면 안 됨.
- **본 연구와 비교:** 단순 history-only predictor와의 비교 외에 robot-future-conditioned 기준이 필요하다. Cue 조건을 추가하더라도 robot future와 cue가 완전히 같은 정보를 중복 제공하는지 구분해야 한다.

### R2. AgentFormer: Agent-Aware Transformers for Socio-Temporal Multi-Agent Forecasting

- **저자:** Ye Yuan, Xinshuo Weng, Yanglan Ou, Kris Kitani.
- **연도/출판:** ICCV 2021 — 공식 README/BibTeX 확인. DOI 미검증.
- **논문:** https://arxiv.org/abs/2103.14023
- **공식 구현:** https://github.com/Khrylx/AgentFormer
- **확인 수준:** 공식 README. PDF full-text: **아니오**.

공식 구현은 ETH/UCY와 nuScenes의 multi-agent forecasting 및 VAE/DLow 두 단계 학습을 설명한다. 특히 README는 **normalization bug 수정 후 성능이 원 ICCV 논문의 수치보다 낮으며 수정 arXiv의 수치를 사용할 것**이라고 명시한다. 이번 검토에서는 수정 논문 수치도 재현하지 않았으므로 숫자를 인용하지 않는다.

- **사람/로봇 이동:** 보행자/교통 multi-agent trajectory 데이터 평가 경로 확인.
- **Action-conditioned?:** 읽은 README는 별도 후보 로봇 행동 conditioning을 명시하지 않음. multi-agent joint forecasting을 action-conditioned robot planning과 동일시하지 말 것.
- **의도 Cue?:** 확인하지 못함.
- **폐루프?:** README의 평가 명령은 데이터셋 forecasting 평가. closed-loop planner 또는 인간 실험을 확인하지 못함.
- **본 연구와 비교:** 강한 다중모드 궤적 예측 기준 후보지만, 실제 반응을 보며 계획을 바꾸는 성능은 별도로 검증해야 한다. best-of-K ADE/FDE가 개선되어도 계획 효용이나 확률 calibration이 자동으로 개선되지는 않는다.

### R3. Social GAN: Socially Acceptable Trajectories with Generative Adversarial Networks

- **저자:** Agrim Gupta, Justin Johnson, Fei-Fei Li, Silvio Savarese, Alexandre Alahi.
- **연도/출판:** CVPR 2018 — 공식 README 확인. DOI 미검증.
- **논문:** https://arxiv.org/abs/1803.10892
- **공식 구현:** https://github.com/agrimgupta92/sgan
- **확인 수준:** 공식 README의 방법 설명과 실행 안내. PDF full-text: **아니오**.

README는 관측된 인간 이동 이력에서 미래 궤적을 생성하며 pooling으로 사람 간 정보를 집계하는 sequence-to-sequence GAN을 설명한다. 제목의 “socially acceptable”을 실제 로봇 주변의 심리적 수용성 또는 안전성 실증으로 해석하면 안 된다.

- **사람/로봇 이동:** 이동하는 사람들의 궤적을 다룸. UAV 이동·실제 로봇 계획 실험은 확인되지 않음.
- **Action-conditioned?:** README에 기술된 입력은 사람들의 궤적 이력. 후보 로봇 행동 conditioning은 확인되지 않음.
- **의도 Cue?:** 확인하지 못함.
- **폐루프?:** 예측 데이터셋 평가 안내를 확인했으며 로봇–인간 폐루프 실험은 확인하지 못함.
- **본 연구와 비교:** 역사적 social forecasting 기준으로 유용하지만 단독 비교군으로 최신 상호작용 계획을 대표하지 못한다. 단순 constant velocity/Kalman과 함께 시작하되, 로봇 계획을 조건으로 하는 비교군을 따로 둬야 한다.

### R4. MATS: An Interpretable Trajectory Forecasting Representation for Planning and Control

- **저자:** Boris Ivanovic, Amine Elhafsi, Guy Rosman, Adrien Gaidon, Marco Pavone.
- **연도/출판:** CoRL 2020 학회 논문, **Proceedings of Machine Learning Research 155:2243–2256, 2021-10-04 출판**. 학회 연도와 proceedings 출판연도를 구분한다. DOI는 확인하지 못함.
- **공식 서지 원자료:** https://github.com/mlresearch/v155/blob/gh-pages/_posts/2021-10-04-ivanovic21a.md
- **직접 읽은 공식 원문:** https://github.com/mlresearch/v155/blob/gh-pages/ivanovic21a/ivanovic21a.pdf
- **논문 canonical URL:** https://proceedings.mlr.press/v155/ivanovic21a.html
- **공식 구현:** https://github.com/StanfordASL/MATS
- **확인 수준:** **논문 본문 §1–7 및 부록을 직접 읽음**, 공식 출판 metadata 및 구현 README 확인. 코드 실행/수치 재현: **아니오**. PDF는 허용된 GitHub의 PMLR 원출판 저장소에서 확보했으며 외부 미러·프록시를 사용하지 않았다.

**실제 논문 주장/설계:** §3는 다른 agent의 미래 분포를 `p(y | x, u_R)`로 정의하여 ego-agent의 미래 control plan에 명시적으로 조건화한다. §4는 Mixtures of Affine Time-varying Systems로 agent 간 영향과 ego control 영향을 표현한다. §5는 여러 예측 mode에 대한 MPC를 동시에 풀되 초기 consensus horizon의 행동을 공유하도록 한다. 이로써 예측 궤적을 고정 장애물로 넣는 방식보다 로봇 행동 변화에 따라 다른 agent의 반응을 함께 최적화하는 구조를 만든다.

**실험과 범위:** §6.1은 Social Forces 형태로 서로 반응하는 두 synthetic particle의 실험, §6.2는 nuScenes pedestrian/vehicle forecasting, §6.3은 nuScenes 교차로 장면을 사용한 interaction-aware planning 평가다. 논문은 계산 효율 이득을 보고하지만 비교 방식/장면이 동일한 독립 재현 실험은 아니며 이번 검토에서도 재현하지 않았다. §7은 실제 하드웨어에서 결합 prediction–planning 성능을 실험적으로 검증하는 것을 향후 연구로 남긴다. **실제 사람을 모집해 UAV와 상호 반응시킨 폐루프 인간 실험의 근거가 아니다.**

- **Action-conditioned?: 예.** 미래 ego control 입력과 그 agent 반응 영향이 본문 식 (1) 및 §3–5에 명시됨.
- **의도 Cue?:** 읽은 formulation/평가에 별도 시각적 의도 표시 변수가 없음. 로봇 움직임의 영향과 explicit display의 영향을 함께 검증하는 연구는 아니다.
- **폐루프?:** receding-horizon MPC formulation과 계획 시연을 확인. 실제 참여자가 새로운 로봇 정책에 반응하는 인간 실험으로 확장해 해석하지 않음.
- **안전 한계:** §5.2는 현재 planner가 안전 행동을 보장하지 않으며 finite horizon으로 feasibility도 보장하지 않는다고 명시한다. mode likelihood/uncertainty를 더 정교하게 사용하는 방법과 reachability-based safety 계층은 후속 방향으로 논의한다.
- **본 연구와 실제 차이 후보:** 인간이 보는 표시와 UAV replanning이 달라질 때 예측·행동이 어떻게 바뀌는지의 데이터/실험. 단순한 action-conditioned forecasting + MPC 통합은 MATS와 직접 겹친다. 항공으로의 차원 확대만으로 독립적 신규성을 확정할 수 없다.

**원문을 통한 관련 문헌 추적:** MATS 참고문헌 [36]은 E. Schmerling, K. Leung, W. Vollprecht, M. Pavone, *Multimodal Probabilistic Model-Based Planning for Human-Robot Interaction*, ICRA 2018로 명시하며 §6.3에서 tracklet-based predictor/planner 비교 대상으로 다룬다. 이는 **인용 문헌에서 서지를 확인한 상태**이며 해당 2018 논문 원문까지 검증한 것은 아니다.

## 부분 확인한 상호작용 계획 출발점

### Planning for Robots that Influence People — 정확 서지 연결은 추가 확인 필요

- **사용자 제공/검색 후보 제목:** *Planning for Robots that Influence People*.
- **확인한 저자 저장소:** https://github.com/dsadigh/driving-interactions
- **직접 읽은 소스:** https://github.com/dsadigh/driving-interactions/blob/master/car.py
- **공식 README가 실제로 말하는 내용:** maximum entropy inverse reinforcement learning으로 driving model을 학습하고, 인간 행동에 대한 영향을 활용해 autonomous vehicle을 제어하는 toolkit; **RSS 2016 paper의 companion code**.
- **소스 확인:** `NestedOptimizerCar`가 human trajectory와 robot trajectory를 따로 두고 `utils.NestedMaximizer(reward_h, self.traj_h.u, reward_r, self.traj.u)`를 호출한다. 이것은 인간 모델과 로봇 제어를 결합하는 nested optimization 구현의 존재를 보여 준다.
- **미확인:** README가 정확 논문 제목/전체 저자/DOI를 직접 적지 않아 이 후보 제목과 저장소 사이의 최종 서지 연결을 이번 검토에서 확정하지 않았다. 제목을 확인된 논문 4편과 같은 수준으로 세지 않는다. PDF와 실제 인간 실험·표본수·결과는 미검증.
- **연구에 주는 경계:** 사람의 이동을 외생적인 장애물로 보는 모델을 넘어 로봇 행동의 영향을 고려하는 접근 자체는 이미 구현된 연구 계열이다. 그것을 드론에 옮기는 것만으로 신규성은 부족하다. 강제로 양보시키는 전략을 편안함 또는 안전 개선으로 취급해서도 안 된다.

추가로 https://github.com/dsadigh/driving-belief README는 human internal state에 대해 active information gathering을 하는 IROS 2016 companion code라고 설명한다. 정확 논문 제목/서지/실험을 확인하지 않았으므로 정식 비교 문헌으로 확정하지 않았다.

## 이 연구에 적합한 최소 비교 구조 — Reviewer의 제안

다음은 선행연구의 결과가 아니라 본 과제용 설계 제안이다.

- **예측 기준:** P0 constant velocity/Kalman, P1 history-only interaction forecasting, P2 robot-future-conditioned prediction. Cue를 추가하는 경우 P3는 같은 로봇 궤적 아래 cue 조건에 따른 인간 반응 분포를 따로 모델링한다.
- **계획 기준:** 동일 UAV 동역학·안전 제약·연산 예산·비행고도 조건에서 동일 planner의 prediction 입력만 바꾼다. 모든 모형을 동시에 깊게 구현하지 말고 P0→단순 P2의 식별 가능성을 먼저 확인한다.
- **표시 기준:** cue 없음/의도 표시의 최소 비교. 표시 cue가 현재 실행 예정 궤적과 일치하는지, replanning 후 stale cue가 되는 시간을 로그로 남긴다. 실제 UI가 제공하는 정보와 인간 예측 모형이 사용한 정보를 명시한다.
- **핵심 RQ 후보:** *Does conditioning pedestrian predictions on the UAV's intended motion and displayed intent improve closed-loop coordination beyond motion-only prediction, under matched safety constraints?* 효과 방향은 미정이다.
- **식별에 필요한 자료:** 인간이 동일 초기 상태에서 서로 다른 UAV 행동/cue에 반응하는 자료. 한 번 기록한 보행 궤적을 모든 planner에 고정 재생하면 인간의 정책 반응 차이를 평가할 수 없다. 고정 재생은 예측/충돌 기초 검증에만 사용한다.
- **평가:** 예측 오차·불확실성 calibration, 충돌/최소 분리, 교차 완료시간·상호 양보/정지·불필요한 재계획, 인간 예측 정확도와 불편감을 분리한다. 단순 cost 감소나 best-of-K 궤적 오차를 인간 경험 개선의 대용으로 쓰지 않는다.
- **분할:** 참가자 및 scenario 단위 외부 평가, 모형 선택용 조건과 확증 조건 분리. 미래 robot trajectory를 테스트 시 ground truth로 제공하는 정보 누출을 피하고 실제 planner가 가진 candidate plan만 입력한다.
- **드론 고유성:** 손이 닿지 않는 고도에서는 직접 충돌 상호작용이 약해질 수 있으므로 수직 투영 경로·시야·소음·하강/접근 구간에서 사람이 실제로 행동을 바꾸는지 먼저 확인한다. 지상 car/pedestrian data에서 UAV 반응 모델이 이미 검증됐다고 주장하지 않는다.
- **Go/No-Go:** 행동/cue 조작이 인간 반응에 구별 가능한 영향을 주고 action-conditioned 모델이 독립 자료에서 그 차이를 포착할 때 진행. 반응 차이가 작거나 cue가 행동에 영향을 주지 않으면 복잡한 상호작용 예측보다 예측가능성 UI 연구 또는 단순 계획기 평가로 축소한다.

## 검색 기록 및 미완료

| 날짜 (KST) | 경로/질의 | 결과 및 사용 범위 |
|---|---|---|
| 2026-12-02 | 직접 known official repo: StanfordASL/Trajectron-plus-plus, Khrylx/AgentFormer, agrimgupta92/sgan | README 제목·저자·연도·방법/실행 안내 확인. 출판사 원문/DOI 검증으로 표시하지 않음. |
| 2026-12-02 | GitHub repository search: `"Planning for Robots that Influence People" in:readme`, `"implicit" "explicit" "communication" "navigation" in:readme`, `"Learning to Interact" "human" in:readme` | HTTP 429. 같은 검색을 반복하지 않고 직접 공식 저장소 접근으로 전환. |
| 2026-12-02 | dsadigh 프로필 → driving-interactions / driving-belief | 공식 companion README 확인; driving-interactions car.py의 nested optimization 확인. 정확 논문 제목 연결은 미완료. |
| 2026-12-02 | StanfordASL/MATS | 공식 README 및 MPC 디렉터리 존재 확인. |
| 2026-12-02 | Trajectron++ `trajectron/model/mgcvae.py` | robot future conditional encoder 입력/연결 직접 확인; 실행 검증 없음. |
| 2026-12-02 | guessed repo: StanfordASL/learn-to-interact, StanfordASL/learning-to-interact | HTTP 404. 후보 논문 부재의 증거로 사용하지 않음. |

**남은 핵심 문헌:** *Learning to Interact* 계열의 정확 제목/서지, *Planning for Robots that Influence People* 원문과 코드 연결, implicit/explicit communication을 통합한 navigation 연구. 현재 검색/접근 제약으로 충분히 검토하지 못했다. 따라서 **human prediction + planning + intent display 통합이 아직 없다는 주장, 최초 주장, 신규성 확정은 불가**하다. 네 예측·계획 문헌만으로 통신 계획 분야의 경쟁 연구를 대체하지 않는다. 네트워크 제한을 우회하지 않았고 외부 프록시/미러를 사용하지 않았다.

## 추가 확인 기록

- 저자 공식 홈페이지 원본 https://github.com/BorisIvanovic/borisivanovic.github.io/blob/master/publications.html 에서 Trajectron++의 “optionally conditioned on ego-agent motion plans”라는 논문 초록과 MATS의 예측–계획 연결 초록을 확인했다. 저자 원자료의 초록 확인이며, Trajectron++ full-text로 격상하지 않는다.
- 위 홈페이지가 연결한 PMLR 논문의 원출판 GitHub 저장소 `mlresearch/v155`에서 MATS PDF와 `_posts/2021-10-04-ivanovic21a.md`를 확인했다. 출판연도/쪽수 확인은 README보다 강한 공식 metadata 근거다.
- MATS PDF 로컬 검토본: `/tmp/robotics_mats.pdf`, 추출 텍스트 `/tmp/robotics_mats.txt`. 파일은 검토용이며 저장소에 논문을 재배포하지 않았다.

## 교차검토 및 PI 통합안 재심사

다른 두 Reviewer의 `agent_methods.md`, `agent_hci.md`와 PI의 `integrated_study.md`를 읽은 뒤 작성했다. **하나의 통합 연구로 Proceed with Major Revision**. HCI-01의 실제 보행–차량 실험은 표시 불일치가 단순한 가상의 문제가 아님을 뒷받침하지만 자율 prediction–planning 평가로 읽어서는 안 된다는 HCI 판단을 수용한다. 방법론의 counterfactual/분포 지원 범위 및 matched baseline 원칙에도 동의한다. 반면 “일정 속도 대비 학습 predictor” 수준을 핵심 기술 비교로 삼는 것은 MATS 원문 확인 후 더 강하게 경계해야 한다.

### 통합안의 구체 수정 5개

1. **§3에 MATS의 실제 중복을 명시할 것.** MATS의 `p(y|x,u_R)`와 multimodal MPC는 action-conditioned prediction + planning의 직접 선행 기여다. CoRL 2020 / proceedings 2021을 구분하고, §5.2 안전/feasibility 비보장 및 §7 실기체 검증 후속 과제를 함께 적는다. Cue-aware 모델과 독립 moving-human 평가가 차이 후보이며 최초성은 미확정이다.
2. **§7의 강한 action-only 기준을 핵심 대비에 포함할 것.** B11 대 B01만으로는 로봇 행동 조건화와 신호 조건화 중 어느 것이 기여했는지 분리되지 않는다. 최소한 동일 cue-on 상태에서 `action-conditioned, signal-agnostic` predictor와 `action+signal-conditioned` predictor의 비교를 사전 지정해야 한다. 오프라인 ablation만 수행하면 신호 입력의 **폐루프** 추가 이득은 아직 검증하지 못한 것으로 제한한다. 인간 조건이 과대하면 2×2 전체보다 이 핵심 3조건(B01, action-only+cue, full+cue)을 우선하는 선택도 가능하다.
3. **§4/§7에서 signal 정책의 자유도를 확정할 것.** 현 문서는 candidate motion+signal 공동 선택처럼 보이지만 B01과 B11의 display rule은 같다고도 한다. 초기에는 motion→signal의 결정적 동일 mapping을 고정하고 signal-conditioned 반응 예측만 바꾸는 것이 명료하다. 신호 제공/생략/타이밍까지 공동 최적화하면 별도의 기여·ablation이 필요하므로 현재 단일 실험 범위를 초과할 수 있다.
4. **§9에 실제 시간 예산과 cue 유효구간 검증을 넣을 것.** prediction horizon, 계획/표시 갱신 주기, IPC·render 지연, sensing-to-actuation latency를 같은 시간축으로 측정한다. 'MPC 가능'과 실시간 통합 가능은 다르다. MATS §6.3도 예측과 최적화 시간을 별도로 보고한다. 미래 입력은 실제 발표한 후보 계획이고 이후 실행된 미래 정답이 아니어야 한다.
5. **§8 안전 fallback을 행동명 대신 실행 가능성으로 정의할 것.** 사람이 드론 아래로 들어오는 상황에서는 hover 자체가 non-overflight 제약을 지킨다고 볼 수 없다. 공통 안전 레이어는 유한크기 swept volume·지연·정지거리·인간 reachable occupancy를 검토하고 안전한 회피/중단 영역이 없으면 해당 trial을 종료해야 한다. 단, 이 보수적인 제약 때문에 후보가 항상 하나로 줄어드는지 먼저 확인해야 planner 비교가 식별된다. 제약 충족을 실제 비행 안전 보장으로 표현하지 않는다.

이 수정은 학술적 신규성 검증 완료 선언이 아니다. 최신 explicit/implicit communication 계획 논문과 HDI 핵심 원문의 미확인 상태는 유지한다. 연구가 너무 커지면 signal joint optimization을 버리고 **동일한 의도 표시 아래 반응 예측을 조건화하는 것이 실제 폐루프에서 필요한가**라는 한 가지 질문을 남기는 것이 적절하다.

## 최종 수정안 재심사

B01의 action-conditioned 기준, 동일 행동→신호 매핑·갱신 규칙, 신호 이력/노출 표현의 추가 가치, 결정론적 신호 중복 가능성, 미래 정답 누출 금지, hover의 상공 통과 위험이 반영된 최신 `integrated_study.md`를 다시 읽었다. **연구 착수를 위한 잠정 설계로 수용**한다. 신규성 확정이나 실험 타당성 입증을 뜻하지 않는다. 처음의 다중 기여·표시 정책 공동 최적화 범위가 줄었고 B11–B01의 추정 대상이 명확해졌다.

최종 교정 두 곳:

- `literature/summaries.md` P03의 “nuScenes 예측 및 synthetic particle 제어 실험”은 부정확하다. 원문 §6.1은 **두 입자의 비선형 상호작용을 이용한 예측/표현 평가**, §6.2는 nuScenes 예측, §6.3은 **nuScenes 교차로 시나리오의 MPC 계획 시연·계산 효율 비교**다. “synthetic particle 예측 및 nuScenes 예측·계획 평가”로 고치면 정확하다. `comparison.md`의 MATS 항목에는 이 오기 없이 적절히 범위가 제한되어 있다.
- 통합안 §4 관측과 예측의 “제안 모델에서만 후보 행동·신호의 조건부 반응을 추가”는 최신 §7과 충돌한다. **후보 드론 행동은 두 학습 모델 모두에 제공하고, 제안 모델에서 신호 이력·노출 표현을 명시적으로 추가**한다고 정정해야 한다. Mermaid의 “행동과 신호 후보”도 “행동 후보와 공통 규칙의 표시 상태”로 바꾸면 자유 신호 최적화로 오해되지 않는다.

남은 실험 전 결정은 실제 신호 노출 변수의 관측 가능성, 지연 예산, 독립 자료에서의 반응 차이, 충분한 후보 행동 공간이다. 이것은 이번 문헌 검토에서 해결된 사실로 표시하지 않는다. 신호 표현의 개선이 작다면 부정 결과와 단순 기준의 충분성을 보고할 수 있다는 판단도 유지한다.
