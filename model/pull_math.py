"""Ideal steady-state comparison only; not a safety or sizing calculator."""
import math


def _positive(value, name):
    if not math.isfinite(value) or value <= 0:
        raise ValueError(f"{name} must be positive and finite")
    return value


def ideal_pull(torque_nm, radius_m, rpm, tail_n=0.0):
    """Return (incoming tension N, line speed m/s), assuming no slip/loss.

    Torque refers to capstan shaft, not drill motor. Tail load is additive.
    Ignores transient loads, traction, losses and compliance.
    """
    torque = _positive(torque_nm, "torque")
    radius = _positive(radius_m, "radius")
    if not math.isfinite(rpm) or rpm < 0:
        raise ValueError("rpm must be finite and nonnegative")
    if not math.isfinite(tail_n) or tail_n < 0:
        raise ValueError("tail tension must be finite and nonnegative")
    force = torque / radius + tail_n
    speed = 2 * math.pi * radius * rpm / 60
    if not math.isfinite(force) or not math.isfinite(speed):
        raise ValueError("result outside finite range")
    return force, speed
