import unittest

from outbound_simulator.simulator import run_simulation


class SimulatorTest(unittest.TestCase):
    def test_simulation_is_deterministic(self) -> None:
        first = run_simulation(lead_count=20, seed=11)
        second = run_simulation(lead_count=20, seed=11)

        self.assertEqual(first, second)

    def test_simulation_returns_campaign_metrics(self) -> None:
        result = run_simulation(lead_count=10, seed=3)

        self.assertEqual(10, result.leads)
        self.assertGreaterEqual(result.sends, 0)
        self.assertIn(result.sender_health, {"clear", "watch"})


if __name__ == "__main__":
    unittest.main()
