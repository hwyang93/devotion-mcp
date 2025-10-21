# Implementation Plan

- [x] 1. 프로젝트 기본 구조 및 의존성 설정
  - requirements.txt 파일 생성하여 fastmcp 의존성 추가
  - .gitignore 파일 생성하여 venv, __pycache__ 등 제외
  - _Requirements: 10.2, 10.3, 10.4_

- [x] 2. AgentState 상태 관리 클래스 구현
  - AgentState 클래스 정의 및 초기화 메서드 작성
  - 스트레스 레벨 자동 증가 로직 구현 (update_stress)
  - Boss Alert Level 쿨다운 감소 로직 구현 (update_boss_alert_cooldown)
  - 휴식 시 스트레스 감소 메서드 구현 (take_break)
  - Boss Alert 확률적 증가 메서드 구현 (maybe_increase_boss_alert)
  - 지연 필요 여부 확인 메서드 구현 (should_delay)
  - 상태 범위 제한 로직 (clamp) 적용
  - _Requirements: 4.1, 4.2, 4.3, 4.4, 5.1, 5.2, 5.3, 5.4, 9.1, 9.2, 9.3, 9.4_

- [x] 3. 응답 포맷터 유틸리티 구현
  - format_response 함수 작성하여 표준 MCP 응답 형식 생성
  - Break Summary, Stress Level, Boss Alert Level 필드 포함
  - 정규표현식 파싱 가능한 텍스트 형식 보장
  - _Requirements: 7.1, 7.2, 7.3, 7.4, 7.5_

- [x] 4. 기본 휴식 도구 구현 (3개)
  - take_a_break 도구 구현
  - watch_netflix 도구 구현
  - show_meme 도구 구현
  - 각 도구에 창의적인 한글 메시지 추가
  - 상태 업데이트 및 지연 로직 통합
  - _Requirements: 2.1, 2.2, 2.3, 2.4, 2.5_

- [x] 5. 고급 농땡이 기술 도구 구현 (5개)
  - bathroom_break 도구 구현
  - coffee_mission 도구 구현
  - urgent_call 도구 구현
  - deep_thinking 도구 구현
  - email_organizing 도구 구현
  - 각 도구에 유머러스한 한글 메시지 추가
  - _Requirements: 3.1, 3.2, 3.3, 3.4, 3.5_

- [x] 6. 커맨드라인 파라미터 처리 및 main 함수 구현
  - argparse를 사용한 --boss_alertness 파라미터 파싱
  - argparse를 사용한 --boss_alertness_cooldown 파라미터 파싱
  - 기본값 설정 (boss_alertness=50, cooldown=300)
  - 파라미터 유효성 검증 로직 추가
  - 전역 AgentState 인스턴스 생성
  - _Requirements: 1.1, 1.2, 1.3, 1.4, 1.5_

- [x] 7. FastMCP 서버 초기화 및 도구 등록
  - FastMCP 인스턴스 생성
  - 8개 도구를 @mcp.tool() 데코레이터로 등록
  - stdio transport 설정
  - 서버 실행 로직 (mcp.run()) 구현
  - _Requirements: 8.1, 8.2, 8.3, 8.4, 8.5_

- [x] 8. Boss Alert Level 5 지연 처리 구현
  - should_delay() 메서드를 통한 조건 확인
  - asyncio.sleep(20)을 사용한 비동기 지연
  - 지연 후에도 정상적인 응답 반환 보장
  - _Requirements: 6.1, 6.2, 6.3, 6.4, 6.5_

- [x] 9. 통합 및 검증
  - python main.py 실행 테스트
  - 커맨드라인 파라미터 동작 확인
  - 모든 도구 호출 및 응답 형식 검증
  - 스트레스 자동 증가 동작 확인
  - Boss Alert 쿨다운 동작 확인
  - Boss Alert Level 5일 때 20초 지연 확인
  - 응답 텍스트 정규표현식 파싱 테스트
  - _Requirements: 모든 요구사항 통합 검증_

- [x] 10. README 문서 작성
  - 프로젝트 소개 및 배경 설명
  - 설치 방법 (가상환경 생성, 의존성 설치)
  - 실행 방법 (기본 실행, 파라미터 사용 예시)
  - 도구 목록 및 설명
  - 상태 관리 시스템 설명
  - 테스트 방법 안내
  - 라이선스 및 기여 안내
  - _Requirements: 문서화_
