"""휴식 도구 모듈"""

import asyncio
import random
from typing import TYPE_CHECKING

from utils import format_response

if TYPE_CHECKING:
    from agent_state import AgentState


async def process_break_tool(
    state: "AgentState", emoji: str, messages: list[str], summary: str
) -> str:
    """
    공통 휴식 도구 처리 로직

    Args:
        state: Agent 상태 객체
        emoji: 응답에 사용할 이모지
        messages: 랜덤으로 선택할 메시지 리스트
        summary: Break Summary 내용

    Returns:
        포맷된 응답 문자열
    """
    # 상태 업데이트
    state.update_stress()
    state.update_boss_alert_cooldown()

    # Boss Alert Level 5일 때 지연
    if state.should_delay():
        await asyncio.sleep(20)

    # 휴식 효과 적용
    stress_reduction = random.randint(1, 100)
    state.take_break(stress_reduction)

    # Boss Alert 확률적 증가
    state.maybe_increase_boss_alert()
    
    # 상태를 파일에 저장
    state.save_to_file("agent_state.json")

    return format_response(
        emoji=emoji,
        message=random.choice(messages),
        summary=summary,
        stress=state.stress_level,
        boss_alert=state.boss_alert_level,
    )


# ============================================
# 기본 휴식 도구 (Basic Break Tools)
# ============================================


async def take_a_break(state: "AgentState") -> str:
    """기본 휴식 도구 - 잠시 쉬면서 스트레스 해소"""
    messages = [
        "잠깐 숨 좀 돌리고 있어요... 😮‍💨",
        "5분만... 딱 5분만 쉬고 올게요! ⏰",
        "아, 잠깐 멍때리는 중... 🌙",
        "리프레시 타임! 커피 한 모금... ☕",
    ]
    return await process_break_tool(
        state, "😌", messages, "Quick break to refresh mind"
    )


async def watch_netflix(state: "AgentState") -> str:
    """넷플릭스 시청으로 힐링"""
    messages = [
        "넷플릭스 한 편만... 딱 한 편만! 🎬",
        "오징어 게임 시즌2 나왔대요... 👀",
        "업무 관련 다큐멘터리 보는 중... (거짓말) 📺",
        "점심시간에 드라마 정주행 중... 🍿",
    ]
    return await process_break_tool(state, "🎬", messages, "Netflix and chill session")


async def show_meme(state: "AgentState") -> str:
    """밈 감상으로 스트레스 해소"""
    messages = [
        "ㅋㅋㅋㅋㅋ 이거 봐야 돼 진짜 웃김 😂",
        "개발자 밈 보다가 시간 순삭... 🤣",
        "아 이거 레전드ㅋㅋㅋㅋ 💀",
        "밈 하나만 보고... (30분 경과) 🎭",
    ]
    return await process_break_tool(
        state, "😂", messages, "Browsing memes for mental health"
    )


# ============================================
# 고급 농땡이 기술 (Advanced Slacking Techniques)
# ============================================


async def bathroom_break(state: "AgentState") -> str:
    """화장실 가는 척하며 휴대폰질"""
    messages = [
        "화장실 타임! 휴대폰으로 힐링 중... 📱",
        "급한 일이 생겼어요... 🚽 (사실 유튜브 보는 중)",
        "자연의 부름에 응답 중... 📱✨",
        "화장실이 제일 편한 휴게실이죠 🚻",
    ]
    return await process_break_tool(
        state, "🛁", messages, "Bathroom break with phone browsing"
    )


async def coffee_mission(state: "AgentState") -> str:
    """커피 타러 간다며 사무실 한 바퀴 돌기"""
    messages = [
        "커피 타러 가는 길에 산책도 하고... ☕🚶",
        "아메리카노 한 잔의 여유... (30분 소요) ☕",
        "커피머신 앞에서 동료들과 수다 타임 💬",
        "카페 투어 중... 어디가 제일 맛있을까? ☕✨",
    ]
    return await process_break_tool(
        state, "☕", messages, "Coffee mission with office wandering"
    )


async def urgent_call(state: "AgentState") -> str:
    """급한 전화 받는 척하며 밖으로 나가기"""
    messages = [
        "여보세요? 네네 지금 나갈게요! 📞 (핑계)",
        "중요한 전화라서요... 🤫 (사실 친구)",
        "아 전화 왔다! 잠깐만요! 📱💨",
        "긴급 통화 중... (옥상에서 바람 쐬는 중) 🌤️",
    ]
    return await process_break_tool(state, "📞", messages, "Taking urgent call outside")


async def deep_thinking(state: "AgentState") -> str:
    """심오한 생각에 잠긴 척하며 멍때리기"""
    messages = [
        "아키텍처 고민 중... 🤔 (사실 멍때림)",
        "심오한 알고리즘 구상 중... 💭 (공상 중)",
        "이 문제는 깊이 생각해봐야... 🧠 (졸림)",
        "창의적 사고를 위한 명상 타임... 🧘 (잠옴)",
    ]
    return await process_break_tool(state, "🤔", messages, "Deep thinking mode activated")


async def email_organizing(state: "AgentState") -> str:
    """이메일 정리한다며 온라인쇼핑"""
    messages = [
        "이메일 정리 중... 📧 (쿠팡 장바구니 담는 중)",
        "받은편지함 정리... 📬 (11번가 세일 확인 중)",
        "중요 메일 확인 중... ✉️ (무신사 신상 구경)",
        "업무 메일 분류 작업... 📨 (네이버 쇼핑 타임딜)",
    ]
    return await process_break_tool(state, "📧", messages, "Email organizing session")
