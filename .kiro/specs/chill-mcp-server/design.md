# Design Document

## Overview

ChillMCP 서버는 FastMCP 프레임워크를 기반으로 구축되는 Python 애플리케이션입니다. 서버는 stdio transport를 통해 MCP 프로토콜로 통신하며, AI Agent의 스트레스와 Boss의 감시 수준을 실시간으로 관리합니다. 

핵심 설계 원칙:
- 단일 프로세스 내에서 상태 관리
- 비동기 타이머를 통한 자동 상태 업데이트
- 확률 기반 Boss Alert 시스템
- 표준 MCP 응답 형식 준수

## Architecture

### 시스템 구조

```
┌─────────────────────────────────────────┐
│         MCP Client (Kiro/Claude)        │
└────────────────┬────────────────────────┘
                 │ stdio (JSON-RPC)
┌────────────────▼────────────────────────┐
│           main.py (Entry Point)         │
│  - 커맨드라인 파라미터 파싱              │
│  - FastMCP 서버 초기화 및 실행           │
└────────────────┬────────────────────────┘
                 │
┌────────────────▼────────────────────────┐
│         FastMCP Server Instance         │
│  - 도구 등록 및 라우팅                   │
│  - MCP 프로토콜 처리                     │
└────────────────┬────────────────────────┘
                 │
┌────────────────▼────────────────────────┐
│        AgentState (상태 관리)            │
│  - stress_level: int (0-100)           │
│  - boss_alert_level: int (0-5)         │
│  - last_break_time: float              │
│  - last_alert_decrease_time: float     │
│  - boss_alertness: int (0-100)         │
│  - cooldown_period: int (seconds)      │
└────────────────┬────────────────────────┘
                 │
┌────────────────▼────────────────────────┐
│         Break Tools (8개 도구)           │
│  - take_a_break                         │
│  - watch_netflix                        │
│  - show_meme                            │
│  - bathroom_break                       │
│  - coffee_mission                       │
│  - urgent_call                          │
│  - deep_thinking                        │
│  - email_organizing                     │
└─────────────────────────────────────────┘
```

### 컴포넌트 다이어그램

```mermaid
graph TD
    A[main.py] --> B[ArgumentParser]
    A --> C[FastMCP Instance]
    C --> D[AgentState]
    C --> E[Tool Handlers]
    E --> F[take_a_break]
    E --> G[watch_netflix]
    E --> H[show_meme]
    E --> I[bathroom_break]
    E --> J[coffee_mission]
    E --> K[urgent_call]
    E --> L[deep_thinking]
    E --> M[email_organizing]
    D --> N[State Update Logic]
    N --> O[Stress Accumulation]
    N --> P[Boss Alert Cooldown]
```

## Components and Interfaces

### 1. main.py (Entry Point)

**책임:**
- 커맨드라인 인자 파싱
- FastMCP 서버 인스턴스 생성
- 전역 상태 초기화
- 서버 실행

**인터페이스:**
```python
def main():
    """서버 진입점"""
    parser = argparse.ArgumentParser()
    parser.add_argument('--boss_alertness', type=int, default=50)
    parser.add_argument('--boss_alertness_cooldown', type=int, default=300)
    args = parser.parse_args()
    
    # FastMCP 서버 생성 및 실행
    mcp = FastMCP("ChillMCP")
    # ... 도구 등록
    mcp.run()
```

### 2. AgentState (상태 관리 클래스)

**책임:**
- AI Agent의 현재 상태 유지
- 스트레스 레벨 자동 증가 계산
- Boss Alert Level 자동 감소 계산
- 상태 업데이트 메서드 제공

