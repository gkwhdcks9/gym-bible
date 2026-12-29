# Gym Bible · 운동을 시작하게 만드는 화면 설계 · 설계 기록

## 사용자 경험

지도에서 소속 체육관을 선택하고 운동을 시작·종료한다. 방문일 수와 누적 이용 시간을 구분해 시즌 순위를 보여준다. 경쟁 참여와 대표 이미지 공개는 회원이 선택한다. 체육관 수상 이력과 현재 대표 회원 기록은 따로 관리한다.

## 시스템 구조 후보

~~~mermaid
flowchart LR
  A[Flutter 화면] --> B[인증과 서버 함수]
  B --> C[(PostgreSQL)]
  C --> D[방문 기록과 순위 집계]
  D --> A
  B --> E[가명 행동 로그]
~~~

지도 마커와 배지를 표현할 화면에는 Flutter, 관계형 데이터와 공간 검색에는 Supabase와 PostgreSQL을 검토했다. 개발 전이므로 기술 선택과 성능은 확정되지 않았다.

## 데이터 관계

~~~mermaid
erDiagram
  PROFILE ||--o{ MEMBERSHIP : joins
  GYM ||--o{ MEMBERSHIP : has
  PROFILE ||--o{ SESSION : starts
  GYM ||--o{ SESSION : hosts
  SESSION ||--o{ EXERCISE_LOG : contains
  EXERCISE ||--o{ EXERCISE_LOG : identifies
  SEASON ||--o{ RANKING : groups
  PROFILE ||--o{ RANKING : earns
~~~

회원과 체육관을 소속 기록으로 연결한다. 체육관에 방문한 세션과 세션 안의 운동 종목 기록을 분리해야 여러 종목을 수행해도 방문 횟수가 부풀지 않는다.

## 서버 처리 제안

| 요청 | 처리 기준 | 예외와 확인할 점 |
|---|---|---|
| GET /gyms | 지도 범위에 맞는 헬스장과 공개 대표 이미지 | 위치 권한이 없으면 지역 검색 |
| POST /sessions/start | 본인과 활성 소속을 확인하고 서버 시각 기록 | 이미 진행 중인 세션은 409 |
| POST /sessions/{id}/end | 본인 소유 세션을 종료하고 결과 코드 반환 | 같은 요청을 재전송해도 최초 결과 유지 |
| GET /rankings | 체육관·시즌·부문별 조회 | 공개 동의와 최소 표본 기준 적용 |
| PATCH /me | 본인 프로필과 공개 설정 변경 | 다른 회원 정보 수정 차단 |

## 구현 후 확인할 항목

- 통신 장애 후 종료 요청을 반복해도 방문 횟수와 시간이 한 번만 집계되는지 확인한다.
- 날짜 경계, GPS 오차, 미종료 세션을 나눠 시험한다. 방문 인증만으로 운동 강도나 건강 개선을 추론하지 않는다.
- 경쟁 참여를 철회하면 공개 화면에서 이미지가 내려가는지 확인한다.
- 순위 직접 수정을 차단하고 실시간 집계 지연과 실패를 구분한다. 지연 시 확인되지 않은 인원을 0명으로 표시하지 않는다.

[출시 후 실험 계획](experiments.md)

[프로젝트 개요로 돌아가기](../README.md)
