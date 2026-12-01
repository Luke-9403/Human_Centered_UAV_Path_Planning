# 관련 논문 한국어 요약과 비교 해석

2026-12-02. 논문의 실제 보고와 본 연구를 위한 해석을 분리한다. [전체 비교표](comparison.md) → [통합 연구계획](../integrated_study.md).

## P01. Get out of the way! Examining eHMIs in critical driver-pedestrian encounters in a coupled simulator

- **서지:** 2022. 저자 메타데이터는 AutoUI Adjunct로 표기. 읽은 PDF는 저자 preprint다. 전체 저자명·저자 순서 차이는 [HCI 상세 기록](agent_hci.md)에 있다.
- **링크:** [DOI](https://doi.org/10.1145/3543174.3546849) · [직접 읽은 저자판 PDF](https://raw.githubusercontent.com/bazilinskyy/bazilinskyy.github.io/d2b85fc385e0ca74a58b174edb9084b582db08a4/_publications/bazilinskyy2022get.pdf) · [코드](https://github.com/bazilinskyy/coupled-sim-evasive)
- **무엇을 했는가:** 40명(운전자 20명·보행자 20명)이 연결된 VR에서 만났다. 보행자는 실제로 걷고 운전자는 속도가 고정된 차량을 조향한다. near-collision 상황에서 차량 화살표가 보행자에게 피할 방향을 안내하는 조건과 무표시를 비교했다. 화살표는 드론/차량 자신의 이동 의도를 표시하는 것과 의미가 다르다.
- **확인한 결과:** 화살표 조건에서 후퇴 비율이 증가했다. 충돌 감소와 체감 안전성 차이는 유의하지 않았다. 자기보고 이해도 증가는 두 시나리오 중 하나에서만 유의했다. README의 '충돌 감소 경향'을 유의한 효과로 확대하지 않는다.
- **핵심 한계:** 표시가 collider에서 한 번 결정되고 trial 중 바뀌지 않아 실제 운전자 경로와 불일치했다(§2.4, §4.2). 원문은 경로 계획과 eHMI의 연속 연결을 후속 방향으로 제시한다.
- **우리 연구에 주는 의미:** 이동 중인 두 주체에서 표시–행동 불일치를 측정할 실제 이유가 있다. 하지만 인간 운전자·보행자와 near-collision 시나리오의 결과를 자율 드론·상공 통과 회피에 그대로 일반화할 수 없다. 자동 예측·계획과 신호 갱신을 구현하고 별도로 평가해야 한다.

## P02. How should external human-machine interfaces behave? Examining the effects of colour, position, message, activation distance, vehicle yielding, and visual distraction among 1,434 participants

- **서지:** P. Bazilinskyy, L. Kooijman, D. Dodou, J. C. F. de Winter. Applied Ergonomics 95, 103450 (2021).
- **링크:** [DOI](https://doi.org/10.1016/j.apergo.2021.103450) · [직접 읽은 PDF](https://raw.githubusercontent.com/bazilinskyy/bazilinskyy.github.io/d2b85fc385e0ca74a58b174edb9084b582db08a4/_publications/bazilinskyy2021should.pdf)
- **무엇을 했는가:** 참가자 1,434명이 접근 차량 영상을 보고 건너도 안전하다고 느끼는 동안 키를 눌렀다. 메시지·색·위치·활성 거리 등을 비교했다. 실제 보행자가 이동하며 차량의 계획을 바꾸는 실험이 아니다.
- **확인한 결과:** yielding 조건에서 WALK와 WILL STOP, light bar가 다른 crossing-safety 응답을 만들었다. 표시 위치·색에도 차이가 있었고 활성 거리는 메시지와의 상호작용으로 해석해야 한다. 더 일찍 표시하면 항상 좋다는 결론이 아니다.
- **핵심 한계:** 화면 시야·색 재현, 키 누르기 과제, 제한된 움직임, 탐색적 비교. 지표는 체감 crossing safety이며 물리적 안전·실제 경로 변경이 아니다.
- **우리 연구에 주는 의미:** '드론이 하려는 행동'과 '사람에게 요구하는 행동'을 구분하고 표시의 의미를 먼저 고정해야 한다. 이 논문은 가독성·의미 설계의 근거이며 moving–moving 폐루프 평가의 대체물이 아니다.

## P03. MATS: An Interpretable Trajectory Forecasting Representation for Planning and Control

- **저자:** Boris Ivanovic, Amine Elhafsi, Guy Rosman, Adrien Gaidon, Marco Pavone.
- **서지:** CoRL 2020; proceedings는 PMLR 155 (2021). [arXiv](https://arxiv.org/abs/2009.07517) · [직접 읽은 공식 proceedings PDF](https://raw.githubusercontent.com/mlresearch/v155/gh-pages/ivanovic21a/ivanovic21a.pdf) · [코드](https://github.com/StanfordASL/MATS)
- **무엇을 했는가:** 다른 agent의 미래를 로봇의 후보 제어 입력에 조건화하는 표현을 학습하고 이를 다중모드 MPC에 연결한다. 원문 §3의 `p(y | x, u_R)`와 §5의 계획 구성을 확인했다. 여러 가능한 미래 아래 가까운 제어 구간의 결정을 공유하는 consensus horizon을 사용한다.
- **평가 범위:** synthetic particle 예측 평가(§6.1)와 nuScenes 예측·MPC 계획 평가(§6.2–6.3). 실제 이동 참가자와 드론의 표시 상호작용을 검증한 논문은 아니다. §7은 실제 하드웨어를 후속 작업으로 둔다. §5.2의 feasibility/safety 한계를 무시하고 안전 보장 방법으로 소개하면 안 된다.
- **우리 연구에 주는 의미:** '로봇이 무엇을 할지에 따라 사람 미래를 다르게 예측하고 계획에 사용한다'는 구조 자체가 기존 방법이다. 신호에 의해 달라지는 인간 반응, 실행 계획–표시의 일관성, 독립 인간 폐루프 검증이 추가로 필요한지 입증해야 한다. 이 논문의 성능 수치를 재현하거나 UAV 적용을 실행하지 않았다.

## P04. Trajectron++: Dynamically-Feasible Trajectory Forecasting With Heterogeneous Data

- **저자/연도:** Tim Salzmann, Boris Ivanovic, Punarjay Chakravarty, Marco Pavone. ECCV 2020(공식 문서 확인).
- **링크:** [논문](https://arxiv.org/abs/2001.03093) · [코드](https://github.com/StanfordASL/Trajectron-plus-plus)
- **확인 수준:** README와 `trajectron/model/mgcvae.py`의 robot future encoder·조건 입력을 직접 확인. 논문 원문은 미확인.
- **확인 내용:** 보행자·차량 등 이질적인 agent 데이터와 동역학·지도·robot future 설정을 제공한다. streaming input의 online prediction도 안내한다.
- **한계와 비교:** 온라인 예측이 있다는 것이 사람이 반응하는 폐루프 실험을 했다는 뜻은 아니다. 후보 로봇 미래 입력은 실제 planning 시 가용한 계획이어야 하며, 사후 실제 실행 궤적을 입력하면 정보 누출이다. 강한 action-conditioned 기준을 선택할 때 검토할 문헌이다.

## P05. Social GAN: Socially Acceptable Trajectories with Generative Adversarial Networks

- **저자/연도:** Agrim Gupta, Justin Johnson, Fei-Fei Li, Silvio Savarese, Alexandre Alahi. CVPR 2018.
- **링크:** [논문](https://arxiv.org/abs/1803.10892) · [공식 구현·방법 설명](https://github.com/agrimgupta92/sgan)
- **확인 수준:** 공식 README의 방법·서지·실행 안내. 원문 미확인.
- **확인 내용:** 관측한 인간 궤적을 입력으로 미래를 생성하는 sequence-to-sequence GAN이며 pooling으로 사람 간 정보를 집계한다. 후보 드론 행동·표시를 받아 인간 반응을 예측한다는 설명은 확인하지 못했다.
- **우리 연구에 주는 의미:** 과거 이력 기반 예측과 상호작용 개입을 조건으로 하는 예측을 구분하기 위한 기준이다. 이것 하나만 비교해 최신 방법보다 낫다고 주장할 수 없다. 제목의 socially acceptable은 실제 드론 수용성 검증과 다르다.

## P06. AgentFormer: Agent-Aware Transformers for Socio-Temporal Multi-Agent Forecasting

- **저자/연도:** Ye Yuan, Xinshuo Weng, Yanglan Ou, Kris Kitani. ICCV 2021.
- **링크:** [논문](https://arxiv.org/abs/2103.14023) · [공식 코드](https://github.com/Khrylx/AgentFormer)
- **확인 수준:** 공식 README/BibTeX. 원문 미확인.
- **확인 내용:** 여러 agent의 시간·상호관계를 다루는 궤적 예측 구현과 ETH/UCY·nuScenes 평가를 안내한다. README는 normalization bug 수정 후 원 논문보다 낮아진 corrected results를 사용할 것을 명시한다.
- **우리 연구에 주는 의미:** 높은 예측 성능과 실제 planning 효용은 별개다. 후보 행동 조건화·시각 신호·독립 인간 폐루프 검증의 존재는 현재 자료에서 확인하지 못했다. 논문 결과표 수치를 무비판적으로 baseline 목표로 삼지 않는다.

## P07. Crowd-Robot Interaction: Crowd-aware Robot Navigation with Attention-based Deep Reinforcement Learning

- **저자/연도:** Changan Chen, Yuejiang Liu, Sven Kreiss, Alexandre Alahi. ICRA 2019, pp.6015–6022(공식 BibTeX).
- **링크:** [논문](https://arxiv.org/abs/1809.08835) · [공식 초록·구현](https://github.com/vita-epfl/CrowdNav)
- **확인 수준:** 공식 README에 실린 초록·서지·실행 안내. 논문 원문과 성능 재현은 미확인.
- **저자 초록의 주장:** 인간–로봇뿐 아니라 인간–인간 상호작용을 attention 기반 RL에 포함해 군중 움직임을 예상한다. 실험에서 시간 효율 개선을 보고하지만 이번 조사에서 수치·조건을 원문으로 검증하지 않았다.
- **우리 연구에 주는 의미:** '사람도 움직이고 로봇도 움직인다'는 자체는 새로운 문제가 아니다. 시뮬레이션 agent가 의도 표시를 읽는 실제 사람을 대신할 수 없고, 지상 회피 역학을 고도 분리된 드론 상황과 동일시하면 안 된다.

## P08. Relational Graph Learning for Crowd Navigation

- **저자/연도:** Changan Chen, Sha Hu, Payam Nikdel, Greg Mori, Manolis Savva. IROS 2020.
- **링크:** [논문](https://arxiv.org/abs/1909.13165) · [공식 초록·구현](https://github.com/ChanganVR/RelationalGraphLearning)
- **확인 수준:** 공식 README의 초록·BibTeX. 원문 미확인.
- **저자 초록의 주장:** 관계 그래프와 GCN으로 상호작용을 표현하고 상태 예측·가치 추정·multi-step lookahead에 사용한다. 효율·충돌·oscillation/freezing 개선을 주장하지만 수치·통계·실험 조건은 이번 원문 검증 범위 밖이다.
- **우리 연구에 주는 의미:** 예측과 계획을 연결해 반복 양보·정지를 줄이는 목적도 선행연구가 있다. 의도 표시의 인간 반응과 고도 분리 상황에서 추가로 생기는 문제를 별도로 검증해야 한다.

## P09. Expanding the Deployment Envelope of Behavior Prediction via Adaptive Meta-Learning

- **저자/연도:** Boris Ivanovic, James Harrison, Marco Pavone. ICRA 2023(공식 BibTeX).
- **링크:** [논문](https://arxiv.org/abs/2209.11820) · [공식 코드](https://github.com/NVlabs/adaptive-prediction)
- **확인 수준:** README의 서지 및 online/offline evaluation·calibration notebook 안내. 원문 미확인.
- **우리 연구에 주는 의미:** 배포 중 행동 분포 변화와 모델 적응은 기존 연구 주제다. Cue가 행동을 바꾸는 분포를 별도로 다루어야 하며, 온라인 적응이라는 이름만으로 그 문제를 해결했다고 할 수 없다. 초기 통합 실험에서는 고정 모델의 관측 갱신과 가중치 온라인 학습을 구분하고 후자를 제외하는 것이 해석에 유리하다.

## P10. Stopping by looking: A driver-pedestrian interaction study in a coupled simulator using head-mounted displays with eye-tracking

- **저자/연도:** C. S. Mok, P. Bazilinskyy, J. C. F. de Winter. Applied Ergonomics 105, 103825 (2022).
- **링크:** [DOI](https://doi.org/10.1016/j.apergo.2022.103825) · [읽은 저자 초록](https://github.com/bazilinskyy/bazilinskyy.github.io/blob/d2b85fc385e0ca74a58b174edb9084b582db08a4/_publications/mok2022stopping.md) · [공개 PDF—이번 조사에서 미독](https://raw.githubusercontent.com/bazilinskyy/bazilinskyy.github.io/d2b85fc385e0ca74a58b174edb9084b582db08a4/_publications/mok2022stopping.pdf)
- **확인 내용:** 저자 초록에는 17쌍과 3개 조건, 운전자 시선 기반 yielding 제어 및 시선 light beam 표시가 설명된다. 보행자 역할은 버튼으로 crossing 판단을 표현한다.
- **결과의 경계:** 초록은 판단 성능과 수용성 차이를 보고하지만 본문 통계는 미검증이다. 실제 걷는 사람의 경로를 예측한 연구가 아니다. 인지 상태 표시·행동 연결의 인접 선행연구로 읽는다.

## 아직 읽지 못한 가까운 문헌

P01 참고문헌에서 다음을 발견했다. 아래 링크·서지는 참고문헌에서 확인한 것이며 해당 논문 원문 결과를 요약한 것은 아니다.

- [I see your gesture: A VR-based study of bidirectional communication between pedestrians and automated vehicles](https://doi.org/10.1155/2021/5573560) — 인간의 제스처와 차량 반응을 연결하는 직접 관련 후보.
- [External HMI for self-driving vehicles: Which information shall be displayed?](https://doi.org/10.1016/j.trf.2019.12.009) — 감지·의도·행동 정보의 차이를 검토할 후보.
- [External communication of automated vehicles in mixed traffic: Addressing the right human interaction partner in multi-agent simulation](https://doi.org/10.1016/j.trf.2022.04.017) — 누구에게 보내는 신호인지에 관한 비교 후보.

드론 논문의 빈 README에서 결과·신규성 중복을 추정하지 않는다. [드론 확인 대기표](comparison.md#드론-문헌은-별도의-확인-대기표로-유지)의 원문 검증과 최신 인용 추적이 다음 조사 과제다.
