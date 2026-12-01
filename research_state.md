# 연구 진행 상태

업데이트: 2026-12-02 (Asia/Seoul).

## Current Phase

사용자의 수정 방향에 따라 **moving human–moving drone의 단일 통합 연구**로 전환했다. 초기 범위 문헌조사·다중 에이전트 검토·잠정 연구계획을 작성했다. 완전한 체계적 문헌고찰·신규성 검증·실험 수행은 미완료다.

## Completed Tasks

- 비교 대상 10편의 실제 논문 링크, evidence level, 한국어 요약, 비교표, CSV 작성.
- 저자 공개 PDF 2편과 공식 PMLR proceedings PDF 1편의 관련 원문을 읽음. 나머지는 저자 초록·공식 문서·일부 소스 확인.
- 세 실제 subagent가 독립 검토→상호검토→PI안 재심사를 수행했고 수정된 계획을 기록함.
- 단일 연구 RQ·반응 데이터·조건부 예측·공통 계획기·표시 규칙·독립 인간 평가·통계·개발 요구사항 작성.
- 대조군을 단순 예측에서 action-conditioned prediction+동일 표시로 강화. 표시 정보 중복 가능성 및 송출/인지 차이를 명시.
- 기존 4페이지 PDF·A1–B2 프로그램은 초기안으로 보존하고 README의 현재 안내를 새 문서로 교체.

## Key Findings / Decisions

P01 원문에서 실제 동적 상황의 일회성 표시–행동 불일치를 확인했다. 충돌 감소는 유의하지 않았으므로 README의 경향을 효과 입증으로 확대하지 않는다. P03 MATS는 행동 조건부 예측–MPC가 이미 존재한다는 직접 근거다. 이런 조합 자체를 최초로 주장하지 않는다.

초기에는 같은 action→cue 매핑·표시 시점·갱신 규칙을 모든 방법에 적용한다. AI의 기여는 그 정보 아래 인간 반응을 모델링하여 경로 선택을 개선하는지로 제한한다. cue가 계획의 결정론적 함수이면 추가 입력이 중복일 수 있다. 이를 반증 가능한 가설로 둔다.

## Evidence Status

- **원문 관련 절 확인:** Get out of the way! 저자판, How should eHMIs behave? 출판형식 PDF, MATS 공식 proceedings PDF.
- **초록/문서·소스 확인:** Stopping by looking, Trajectron++, Social GAN, AgentFormer, Crowd-Robot Interaction, Relational Graph Learning, Adaptive Meta-Learning.
- **드론 원문 미확보:** Mapping Safe Zones, Aerial Flight Paths for Communication, Harnessing Social Cues, Co-existing With Drones. 빈약한 README로 신규성을 판단한 앞선 해석은 철회.
- **미실행:** 신규 모델 학습, baseline 성능 재현, VR 시스템 개발, 인간 모집/실험, 실제 비행, 실제 검정력 시뮬레이션.

## Remaining Tasks / Blocking Issues

1. 학술 자료원 네트워크 접근 후 핵심 HDI·통신 계획·최신 2024–2026 문헌 및 인용 관계를 검증한다. 현재 적용된 정책은 package-manager preset이며 학술 도메인 추가 초안은 적용되지 않았다.
2. 명시적/암묵적 communication planning 및 bidirectional eHMI 원문과 본 계획의 실제 중복을 비교한다.
3. 자연스러운 동적 만남에서 인간 반응과 표시 가독성이 충분한지 확인할 파일럿을 준비한다. IRB 이전 참가자 모집·수집은 하지 않는다.
4. 관측 상태, 계획 주기, 표시 유효기간, 실험실 보행 방식, 장비 제약을 정하고 공통 baseline을 구현한다.
5. 안전한 action–cue 자료의 지원 범위, 독립 참가자 분할, 최소 의미 효과와 검정력 계획을 확정한다.

## Next Actions

`literature/comparison.md`의 P01/P03/P04부터 연구자가 비교하고, 미확인 HDI 원문을 보완한다. 주력 후보는 `integrated_study.md`의 단일 연구다. 실험 결과나 최신성 검증 전에 논문 채택 가능성·최초성·실제 안전성을 확정하지 않는다.
