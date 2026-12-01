# 관련 논문 비교: 이동하는 사람–드론의 예측·계획·의도 표시

검색·검토 기준일: **2026-12-02 (Asia/Seoul)**. 이 자료는 접근 가능한 원문과 저자·연구실 공개 자료를 기반으로 한 **초기 범위 조사**다. 최신 문헌을 망라한 체계적 문헌고찰이나 신규성 확정 보고서가 아니다.

읽는 순서: **P01 → P03 → P04 → P02**. P01은 동적 인간 상호작용에서 표시 불일치의 실제 사례, P03/P04는 이미 존재하는 행동 조건부 예측·계획, P02는 신호 의미와 결과 해석의 주의점을 보여 준다. [한국어 상세 요약](summaries.md), [단일 통합 연구계획](../integrated_study.md), [CSV](papers.csv)를 함께 제공한다.

**확인 수준:** `원문`은 실제 PDF의 관련 방법·결과·한계를 읽음, `초록`은 저자 공개 초록만 읽음, `문서/소스`는 공식 README·코드만 확인. `?`는 미확인이고 '없음'의 증거가 아니다. 링크가 있다고 원문을 읽었다는 뜻은 아니다.

## 논문을 나란히 보기

| ID / 논문 링크 | 연도·출판 및 확인 수준 | 사람·기체/차량의 움직임 | 예측·계획 | 명시적 표시 / 피드백 | 이 연구에 주는 의미 |
|---|---|---|---|---|---|
| P01 [Get out of the way!](https://doi.org/10.1145/3543174.3546849) | 2022; 저자 메타데이터 AutoUI Adjunct / **저자판 원문** | 실제 보행자와 VR 운전자, 차량 속도 고정·조향 가능 | 인간 운전자, 자율 예측·계획 아님 | 보행자에게 피할 방향을 지시; trial 중 표시 미갱신 | 행동–표시 불일치와 연속 연결 필요성이 직접 보고됨. 충돌 감소 유의X |
| P02 [How should external human-machine interfaces behave?](https://doi.org/10.1016/j.apergo.2021.103450) | Applied Ergonomics 2021 / **원문** | 차량 영상 시청·키 입력; 실제 보행 아님 | 사전 생성 영상 | 메시지·색·위치·활성 거리; 인간 반응에 적응하지 않음 | 전달 의미와 관찰 조건이 중요. 체감 crossing safety를 실제 안전으로 해석 금지 |
| P03 [MATS: An Interpretable Trajectory Forecasting Representation for Planning and Control](https://arxiv.org/abs/2009.07517) | CoRL 2020; PMLR 155의 proceedings 2021 / **공식 proceedings 원문** | 입자 및 교통 궤적; 독립 인간–드론 실험 아님 | 로봇 제어 조건부 예측 + MPC | 명시적 시각 신호를 다루는 실험 없음 | action-conditioned prediction + planning 자체는 새 기여가 아님 |
| P04 [Trajectron++](https://arxiv.org/abs/2001.03093) | ECCV 2020 / **문서·모델 소스** | 이동 보행자·차량 궤적 데이터 | robot future conditioning 구현 확인 | 별도 display/폐루프 인간 실험은 확인 범위에서 ? | 후보 로봇 계획 입력 기준이 필요; 단순 궤적 예측보다 강한 비교군 |
| P05 [Social GAN](https://arxiv.org/abs/1803.10892) | CVPR 2018 / **공식 방법 설명** | 이동하는 사람들의 궤적 | 이력 기반 다중모드 예측·사람 간 pooling | 표시·로봇 실행 계획 입력은 설명 범위에서 ? | history-only 예측 기준. 'socially acceptable'을 인간 실험 결과로 읽지 않음 |
| P06 [AgentFormer](https://arxiv.org/abs/2103.14023) | ICCV 2021 / **공식 문서** | 다중 보행자·차량 궤적 | agent-aware Transformer forecasting | 자율 계획·표시 통합은 확인 범위에서 ? | 예측 성능과 상호작용 성과를 구분; 원 README의 수정 결과 주의 |
| P07 [Crowd-Robot Interaction](https://arxiv.org/abs/1809.08835) | ICRA 2019 / **공식 초록** | 이동 군중·이동 지상 로봇 시뮬레이션 | 인간–인간/인간–로봇 관계, attention 기반 RL | 명시적 display 확인 안 됨 | '이동 인간을 고려한 로봇'만으로 차별화 불가; cue에 반응하는 실제 보행 검증 필요 |
| P08 [Relational Graph Learning for Crowd Navigation](https://arxiv.org/abs/1909.13165) | IROS 2020 / **공식 초록** | 이동 군중·이동 지상 로봇 시뮬레이션 | 관계 그래프, 상태 예측, multi-step lookahead | 명시적 display 확인 안 됨 | 예측–계획과 정지/진동 문제는 기존 주제; 반응·표시 연결을 검증해야 함 |
| P09 [Expanding the Deployment Envelope of Behavior Prediction via Adaptive Meta-Learning](https://arxiv.org/abs/2209.11820) | ICRA 2023 / **공식 문서** | 행동 궤적 평가 | 배포 중 예측 적응·calibration 코드 | cue 개입 적응·인간–드론 실험은 ? | 분포 변화와 적응 자체는 새로움 아님; 최종 평가 모델 동결·지원 범위 관리 필요 |
| P10 [Stopping by looking](https://doi.org/10.1016/j.apergo.2022.103825) | Applied Ergonomics 2022 / **저자 초록** | 운전자 VR, 보행자 역할은 버튼 응답 | 운전자 시선에 따른 yielding 제어 | 시선 light beam, 행동 제어와 연결 | 인지 상태–행동 연결 선행 후보. 실제 보행 경로 예측으로 인용하면 안 됨 |

P01의 저자판과 사이트 메타데이터에는 저자 순서 차이가 있어 상세 요약에 명시했다. P03은 학회 연도와 proceedings 출판연도를 구분했다. P06 공식 README는 normalization bug 수정 후 성능이 원 논문 수치보다 낮다고 안내한다. 최신 수치 또는 DOI의 독립 출판사 검증이 되지 않은 경우 추정해 채우지 않았다.

## 드론 문헌은 별도의 확인 대기표로 유지

아래 항목을 위의 원문 확인 논문과 같은 근거 수준으로 세지 않는다.

| 논문/검색 단서 | 실제 접근 링크 | 확인 내용과 남은 문제 |
|---|---|---|
| Harnessing Social Cues in Human–Drone Interaction: A Virtual Reality Proxemic Exploration | [관련 Unity 저장소](https://github.com/RobinBretin/VR_Social_Drones_Proxemics) | 연구 제목과 프로젝트 설명만 확인. cue 유형·이동 과제·예측·planner·결과는 ? |
| Co-existing With Drones: A Virtual Exploration of Proxemic Behaviours and Users’ Insights on Social Drones | [관련 자료 저장소](https://github.com/RobinBretin/Co-existing-With-A-Drone) | height/framing 및 위치·속도 로그 설명 확인. 사람·드론 동시 이동 실험이라는 결론은 불가 |
| Mapping Safe Zones for Co-located Human-UAV Interaction | [제공된 arXiv 링크](https://arxiv.org/abs/2409.01768) | 원문·제목–ID 일치·저자·과제·고도·결과 미검증. 초저고도 3D 학습 필요성의 근거로 사용하지 않음 |
| Aerial Flight Paths for Communication | [제목 검색 링크](https://scholar.google.com/scholar?q=%22Aerial+Flight+Paths+for+Communication%22) | 정확 서지·논문 원문 링크 미확보. 검색 링크이지 검증된 논문 링크가 아님 |

## 현재 근거로 내릴 수 있는 판단

1. 인간 움직임 예측, 로봇 행동 조건부 예측, 예측–MPC 연결은 이미 관련 선행 방법이 있다.
2. 동적 상호작용에서 외부 표시와 실제 움직임의 불일치는 원문에서 확인된 문제다. 표시 자체가 항상 안전성이나 이해도를 개선한다는 결과는 아니다.
3. 확인한 문헌만으로 **움직이는 사람–드론에서 행동·명시적 신호 조건부 예측과 계획이 충분히 연구되지 않았다**고 확정할 수 없다. 가까운 항공 및 통신 계획 문헌 검증이 더 필요하다.
4. 현재의 실행 가능한 질문은 **강한 예측·계획·표시 기준을 넘어, 신호로 바뀌는 인간 반응까지 고려하는 것이 독립 참가자의 폐루프 상호작용에 추가 이득을 주는가**이다.

## 포함 기준과 검색 한계

이동 상대의 행동 예측, 로봇 행동의 인간 영향, eHMI의 행동 효과, 계획–표시 일관성에 직접 연결되는 자료를 우선했다. 정지 영상 연구도 신호 의미·측정 한계 비교를 위해 포함했지만 동적 상호작용 증거로 대체하지 않았다. 기존 목록의 다중 UAV 교통·일반 배송 연구는 이번 통합 질문과 거리가 있어 핵심 비교에서 제외했다.

학술 자료원은 현재 네트워크 정책으로 접근이 막혔고, GitHub 검색도 HTTP429가 발생했다. 저자 홈페이지의 공개 GitHub 소스에 실제 저장된 PDF와 PMLR 공식 proceedings 저장소의 PDF를 읽었다. 다른 서비스로 차단 사이트를 대리 요청하지 않았다. 논문 PDF는 이 저장소에 재배포하지 않고 원본 링크만 제공한다.

따라서 2024–2026 최신 연구와 인용 관계를 충분히 검색한 상태는 아니다. `?`를 기존 연구의 결여나 본 연구의 신규성으로 바꾸어 해석하면 안 된다. 검색·읽기 기록과 세부 한계는 [HCI 검토](agent_hci.md), [Robotics 검토](agent_robotics.md), [방법론 검토](agent_methods.md)에 남겼다.
