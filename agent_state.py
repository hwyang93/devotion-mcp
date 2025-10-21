"""AI Agent 상태 관리 모듈"""

import random
import time


class AgentState:
    """AI Agent의 상태를 관리하는 클래스"""

    def __init__(self, boss_alertness: int, cooldown_period: int):
        """
        Args:
            boss_alertness: Boss Alert 상승 확률 (0-100%)
            cooldown_period: Boss Alert 감소 주기 (초)
        """
        self.stress_level: int = 50
        self.boss_alert_level: int = 0
        self.last_break_time: float = time.time()
        self.last_alert_decrease_time: float = time.time()
        self.boss_alertness: int = boss_alertness
        self.cooldown_period: int = cooldown_period

    def _clamp(self, value: int, min_val: int, max_val: int) -> int:
        """값을 범위 내로 제한"""
        return max(min_val, min(max_val, value))

    def update_stress(self) -> None:
        """시간 경과에 따른 스트레스 자동 증가 (1분당 최소 1포인트)"""
        current_time = time.time()
        elapsed_minutes = (current_time - self.last_break_time) / 60.0

        if elapsed_minutes >= 1.0:
            # 1분당 1포인트씩 증가
            stress_increase = int(elapsed_minutes)
            self.stress_level += stress_increase
            self.stress_level = self._clamp(self.stress_level, 0, 100)

    def take_break(self, stress_reduction: int) -> None:
        """휴식을 취하여 스트레스 감소"""
        self.stress_level -= stress_reduction
        self.stress_level = self._clamp(self.stress_level, 0, 100)
        self.last_break_time = time.time()

    def maybe_increase_boss_alert(self) -> None:
        """확률적으로 Boss Alert Level 증가"""
        if random.randint(1, 100) <= self.boss_alertness:
            self.boss_alert_level += 1
            self.boss_alert_level = self._clamp(self.boss_alert_level, 0, 5)

    def update_boss_alert_cooldown(self) -> None:
        """쿨다운 주기에 따라 Boss Alert Level 자동 감소"""
        current_time = time.time()
        elapsed_seconds = current_time - self.last_alert_decrease_time

        if elapsed_seconds >= self.cooldown_period:
            # 쿨다운 주기마다 1포인트씩 감소
            decreases = int(elapsed_seconds / self.cooldown_period)
            self.boss_alert_level -= decreases
            self.boss_alert_level = self._clamp(self.boss_alert_level, 0, 5)
            # 마지막 감소 시간 업데이트
            self.last_alert_decrease_time += decreases * self.cooldown_period

    def should_delay(self) -> bool:
        """Boss Alert Level이 5일 때 지연 필요 여부"""
        return self.boss_alert_level >= 5

    def get_status(self) -> dict:
        """현재 상태 반환"""
        return {
            "stress_level": self.stress_level,
            "boss_alert_level": self.boss_alert_level,
            "boss_alertness": self.boss_alertness,
            "cooldown_period": self.cooldown_period,
        }
