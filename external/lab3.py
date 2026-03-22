import math

class BatteryFuzzyController:
    def __init__(self):
        self.delta_packets = 10.0

    def get_m_voltage_high(self, voltage):
        if voltage <= 100:
            return 0.0
        elif voltage >= 120:
            return 1.0
        else:
            return (voltage - 100) / 20.0

    def get_m_temperature_hot(self, temperature):
        if temperature <= 100:
            return 0.0
        elif temperature >= 120:
            return 1.0
        else:
            return (temperature - 100) / 20.0

    def fuzzy_not(self, value):
        return 1.0 - value

    def fuzzy_and(self, a, b):
        return min(a, b)

    def fuzzy_or(self, a, b):
        return max(a, b)

    def determine_mode(self, voltage, temperature):
        m_v_high = self.get_m_voltage_high(voltage)
        m_t_hot = self.get_m_temperature_hot(temperature)

        is_trickle = self.fuzzy_or(m_v_high, m_t_hot)

        is_fast = self.fuzzy_and(
            self.fuzzy_not(m_v_high),
            self.fuzzy_not(m_t_hot)
        )

        if is_trickle > is_fast:
            return "Trickle Charge (Low Current)"
        else:
            return "Fast Charge (High Current)"

def main():
    controller = BatteryFuzzyController()

    test_cases = [
        (90, 85),   # Normal conditions
        (110, 95),  # High voltage, normal temp
        (105, 115), # High voltage and high temp
        (80, 125)   # Critical temp
    ]

    for v, t in test_cases:
        mode = controller.determine_mode(v, t)
        print(f"Voltage: {v}, Temp: {t} -> Mode: {mode}")

if __name__ == "__main__":
    main()