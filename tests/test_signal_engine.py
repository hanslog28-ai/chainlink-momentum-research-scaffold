import unittest

from momentum_scaffold.models import PriceTick
from momentum_scaffold.signals import ExampleMomentumDetector


class ExampleMomentumDetectorTest(unittest.TestCase):
    def test_detector_emits_directional_signal(self) -> None:
        detector = ExampleMomentumDetector(lookback_ms=1000, min_move_bps=1.0)
        self.assertIsNone(
            detector.update(PriceTick("BTC/USD", 100.0, 1_000_000, "test"))
        )
        signal = detector.update(PriceTick("BTC/USD", 100.1, 1_500_000, "test"))
        self.assertIsNotNone(signal)
        assert signal is not None
        self.assertEqual(signal.direction, "UP")
        self.assertGreater(signal.momentum_bps, 0)


if __name__ == "__main__":
    unittest.main()
