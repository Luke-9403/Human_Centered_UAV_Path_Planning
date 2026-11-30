# Human-Centered Aerial Robotics

인간과 초저고도 서비스 드론이 생활공간을 공유하기 위한 연구 프로그램입니다. 인간의 개인 공간·의도 이해·다중 드론 반응을 모델링하고, 이를 안전 제약을 유지하는 경로 계획으로 연결하는 방안을 다룹니다.

**[4페이지 연구 소개 PDF](docs/research_brief.pdf)** · **[소개본 읽기](research_brief.md)**

소개본은 연구 비전, A1–A3/B1–B2의 핵심 질문, 실험·검증 방법, 추진 순서와 첫 4주 계획으로 구성됩니다.

| 연구 | 주제 | 현재 권고 |
|---|---|---|
| A1 | 소량 데이터 기반 개인별 동적 3D 개인 공간 모델 | 선행연구 차별화·측정 타당성 확인부터 |
| A2 | 드론의 이동 의도 표시와 행동 예측 | 방향 불일치 중심으로 범위 축소 |
| A3 | 다중 드론의 집단적 불편감 | 핵심 선행연구 확인 전 보류 |
| B1 | 높이 제한 공간의 다중 드론 교통 | 기존 방법의 실패 조건 탐색부터 |
| B2 | 인간 데이터 기반 사회적 자율비행 | A1 검증 후 독립 인간 평가로 확장 |

현재 문서는 **연구 제안**이며 실험 결과 또는 신규성 확정 보고서가 아닙니다. 일부 공식 연구 저장소는 확인했으나 학술 원문 접근 제한으로 전체 문헌조사와 최신 SCI/SCIE·JCR 확인은 미완료입니다.

- [근거와 문헌 확인 상태](evidence/README.md)
- [독립 검토 및 계획 수정](evidence/review_decisions.md)
- [연구 진행 상태와 남은 작업](research_state.md)
- [가정 기반 실험 부담 검산](evidence/feasibility/trial_budget.json)

PDF 재생성: Python 3, Pandoc, WeasyPrint 66.0(및 해당 시스템 의존성), Noto Sans CJK 글꼴이 설치된 환경에서 `python scripts/build_brief.py`를 실행합니다. 소개본의 원본은 `research_brief.md`입니다. HTML과 PDF는 생성 결과입니다.
