# HCI/HDI 문헌 검토: 움직이는 사람–움직이는 드론의 예측·계획·표시 통합

검토일: 2026-12-02 (Asia/Seoul; 실행 환경 UTC 2026-12-01). 역할: HCI/HDI 독립 문헌 검토. 이 문서는 연구 결과가 아닌 출처 검증과 연구 설계 판단이다. 요청된 핵심 조건은 **보행하는 사람과 이동하는 드론**, 그리고 **인간 이동 예측 → 경로 계획 → 기체 표시 → 인간 반응 → 재예측**의 연결이다. 정지 관찰자에게 고정 영상을 보여 준 실험을 이 조건과 같다고 취급하지 않는다.

## 근거 수준과 핵심 결론

- **FT:** 저자가 공개한 논문 PDF에서 방법·결과·한계를 직접 확인. 저자판/출판사판을 구분한다. DOI가 PDF 또는 저자 메타데이터에 있다는 것과 출판사 DOI 페이지를 독립 조회한 것은 다르다.
- **ABS:** 저자의 공식 공개 웹사이트 저장소에 있는 초록·서지를 확인. 본문 검증 아님.
- **REPO:** 연구 관련 README만 확인. 제목이나 자료 설명으로 실제 처치, 결과, 논문의 신규성을 추정하지 않는다.
- **LEAD:** 요청서 또는 다른 논문의 참고문헌에서 발견한 확인 대기 항목.

**가장 직접적인 근거는 HCI-01이다.** 실제 보행과 이동 차량이 함께 있는 VR 실험에서 표시의 방향과 차량의 뒤이은 움직임이 불일치했고, 저자는 경로 계획과 표시의 지속적 연결을 후속 과제로 제시했다. 그러나 이 논문은 **충돌 감소를 통계적으로 입증하지 않았으며**, 자율 인간 예측·경로 계획을 구현한 연구도 아니다. 따라서 새 연구를 단순히 “움직이는 상대에게 표시” 또는 “계획과 표시를 연결하자는 최초 제안”으로 주장하면 안 된다. 드론에서의 재계획·표시 일관성 및 실제 보행 반응을 검증하는 구체적 문제로 발전시킬 수 있지만, 가까운 항공 로보틱스 원문 검증이 여전히 필요하다.

## 핵심 비교표

`?`는 확인하지 못했음을 뜻하며 `없음`과 다르다. Closed-loop는 사람 행동이 이후 로봇 계획과 표시 갱신에 들어가는 **자율 폐루프** 기준이다. 사람이 직접 운전하며 상호 반응하는 것과 구분한다.

