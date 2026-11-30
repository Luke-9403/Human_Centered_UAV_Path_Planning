# 근거와 문헌 확인 상태

검토일: 2026-11-30 (Asia/Seoul). 연구 소개본의 근거 부록이다. 논문 원문을 확인한 체계적 문헌고찰로 해석하면 안 된다.

## 검색과 접근 범위

사용자가 제공한 문헌을 출발점으로 정확 제목 및 주요 구문을 검색했다. GitHub 웹 검색·공식 프로젝트 README·저장소 서지정보는 접근 가능했다. arXiv, Crossref, OpenAlex 및 공식 학술지 페이지 요청은 프록시 CONNECT 403으로 실패했다. 공식 연구자료·코드·데이터 저장소를 포함하고, 무관한 상업·일반 저장소는 제외했다. 저장소 검색에서 결과가 없는 것은 논문 부재를 의미하지 않는다. 인용·후속 연구의 체계적 추적은 미완료다.

논문 표본수·효과크기·실험 결과·동료심사 여부는 접근한 자료가 직접 뒷받침하지 않으면 기록하지 않았다. 아래 DOI도 공식 저장소의 BibTeX를 확인한 수준이며 출판사와의 독립 교차검증은 남아 있다.

## 실제 확인한 자료

| ID | 출처 | 직접 확인 범위 | 소개본에서의 용도 |
|---|---|---|---|
| H1 | [Co-existing With Drones 연구 관련 데이터 아카이브](https://github.com/RobinBretin/Co-existing-With-A-Drone/tree/5638574502a712bf8897477f9f34fdfd712d1a8a) | README: 고도/framing 조건, 사람·드론 xyz, 거리·속도·시간 기록 설명. 데이터 분석·논문 원문 미검증 | A1의 단순 고도·3D 기록 신규성 위험 |
| H2 | [Harnessing Social Cues 관련 Unity 프로젝트](https://github.com/RobinBretin/VR_Social_Drones_Proxemics/tree/09f47b432d4997969d90b6fce9ad40ed474ca93d) | README: VR·social cues·proxemics 연구 프로젝트 존재. 결과·서지 미검증 | A2의 직접 경쟁 연구 후보 |
| R1 | [MADER](https://github.com/mit-acl/mader) | 공식 README/BibTeX: Tordesillas & How, 2021, T-RO 제목과 의존성 | B1 연속 다중 드론 궤적 계획 비교 후보 |
| R2 | [Robust MADER](https://github.com/mit-acl/rmader) | 공식 BibTeX: ICRA 2023, DOI 10.1109/ICRA48891.2023.10161244. 다른 RA-L/preprint 버전과 구분 | 통신 지연 연구 중복 및 구현 부담 |
| R3 | [Lifelong MAPF / RHCR](https://github.com/Jiaoyang-Li/RHCR) | README: AAAI 2021 논문 표기, rolling-horizon 계획, 구현·라이선스 안내 | B1의 지속 목표 경로 재계획 비교 후보 |
| R4 | [NavRL](https://github.com/Zhefan-Xu/NavRL) | 공식 BibTeX: RA-L 2025, 10(4):3668–3675, DOI 10.1109/LRA.2025.3546069; Isaac Sim 요구 | 최신 동적 비행 비교 후보, 초기 재훈련 제외 |
| R5 | [SocNavBench](https://github.com/CMU-TBD/SocNavBench) | README: 실제 보행 데이터 기반 시나리오 설명, arXiv:2103.00047. 최종 저널 서지 미검증 | B2 평가 설계 참고; 인간–드론 반응의 대체 자료는 아님 |

전체 저자명, 자료 설명, 미검증 항목과 연구별 판단은 [HCI 검토](reviews/hci_review.md), [Robotics 검토](reviews/robotics_review.md), [Methodology 검토](reviews/methods_review.md)에 있다. 공개 코드는 존재를 확인했으며 설치·실행 또는 성능 재현은 하지 않았다.

## 아직 확인해야 하는 출발 문헌

아래 제목·연도는 **제공된 검색 단서**다. 정확한 서지나 존재·출판 상태를 확정한 인용이 아니다.

1. Social Drones: A Review and Research Agenda (제공 연도 2019)
2. Above and Beyond: A Scoping Review of Domains and Applications for Human-Drone Interaction (2022)
3. Preferred Distance in Human–Drone Interaction (2024)
4. Co-existing with Drones (2024): H1로 관련 자료 존재만 확인; 정확 출판서지·본문 미검증
5. Mapping Safe Zones for Co-located Human-UAV Interaction (2024), [제공 arXiv 링크](https://arxiv.org/abs/2409.01768): 원문·후속·인용 연구 미검증
6. Aerial Flight Paths for Communication (2021)
7. DroDelivery (2025)
8. Delivery from the Sky (2026)
9. Lifelong Multi-Agent Path Finding in Large-Scale Warehouses (2021): R3 이상 검증 필요
10. MADER / Robust MADER: R1/R2의 버전별 원문·최종 서지 검증 필요
11. NavRL: Learning Safe Flight in Dynamic Environments (2025): R4의 출판사 교차검증·원문 필요
12. Evaluation of Socially-Aware Robot Navigation (2022)
13. SocNavBench: R5의 최종 게재 정보·원문 필요
14. Safety-aware Predictive Motion Planning for Close-range Human-UAV Collaboration (2026)
15. Low-altitude Multi-UAV Cooperative Delivery: 특정 논문이 아닌 최신 연구 검색 범주
16. Nonlinear Model Predictive Control for Human-Robot Handover with Application to the Aerial Case (2022)

## 검증 재개 절차

학술 자료원 접근이 가능해지면 제목·저자·연도·DOI·출판 버전을 Crossref/출판사와 대조하고, 원문에서 조건·참가자·결과·한계를 기록한다. 핵심 논문의 참고문헌과 후속 인용을 추적한 다음 각 A1–B2와 실제 중복을 비교한다. Abstract-only, metadata-only, full-text 확인을 별도 표시한다. 최신 SCI/SCIE 및 JCR는 공식 출처와 기준 연도를 확보하기 전까지 미확인으로 유지한다.