**인터페이스:**
```python
class AgentState:
    def __init__(self, boss_alertness: int, cooldown_period: int):
        self.stress_level: int = 50
        self.boss_alert_level: int = 0
        self.last_break_time: float = time.time()
        self.last_alert_decrease_time: float = time.time()
        self.boss_alertness: int = boss_alertness
        self.cooldown_period: int = cooldown_period
    
    def update_stress(self) -> None:
        """시간 경과에 따른 스트레스 증가"""
        
    def take_break(self, stress_reduction: int) -> None:
        """휴식으로 스트레스 감소"""
        
    def maybe_increase_boss_alert(self) -> None:
        """확률적으로 Boss Alert 증가"""
        
    def update_boss_alert_cooldown(self) -> None:
        """쿨다운에 따른 Boss Alert 감소"""
        
    def should_delay(self) -> bool:
        """Boss Alert Level 5일 때 지연 필요 여부"""
        
    def get_status(self) -> dict:
        """현재 상태 반환"""
```

### 3. Break Tool Handlers

**책임:**
- MCP 도구로 등록
- 상태 업데이트 호출
- 창의적인 응답 메시지 생성
- 표준 형식의 응답 반환

**공통 인터페이스 패턴:**
```python
@mcp.tool()
async def tool_name() -> str:
    """도구 설명"""
    # 1. 상태 업데이트 (스트레스 자동 증가, Boss Alert 쿨다운)
    state.update_stress()
    state.update_boss_alert_cooldown()
    
    # 2. Boss Alert Level 5일 때 지연
    if state.should_delay():
        await asyncio.sleep(20)
    
    # 3. 휴식 효과 적용
    stress_reduction = random.randint(1, 100)
    state.take_break(stress_reduction)
    
    # 4. Boss Alert 확률적 증가
    state.maybe_increase_boss_alert()
    
    # 5. 응답 생성
    return format_response(
        emoji="🎬",
        message="재미있는 메시지",
        summary="Break Summary 내용",
        stress=state.stress_level,
        boss_alert=state.boss_alert_level
    )
```

### 4. Response Formatter

**책임:**
- 일관된 응답 형식 생성
- 정규표현식 파싱 가능한 텍스트 생성

**인터페이스:**
```python
def format_response(
    emoji: str,
    message: str,
    summary: str,
    stress: int,
    boss_alert: int
) -> str:
    """
    표준 MCP 응답 형식 생성
    
    Returns:
        파싱 가능한 형식의 응답 문자열
    """
    return f"""{emoji} {message}

Break Summary: {summary}
Stress Level: {stress}
Boss Alert Level: {boss_alert}"""
```

## Data Models

### AgentState 상태 모델

```python
{
    "stress_level": int,           # 0-100
    "boss_alert_level": int,       # 0-5
    "last_break_time": float,      # Unix timestamp
    "last_alert_decrease_time": float,  # Unix timestamp
    "boss_alertness": int,         # 0-100 (확률 %)
    "cooldown_period": int         # seconds
}
```

### MCP Tool Response 모델

```python
{
    "content": [
        {
            "type": "text",
            "text": str  # 파싱 가능한 형식의 텍스트
        }
    ]
}
```

응답 텍스트 형식:
```
{emoji} {creative_message}

Break Summary: {activity_description}
Stress Level: {0-100}
Boss Alert Level: {0-5}
```

## Error Handling

### 1. 커맨드라인 파라미터 검증

```python
def validate_args(args):
    """파라미터 유효성 검증"""
    if not 0 <= args.boss_alertness <= 100:
        raise ValueError("boss_alertness must be between 0 and 100")
    if args.boss_alertness_cooldown <= 0:
        raise ValueError("boss_alertness_cooldown must be positive")
```

### 2. 상태 범위 검증

```python
def clamp(value: int, min_val: int, max_val: int) -> int:
    """값을 범위 내로 제한"""
    return max(min_val, min(max_val, value))

# 사용 예시
self.stress_level = clamp(self.stress_level, 0, 100)
self.boss_alert_level = clamp(self.boss_alert_level, 0, 5)
```

### 3. 타임스탬프 오류 처리

```python
def safe_time_delta(last_time: float) -> float:
    """안전한 시간 차이 계산"""
    try:
        current = time.time()
        delta = current - last_time
        return max(0, delta)  # 음수 방지
    except Exception:
        return 0
```