| ID | 실제 자료 | 사람 / 로봇 이동 | 인간 미래 이동 예측 | explicit display | 계획–표시–인간 반응 폐루프 | 확인한 결과 / 적용 한계 |
|---|---|---|---|---|---|---|
| HCI-01 | *Get out of the way!* (2022), FT 저자판 | 사람 실제 보행 / VR 차량 이동, 사람이 조향 | 학습·예측 모델 없음 | 보행자에게 이동할 방향을 지시하는 기체 외부 화살표 | 자율 폐루프 아님. collider에서 1회 결정한 표시가 trial 중 갱신되지 않음 | 후퇴 행동 증가. 충돌 감소와 체감 안전 개선은 유의하지 않음. 표시–차량 경로 불일치 발생 |
| HCI-02 | *How should external human-machine interfaces behave?* (2021), FT 출판형식 PDF | 사람 영상 시청·키 입력 / 사전 생성 영상의 차량 이동 | 없음 | 문자·light bar, 위치·색·활성 거리 조작 | 없음; 영상은 사람 반응에 적응하지 않음 | 메시지·위치·색 및 일부 활성 거리 상호작용이 perceived crossing safety에 영향. 실제 보행 안전 검증 아님 |
| HCI-03 | *Stopping by looking* (2022), ABS | 보행자 역할은 crossing 버튼 / VR 차량 이동 | 보행 예측 없음; 운전자 시선 기반 제어 | 운전자 시선을 보여 주는 virtual light beam | 시선에 반응한 yield 제어는 있음; 실제 보행 예측–계획 통합 아님 | 초록은 시선 제어 조건의 crossing 판단 개선 보고. 실제 걷기라고 인용하면 안 됨 |
| HCI-04 | *Harnessing Social Cues in Human–Drone Interaction: A Virtual Reality Proxemic Exploration*, REPO | ? / ? | ? | social cues라는 제목만 확인; 구체 채널·조건 ? | ? | 연구용 Unity 프로젝트라는 README 문구 확인. 효과·표본·유의성·동시 이동 추정 금지 |
| HCI-05 | *Co-existing With Drones: A Virtual Exploration of Proxemic Behaviours and Users’ Insights on Social Drones*, REPO | 위치·속도 로그 스키마 확인; 실제 움직임 과제는 ? / ? | ? | framing 조건이 표시 인터페이스라는 근거 없음 | ? | 공개 자료 설명에 높이·framing, 사람/드론 xyz·거리·참가자 속도·시간 포함. 결과 미확인 |
| HCI-06 | *Mapping Safe Zones for Co-located Human-UAV Interaction*, LEAD | ? / ? | ? | ? | ? | 제공된 arXiv 링크 접근 차단. 제목·저자·연도·결과 검증 미완료 |
| HCI-07 | *Aerial Flight Paths for Communication*, LEAD | ? / ? | ? | ? | ? | 요청서 제목으로 검색했으나 원문/독립 서지 미확보. 비행 움직임 자체와 explicit display가 같은지 판단 불가 |

## HCI-01 — 실제 보행과 이동 차량, 그러나 갱신되지 않는 방향 표시

**서지:** Pavlo Bazilinskyy, Lars Kooijman, Kirsten P. T. Mallant, Victor E. R. Roosens, Marloes D. L. M. Middelweerd, Lucas D. Overbeek, Dimitra Dodou, Joost C. F. de Winter (2022). *Get out of the way! Examining eHMIs in critical driver-pedestrian encounters in a coupled simulator.* 저자 사이트는 *Adjunct Proceedings of the 14th International Conference on Automotive User Interfaces and Interactive Vehicular Applications (AutoUI)*로 표기한다. DOI: **10.1145/3543174.3546849**.

