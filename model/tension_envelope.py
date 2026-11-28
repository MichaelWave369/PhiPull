"""Quasi-static sensitivity study, NOT a safety rating or clutch-setting tool."""
from dataclasses import dataclass
import math


def _finite(value, name, *, positive=False):
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise ValueError(f"{name} must be numeric")
    if not math.isfinite(value) or value < 0 or (positive and value == 0):
        raise ValueError(f"{name} outside finite domain")
    return value


@dataclass(frozen=True)
class Interval:
    low: float
    high: float

    def __post_init__(self):
        _finite(self.low, "low")
        _finite(self.high, "high")
        if self.low > self.high:
            raise ValueError("reversed interval")


@dataclass(frozen=True)
class StaticEnvelope:
    incoming_n: Interval
    line_speed_m_s: Interval


def static_envelope(*, shaft_torque_nm: Interval, radius_m: Interval,
                    shaft_rpm: Interval, tail_n: Interval) -> StaticEnvelope:
    """Ideal no-slip steady-state corners, independent input intervals.

    Torque at capstan shaft, effective line-center radius, and tail tension.
    Does not include transient peaks, inertia, compliance or traction failure.
    No returned value is an operating limit.
    """
    _finite(radius_m.low, "minimum radius", positive=True)
    force = Interval(shaft_torque_nm.low / radius_m.high + tail_n.low,
                     shaft_torque_nm.high / radius_m.low + tail_n.high)
    speed = Interval(2 * math.pi * radius_m.low * shaft_rpm.low / 60,
                     2 * math.pi * radius_m.high * shaft_rpm.high / 60)
    return StaticEnvelope(force, speed)


def traction_log_margin(*, incoming_n: float, tail_n: float,
                        friction: float, contact_rad: float) -> float:
    """Ideal Euler-Eytelwein log margin for a separately specified state.

    Nonnegative means the ideal inequality is met, not that grip is proven.
    Requires positive tail and incoming tensions and incoming >= tail.
    No friction coefficient or wrap angle is assumed.
    """
    _finite(incoming_n, "incoming tension", positive=True)
    _finite(tail_n, "tail tension", positive=True)
    _finite(friction, "friction")
    _finite(contact_rad, "contact angle")
    if incoming_n < tail_n:
        raise ValueError("incoming tension below tail")
    margin = friction * contact_rad - (math.log(incoming_n) - math.log(tail_n))
    if not math.isfinite(margin):
        raise ValueError("nonfinite traction margin")
    return margin


def static_headroom(*, comparison_n: float, envelope: StaticEnvelope) -> float:
    """Difference from a user-supplied comparison value, not a safety margin."""
    _finite(comparison_n, "comparison", positive=True)
    return comparison_n - envelope.incoming_n.high