### 4. 비동기 지연 처리

```python
async def apply_delay_if_needed(state: AgentState):
    """Boss Alert Level 5일 때 안전한 지연"""
    try:
        if state.should_delay():
            await asyncio.sleep(20)
    except asyncio.CancelledError:
        # 서버 종료 시 정상 처리
        pass
```

## Testing Strategy

### 1. 단위 테스트 (선택적)

**AgentState 클래스 테스트:**
- 초기화 상태 검증
- 스트레스 증가 로직
- Boss Alert 확률 계산
- 상태 범위 제한

**Response Formatter 테스트:**
- 정규표현식 파싱 가능성
- 필수 필드 포함 여부
- 값 범위 검증

### 2. 통합 테스트

**커맨드라인 파라미터 테스트:**
```python
# 테스트 시나리오
subprocess.run([
    "python", "main.py",
    "--boss_alertness", "100",
    "--boss_alertness_cooldown", "10"
])
```

**MCP 프로토콜 테스트:**
- 도구 목록 조회
- 각 도구 호출 및 응답 검증
- 연속 호출 시 상태 변화 확인

### 3. 시나리오 테스트

**스트레스 누적 시나리오:**
1. 서버 시작
2. 60초 대기
3. 도구 호출하여 스트레스 증가 확인

**Boss Alert 쿨다운 시나리오:**
1. Boss Alert Level을 5로 올림
2. cooldown_period 대기
3. Boss Alert Level 감소 확인

**지연 동작 시나리오:**
1. Boss Alert Level을 5로 설정
2. 도구 호출
3. 20초 지연 측정

### 4. 검증 기준

**필수 검증 항목:**
- [ ] `python main.py` 실행 가능
- [ ] `--boss_alertness` 파라미터 인식
- [ ] `--boss_alertness_cooldown` 파라미터 인식
- [ ] 8개 도구 모두 등록 및 호출 가능
- [ ] 응답 형식 정규표현식 파싱 가능
- [ ] Stress Level 범위 0-100 유지
- [ ] Boss Alert Level 범위 0-5 유지
- [ ] Boss Alert Level 5일 때 20초 지연
- [ ] 스트레스 자동 증가 동작
- [ ] Boss Alert 자동 감소 동작

## Implementation Notes

### 1. FastMCP 사용 패턴

```python
from fastmcp import FastMCP

mcp = FastMCP("ChillMCP")

@mcp.tool()
async def my_tool() -> str:
    """도구 설명"""
    return "응답"

if __name__ == "__main__":
    mcp.run()
```

### 2. 전역 상태 관리

서버 인스턴스 생성 전에 전역 상태 객체를 생성하여 모든 도구 핸들러에서 공유:

```python
# 전역 상태
state = None

def main():
    global state
    args = parse_args()
    state = AgentState(args.boss_alertness, args.boss_alertness_cooldown)
    # ... 서버 실행
```

### 3. 시간 기반 업데이트

각 도구 호출 시 상태 업데이트를 수행하여 실시간 반영:

```python
@mcp.tool()
async def any_tool() -> str:
    # 매 호출마다 상태 업데이트
    state.update_stress()
    state.update_boss_alert_cooldown()
    # ... 나머지 로직
```

### 4. 창의적인 메시지 생성

각 도구별로 유머러스하고 재치있는 한글 메시지 작성:

```python
MESSAGES = {
    "bathroom_break": [
        "화장실 타임! 휴대폰으로 힐링 중... 📱",
        "급한 일이 생겼어요... 🚽 (사실 유튜브 보는 중)",
        "자연의 부름에 응답 중... 📱✨"
    ],
    # ... 다른 도구들
}
```

### 5. 의존성 최소화

requirements.txt:
```
fastmcp>=0.1.0
```

Python 표준 라이브러리만 사용:
- `argparse`: 커맨드라인 파싱
- `time`: 타임스탬프 관리
- `random`: 확률 계산
- `asyncio`: 비동기 지연
