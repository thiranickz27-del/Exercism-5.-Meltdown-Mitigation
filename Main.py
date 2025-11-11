def is_criticality_balanced(temperature: float, neutrons_produced_per_second: float) -> bool:
    """
    Check if the reactor criticality is balanced.

    Returns True if:
    - temperature < 800
    - neutrons produced per second > 500
    - temperature * neutrons produced per second < 500,000
    """
    return (temperature < 800 and
            neutrons_produced_per_second > 500 and
            temperature * neutrons_produced_per_second < 500_000)


def reactor_efficiency(voltage: float, current: float, theoretical_max_power: float) -> str:
    """
    Determine the reactor's efficiency zone.

    Efficiency = (generated_power / theoretical_max_power) * 100

    Zones:
    - green: efficiency ≥ 80%
    - orange: 60% ≤ efficiency < 80%
    - red: 30% ≤ efficiency < 60%
    - black: efficiency < 30%
    """
    generated_power = voltage * current
    efficiency = (generated_power / theoretical_max_power) * 100

    if efficiency >= 80:
        return "green"
    elif efficiency >= 60:
        return "orange"
    elif efficiency >= 30:
        return "red"
    else:
        return "black"


def fail_safe(temperature: float, neutrons_produced_per_second: float, threshold: float) -> str:
    """
    Assess the reactor's status using a fail-safe system.

    status = temperature * neutrons_produced_per_second

    Threshold zones:
    - LOW: status < 90% of threshold
    - NORMAL: 90% <= status <= 110% of threshold
    - DANGER: status > 110% of threshold
    """
    status = temperature * neutrons_produced_per_second
    lower_bound = 0.9 * threshold
    upper_bound = 1.1 * threshold

    if status < lower_bound:
        return "LOW"
    elif status <= upper_bound:
        return "NORMAL"
    else:
        return "DANGER"