- [논문 DOI](https://doi.org/10.1145/3543174.3546849)
- [직접 읽은 저자판 PDF](https://raw.githubusercontent.com/bazilinskyy/bazilinskyy.github.io/d2b85fc385e0ca74a58b174edb9084b582db08a4/_publications/bazilinskyy2022get.pdf)
- [저자 서지/초록](https://github.com/bazilinskyy/bazilinskyy.github.io/blob/d2b85fc385e0ca74a58b174edb9084b582db08a4/_publications/bazilinskyy2022get.md)
- [실험 구현](https://github.com/bazilinskyy/coupled-sim-evasive)

**검증 범위:** PDF 표지의 July 2022, 제목·저자 순서 및 본문 §2–4 직접 확인. PDF 표지에 “Preprint”라고 명시되어 있어 최종 출판사판으로 부르지 않는다. DOI·Adjunct venue는 저자 메타데이터로 확인했고 출판사 페이지 교차확인은 하지 못했다. 저자 사이트 md의 저자 순서와 PDF 표지 순서가 달라 이 문서는 **PDF 표지 순서**를 사용한다.

**방법:** 40명, 운전자 20명과 보행자 20명. HMD와 motion suit 사용. 보행자는 실제 공간 6 m × 2.8 m에서 걷고, 실공간 6 m를 가상공간 10 m로 대응시켰다(§2.1–2.2, pp.2–3). 두 near-collision 시나리오 × eHMI on/off의 참가자 내 설계. 20 trials에는 본 조건 각 3회와 filler 8회가 포함된다. 차량은 30 km/h로 속도가 고정되며 참가자는 조향만 한다. 음향은 사용하지 않았다. 화살표는 차량이 향할 방향을 직접 표시하는 것이 아니라 **보행자가 움직여야 할 방향**을 안내한다(§2.3).

**시스템 연결:** 차가 좌/우 collider를 건드리면 화살표 방향을 정하며, 한 trial 안에서는 표시가 다시 갱신되지 않는다(§2.4, pp.5–6). 보행자의 미래 경로 예측 모델이나 자율 재계획기는 구현하지 않았다. 따라서 두 참가자의 상호 반응은 있지만 requested autonomous closed-loop 통합 연구와 동일하지 않다.

**원문의 결과:** Table 2와 §3, pp.9–11에서 후퇴 비율은 on/off 각각 Scenario 1에서 21%/5%, Scenario 2에서 47%/18%이며 두 대비의 보고 p값은 .016/.022이다. 이는 원문의 통계 보고이며 재분석 결과가 아니다. **충돌 비율 차이는 두 시나리오 모두 유의하지 않았다**(p=.331/.667). 체감 안전도 역시 유의하지 않았다. 자기보고 이해도는 Scenario 2에서만 유의한 증가를 보고한다(p=.023; Scenario 1 p=.224). 전체에서 23%의 trials에서는 표시를 보지 못했다고 보고했다(§4.1).

**원문의 중요한 한계:** 실제 경로와 표시의 방향이 어긋난 trials가 있었다. Figure 6/7은 Scenario 1 eHMI-on 57 trials 중 28개, Scenario 2 56개 중 2개를 wrong-direction으로 표시한다. §4.2는 일회성 collider 트리거 이후 운전자의 진행 방향이 달라질 수 있음을 설명한다. 시선·표시를 놓침, 제한된 반응 시간, 젊은 학생 표본도 한계다. 인간 운전자–차량 연구 결과를 자율 드론의 안전성으로 일반화할 수 없다.

**직접 인용(총 25단어 이하):**

- §2.4, p.5: “it did not switch state.”
- §4.2, p.13: “continuously linking the path planning of an automated vehicle to the eHMI.”

**본 연구에 대한 해석:** 표시가 인간 행동을 바꾸는데 그 변화와 재계획을 반영하지 않으면, 처음에는 맞았던 신호도 이후에는 틀릴 수 있다. 이를 드론의 3D 경로·표시 관찰각·통과 순서 결정과 결합해 검증할 수 있다. 그러나 “계획–표시 연결” 자체는 이 논문의 후속 제안에도 있으므로, 새 연구의 기여는 **구현된 갱신 정책과 비교·독립 인간 평가**로 구체화해야 한다. 이 해석은 원문의 드론 실험 결과가 아니다.

## HCI-02 — 메시지, 표시 위치·시점은 중요하나 실제 보행 연구가 아님

**서지:** P. Bazilinskyy, L. Kooijman, D. Dodou, J. C. F. de Winter (2021). *How should external human-machine interfaces behave? Examining the effects of colour, position, message, activation distance, vehicle yielding, and visual distraction among 1,434 participants.* **Applied Ergonomics 95, 103450**. DOI: **10.1016/j.apergo.2021.103450**.

- [논문 DOI](https://doi.org/10.1016/j.apergo.2021.103450)
- [직접 읽은 PDF](https://raw.githubusercontent.com/bazilinskyy/bazilinskyy.github.io/d2b85fc385e0ca74a58b174edb9084b582db08a4/_publications/bazilinskyy2021should.pdf)
- [저자 메타데이터](https://github.com/bazilinskyy/bazilinskyy.github.io/blob/d2b85fc385e0ca74a58b174edb9084b582db08a4/_publications/bazilinskyy2021should.md)

**검증 범위:** PDF의 제목·저자·저널·DOI와 방법·결과·§4.6 한계 확인. PDF는 Elsevier 출판형식이며 first page에 해당 volume/article/DOI가 있다. DOI landing page 자체를 별도로 확인하지는 못했다.

**방법:** N=1,434가 접근하는 차량의 영상 276개 중 무작위 40개를 보고, 건너도 안전하다고 느끼는 동안 키를 누른다. 색, 위치(roof/bumper/windshield), 문구(WALK/DON'T WALK/WILL STOP/WON'T STOP/light bar), 활성 거리(35/50 m), distraction을 다룬다. 실제로 움직이는 보행자나 사람 반응에 적응하는 차량이 아니다.

**확인한 결과:** yielding 차량에서 WALK가 WILL STOP보다 높은 perceived crossing safety를 유발했고 light bar는 그보다 낮았다. Green/cyan의 응답은 red보다 높았고 green/cyan 차이는 유의하지 않았다. Windshield 표시가 roof/bumper보다 덜 효과적이었다. 활성 거리의 효과는 단순히 “빠를수록 좋다”가 아니라 메시지 유형과 관련된 상호작용으로 보고된다. 실험의 결과변수는 **체감 crossing safety**이지 실제 충돌률·보행 궤적·물리적 안전성이 아니다.

**저자 한계:** §4.6, p.10은 제한된 화면 시야, 색 재현 통제 불가, 키 누르기 과제, 단일 차량/제한된 움직임, 일부 탐색적 사후 비교를 명시한다. 실세계에서 표시를 못 볼 가능성과 복잡한 상황의 시각적 주의 부담도 남는다.

**연구 해석:** “감지했다”, “나는 오른쪽으로 이동한다”, “당신은 왼쪽으로 움직여라”는 발화 주체·정보 목적이 다르다. HCI-02는 이런 의미·관점 차이를 무시한 단순 cue/no-cue 효과 해석을 경계하게 한다. 하지만 고정 영상 결과만으로 움직이는 보행자 주변 드론의 display timing·planning 갱신을 결정할 수는 없다.

## HCI-03 — 시선과 yielding 연결, 단 실제 보행 예측 아님

**서지(저자 메타데이터):** C. S. Mok, P. Bazilinskyy, J. C. F. de Winter (2022). *Stopping by looking: A driver-pedestrian interaction study in a coupled simulator using head-mounted displays with eye-tracking.* **Applied Ergonomics 105, 103825**. DOI: **10.1016/j.apergo.2022.103825**.

- [논문 DOI](https://doi.org/10.1016/j.apergo.2022.103825)
- [직접 확인한 저자 초록/서지](https://github.com/bazilinskyy/bazilinskyy.github.io/blob/d2b85fc385e0ca74a58b174edb9084b582db08a4/_publications/mok2022stopping.md)
- [저자 공개 PDF 링크—이 검토에서는 미독](https://raw.githubusercontent.com/bazilinskyy/bazilinskyy.github.io/d2b85fc385e0ca74a58b174edb9084b582db08a4/_publications/mok2022stopping.pdf)
- [코드 링크—이 검토에서는 미실행](https://github.com/bazilinskyy/coupled-sim-eyegaze)

**확인 수준 ABS:** 저자 초록에 17쌍, 세 16-trial blocks(Baseline, Look to Yield, Look Away to Yield)가 명시된다. 운전자 시선에 따라 차량이 양보하고 시선은 virtual light beam으로 표시된다. 보행자 역할의 과제는 안전하다고 느끼면 버튼을 유지하는 것이므로 “실제 보행자 궤적을 예측한 실험”으로 소개하면 안 된다. 초록은 두 gaze mapping이 baseline보다 crossing 판단 성능이 높고 Look to Yield가 더 수용되었다고 보고하지만, 본문 효과크기·통계·제약은 확인하지 않았다.

**연구 해석:** 인지 또는 시선 상태를 표시하고 행동을 연결하는 설계의 비교 후보이나, 자율 드론의 pedestrian prediction–planning–display 통합과 차이가 있다. recognition cue의 존재만으로 후속 연구의 신규성이 확보된다는 근거로 쓰지 않는다.

## HCI-04 / HCI-05 — 드론 연구 저장소 확인 범위

### HCI-04

- 확인 제목: *Harnessing Social Cues in Human–Drone Interaction: A Virtual Reality Proxemic Exploration*.
- [연구 관련 저장소](https://github.com/RobinBretin/VR_Social_Drones_Proxemics)
- [확인한 README 고정 링크](https://github.com/RobinBretin/VR_Social_Drones_Proxemics/blob/09f47b432d4997969d90b6fce9ad40ed474ca93d/README.md)
- README는 이 연구를 위한 Unity 프로젝트라고만 설명한다. 웹 저장소 상위 트리에 `3D_models_GitHub`, `Data_Github`, README가 확인된다.
- **저자 전체 명단·연도·venue·DOI·표본수·cue 채널·움직임 과제·closed-loop·결과는 미확인.** 소유자 계정이 논문의 완전한 저자명단을 의미하지 않는다. GitHub 수정 연도를 출판연도로 사용하지 않는다. README로부터 costmap 실험 또는 planner 없는 연구라고도 단정하지 않는다.

### HCI-05

- 확인 제목: *Co-existing With Drones: A Virtual Exploration of Proxemic Behaviours and Users’ Insights on Social Drones*.
- [연구 관련 자료 저장소](https://github.com/RobinBretin/Co-existing-With-A-Drone)
- [확인한 README 고정 링크](https://github.com/RobinBretin/Co-existing-With-A-Drone/blob/5638574502a712bf8897477f9f34fdfd712d1a8a/README.md)
- README의 data 설명: IPQ/RoSAS/demographics 및 참가자 ID, height/framing, 사람·드론 xyz, 거리, 참가자 속도, 시간. 실제 데이터나 실험 프로토콜을 분석한 것은 아니다.
- **저자·연도·venue·DOI·논문 결과 미확인.** 참가자 속도가 로그에 있다는 사실은 사람이 자유 보행했거나 드론이 그 속도로 재계획했다는 증거가 아니다. Framing 조건이 explicit on-drone display였는지도 판단 불가.

## 확인 대기 및 citation chasing

| 항목 | 접근 가능한 실제 링크 / 발견 위치 | 현재 상태 |
|---|---|---|
| *Mapping Safe Zones for Co-located Human-UAV Interaction* | [요청서 arXiv 링크](https://arxiv.org/abs/2409.01768) | 접속 정책 차단. 제목–ID 일치, 저자·연도·발표형태·결과·후속/인용 연구 미검증 |
| *Aerial Flight Paths for Communication* | 요청서 제목; 정확 제목 GitHub repository 검색 | 관련 원문/논문 URL 확보 실패. 요청서의 2021을 확정 서지로 쓰지 않음 |
| *I see your gesture: A VR-based study of bidirectional communication between pedestrians and automated vehicles* | HCI-01 참고문헌 [13]에 Michael Ray Epke, Lars Kooijman, Joost C. F. de Winter, 2021, Journal of Advanced Transportation 5573560, [DOI 10.1155/2021/5573560](https://doi.org/10.1155/2021/5573560) | **다른 논문의 참고문헌에서 서지만 확인**. 원문·결과·시스템 연결 미검증. recognition/response 연계에 가까운 후속 확인 후보 |
| *External HMI for self-driving vehicles: Which information shall be displayed?* | HCI-01 참고문헌 [14]에 Stefanie M. Faas, Lesley-Ann Mathis, Martin Baumann, 2020, TRF 68, 171–186, [DOI 10.1016/j.trf.2019.12.009](https://doi.org/10.1016/j.trf.2019.12.009) | reference-only. 감지/의도/행동 신호의 차별성 검증에 필요한 후보. 결과를 추정하지 않음 |
| *External communication of automated vehicles in mixed traffic: Addressing the right human interaction partner in multi-agent simulation* | HCI-01 참고문헌 [33]에 Maximillian Hübner, Alexander Feierle, Michael Rettenmaier, Klaus Bengler, 2022, TRF 87, 365–378, [DOI 10.1016/j.trf.2022.04.017](https://doi.org/10.1016/j.trf.2022.04.017) | reference-only. recipient ambiguity는 지상 분야에도 명시적 후보 문헌이 있어 새 문제라고 단정 금지 |

## 검색 기록과 접근 실패

자료원: GitHub repository search, 연구 저장소 README, 저자 웹사이트의 공개 GitHub 저장소에 저장된 논문 PDF. 해당 PDF는 GitHub에 실제 존재하는 정적 파일을 Git HTTPS로 읽었으며, 차단된 사이트를 다른 서비스에 대리 다운로드시키지 않았다. PDF를 본 프로젝트에 복제·재배포하지 않는다.

| 검색/접근 | 결과 및 처리 |
|---|---|
| GitHub 정확구문 `Mapping Safe Zones`, `2409.01768`, `Aerial Flight Paths` | repository 검색 0건. 문헌 부재 증거 아님 |
| `Harnessing Social Cues` | RobinBretin 저장소 1건, README 확인 |
| `human drone communication`, `drone intent`, `moving pedestrians robot` | 학생 프로젝트/관제/예측 데이터 등 직접 논문 관련성이 확인되지 않은 결과는 근거에서 제외 |
| `pedestrian eHMI` | coupled-sim-evasive, gazes-ehmi-crowdsourcing, text-crowdsourced, PedSUMO 발견. 본 질문에 가까운 coupled-sim 논문으로 추적 |
| 확장 `in:readme` 검색 | GitHub 429 Too Many Requests. 동일 검색 반복 중단 |
| bazilinskyy/coupled-sim-evasive | README의 논문명·논문 저자·실험 설명 확인 후 저자 웹사이트 GitHub 저장소로 추적 |
| bazilinskyy/bazilinskyy.github.io | 공개 Git 저장소 HEAD `d2b85fc385e0ca74a58b174edb9084b582db08a4`. 논문 2편 PDF를 직접 읽고, 1편 초록 확인. 논문 저자판 표기·서지 충돌·결과 제한 기록 |
| arXiv/Crossref/OpenAlex | 앞선 동일 환경 세션에서 HTTPS CONNECT 403. 현재 작업에서도 학술 자료원 정책 차단이 상위 작업에서 확인됨. publisher/DOI 페이지 독립 조회 및 최신 인용관계 확인 미완료 |

포함 기준: 사람이 이동 로봇의 외부 신호에 반응하는 실험, 상태/의도/행동 메시지의 해석, 표시와 움직임의 연결을 직접 다루는 자료. 제외/하위 우선순위: operator-to-drone 명령 UI, 단순 객체 인식 코드, 실제 논문과 연결되지 않은 학생 프로젝트, 출력 수를 늘리기 위한 무관 연구.

## 통합 연구에 대한 독립 판단

1. **명시적 신호와 움직임이 함께 반응을 만든다.** 사람의 현재/과거 경로만 입력으로 쓰던 predictor는 표시로 인해 바뀐 행동에 오차가 증가할 수 있다. 이것은 검증할 가설이지 여기서 확인한 논문의 드론 결과가 아니다.
2. **표시가 계획의 약속이라면 약속 유효기간·재계획 갱신 규칙이 필요하다.** HCI-01은 경로와 신호의 불일치라는 실제 관찰 근거를 준다. 임의로 늦은 cue를 baseline으로 삼아 개선을 만드는 대신, 같은 predictor/planner 아래 합리적인 display update baseline을 비교해야 한다.
3. **지시와 의도를 섞지 않는다.** `내가 오른쪽으로 간다`와 `당신이 왼쪽으로 가라`는 별도 인터페이스다. `당신을 감지했다`는 양보 약속도 안전 보장도 아니다. 표시 정책의 뜻을 preregistration/설계 문서에 명시한다.
4. **Closed-loop와 replay를 구분한다.** 고정 replay는 정보 해석의 통제 실험에 유용하지만, 사람이 행동을 바꾸고 드론이 재예측·재계획해야 하는 통합 시스템 주장을 그것만으로 검증할 수 없다.
5. **신규성은 아직 미확정이다.** 항공 관련 두 핵심 원문과 예측/계획 동시 최적화 선행연구를 확인하기 전 “최초 통합”을 주장할 수 없다. 이번에 확인한 증거만으로는, 재계획–표시 일관성 및 보행 반응 평가가 근거 있는 후보라는 수준까지 판단한다.


## 교차 검토 및 PI 통합안 재심사

`agent_methods.md`, `agent_robotics.md`, `integrated_study.md`를 읽은 뒤 작성한 후속 검토다. 위 독립 문헌 판단과 구별한다. **판정: 하나의 통합 연구로 조건부 진행, 신규성 확정은 보류.** 정지 참가자·고정 동영상 실험으로 축소하지 않고 반응 데이터 수집–모형–독립 폐루프 평가를 연결한 점, 3D costmap을 전제로 두지 않은 점, 표시가 있는 강한 기준을 둔 점을 수용한다.

### 핵심 수정 1: 신호 조건화의 필요성과 행동 조건화의 이득을 분리

현재 B11(action+signal conditioned) 대 B01(conventional predictor + accurate display)은 행동 조건화와 신호 조건화를 함께 바꾸므로 두 효과의 합성 비교다. Robotics가 확인한 MATS/Trajectron++ 때문에 action conditioning 자체는 특히 강한 기준으로 취급해야 한다. **signal-conditioned prediction의 추가 가치를 중심 주장으로 삼으려면 action-only predictor + 동일한 표시 정책을 실제 폐루프 주비교군으로 두는 것이 명확하다.** 데이터·구조·용량·계획 목적함수는 맞추고 신호 입력만 제거한다. offline ablation은 필요하지만, 그 예측 차이가 다른 계획 후보 선택과 인간 행동을 유발하는 폐루프 효과까지 대신 검증하지 못한다.

예산상 인간 조건을 추가하기 어렵다면 기존 B01을 강한 action-conditioned/no-signal-input 기준으로 재정의하고, history-only/CV는 기술 benchmark로 유지할 수 있다. 다만 그렇게 바꾸면 기존 2×2의 첫 요인은 “conventional vs reciprocal”이 아니라 “signal input conditioning off/on”으로 다시 정의해야 한다. 이는 선택 가능한 실험안이며, 실제 기여 주장을 먼저 정한 뒤 조건표·분석 대비를 일관되게 수정해야 한다.

### 핵심 수정 2: 충돌 위기 차량 연구에서 높은 드론 운항으로의 전이를 가설로 유지

HCI-01은 약 1초 반응시간, 음향 없음, 30 km/h 접근 차량, 물리적으로 같은 공간을 사용하는 보행자라는 조건이다. 손이 닿지 않는 높이의 드론은 다르다. 수평 투영이 교차한다는 이유만으로 사람에게 동일한 충돌 위협이나 양보 필요가 발생하지 않는다. 따라서 자동차 연구의 효과크기·후퇴 행동·긴급 반응 메커니즘을 드론 파일럿의 기대 결과나 검정력 입력으로 그대로 옮기면 안 된다.

PI안의 상공 통과 회피 규칙은 운영 제약으로 타당한 후보이나, **사람도 드론을 피해 양보해야 한다는 과제 지시를 넣어 상호 적응을 인위적으로 만들지 않는다.** 평소 목적지로 걷는 참가자가 실제로 속도/경로를 바꾸는지, 드론이 일방적으로 기다리는 것보다 상호 조정이 필요한 상황인지 먼저 확인한다. 사람 반응이 작다면 그것은 신호 이해 실패와 별개로, 해당 순항 환경에서 복잡한 반응 모형의 실익이 작을 가능성이다. 항공 고유 기여는 검증할 주장이지 사전 결론이 아니다.

### 핵심 수정 3: 신호와 계획이 동일한 정보가 되는 조건을 명시

모든 계획에 항상 하나의 고정된 신호만 대응하고 동일 행동에서 신호가 변하지 않으면, cue 입력의 추가 정보와 행동 입력이 혼동된다. 안전하고 의미가 일관된 동일 행동 후보에서 **cue 제공/미제공**이 둘 다 존재하도록 수집 설계를 유지해야 한다. 이때 “신호가 없는 것”은 무조건 인지하지 못한 상태와 동일하지 않다. 기체 움직임 자체의 implicit cue는 모든 조건에 남아 있다. 반응모형에 신호를 넣었다는 사실만으로 explicit communication의 인과 효과가 식별되지 않는다.

### 핵심 수정 4: 신호의 송출과 사람의 접근 가능성을 구분

높이·기체 yaw·기체 tilt·표시장착면·거리 때문에 표시가 송출되어도 보행자의 시야에 없거나 너무 작을 수 있다. 최소 로그에 렌더링된 신호의 화면/시야 내 존재, 시각도 또는 거리·장착면 방향 등 가독성 관련 상태를 포함하는 것이 좋다. 이것은 **실제 응시/인지 여부의 증거가 아니다.** 고개 방향을 eye gaze로 부르지 않는 PI안의 주의는 유지한다. 또한 신호를 못 봤다고 보고한 trial을 본 분석에서 사후 제외하면 조건 효과가 편향될 수 있으므로 intention-to-treat 기준의 전체 trial 분석과 사전 정의된 보조 분석을 분리한다.

### 남는 의견과 확인 사항

Methodology의 “공동 지연”과 PI안의 “사람 추가 이동시간 + 드론 효율 허용폭”은 모두 가능한 목적이다. 후자는 인간 중심 주장을 더 직접적으로 반영하되 허용폭과 timeout 처리·불편감 해석을 사전 정의해야 한다. 제안 시스템이 사람에게 더 명확하게 압박하여 시간을 줄였는지는 보조지표로 확인한다. 실제 표시가 안정적으로 읽히는지, 반응이 바뀌는지, signal input의 추가 이득이 있는지의 순서로 검증하는 것이 중요하다.

추가 원문 점검: 저자 공식 웹사이트 저장소의 전체 tracked 파일명에서 `epke`, `gesture`, `bidirect`, `kooijman`을 검색했지만 *I see your gesture*의 파일은 발견하지 못했다. 해당 문헌은 참고문헌 기반 LEAD로 유지하며 원문 검증으로 격상하지 않았다. 검색 결과 없음은 논문 미존재가 아니다.

## 최종 수정안 재심사 (2026-12-02, Asia/Seoul)

PI의 수정된 `integrated_study.md` 및 `comparison.md`, `summaries.md`를 확인했다. 다음 반영을 수용한다: (1) B01을 강한 행동 조건부 예측 + 정확한 표시 기준으로 두고 B11의 명시적 신호 이력·노출 표현을 비교, (2) 결정론적 행동→신호에서 입력 중복 가능성을 인정, (3) 같은 운동 조건 안에서 신호 on/off 자료 확보, (4) 자동차 near-collision에서 높은 드론 운항으로의 전이 제한, (5) 송출·가시성·인지 구분 및 못 본 trial의 사후 제외 금지. **단일 통합 연구계획으로 조건부 적합**이며, 문헌의 신규성 또는 실험 성능을 승인한 것은 아니다.

`comparison.md`와 `summaries.md`의 P01/P02/P10 및 드론 확인 대기 항목에서 이번 검증 범위의 사실 오류는 발견하지 못했다. 특히 P01의 충돌 감소 비유의, 한 시나리오에서만 유의한 이해도, 사람에게 피할 방향을 지시한 화살표, 자율 planner 부재가 구분되어 있다.

남아 있는 편집 정렬 두 곳을 PI에 전달했다. §4의 “제안 모델에서만 후보 행동·신호의 조건부 반응을 추가”는 §7의 새 기준과 어긋나므로, 기준과 제안 모두 행동 조건화하며 제안은 상세 신호 이력·노출 표현을 추가한다고 고쳐야 한다. §1 중심질문도 단방향 예측과의 비교가 아니라 이미 행동 조건부 예측·정확한 표시를 제공하는 강한 기준 대비 추가 가치에 맞춰 쓰는 것이 정확하다. 이는 새 연구 범위 확대가 아니라 반영된 비교 설계와 서술을 일치시키는 수정이다.
