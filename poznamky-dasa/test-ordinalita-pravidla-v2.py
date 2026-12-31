"""Functional regression checks, deliberately synthetic only."""
import importlib.util
from pathlib import Path
import sys
import unittest
import numpy as np

path = Path(__file__).with_name('ordinalita-pravidla-v2.py')
spec = importlib.util.spec_from_file_location('ordinalita_v2', path)
engine = importlib.util.module_from_spec(spec)
sys.modules[spec.name] = engine
spec.loader.exec_module(engine)


class Rules(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.demo = engine.demonstration()

    def design(self, rows):
        lengths, values, pos = [], [], []
        for s, ones in enumerate(rows):
            for k, count in enumerate(ones, 1):
                lengths.extend([k] * 10)
                values.extend([1] * count + [0] * (10-count))
                pos.extend([s] * 10)
        return np.array(lengths), np.array(values), np.array(pos)

    def test_increasing_common_direction(self):
        a = engine.score(*self.design([[2, 5, 8]] * 3))
        self.assertAlmostEqual(a['statistic'], .3)
        self.assertEqual(a['direction'], 1)

    def test_decreasing_common_direction(self):
        a = engine.score(*self.design([[8, 5, 2]] * 3))
        self.assertAlmostEqual(a['statistic'], .3)
        self.assertEqual(a['direction'], -1)

    def test_opposing_position_cannot_support_common_direction(self):
        a = engine.score(*self.design([[2, 5, 8], [8, 5, 2], [2, 5, 8]]))
        self.assertLess(a['statistic'], 0)
        self.assertEqual(a['direction'], 0)

    def test_category_peak_is_not_monotone(self):
        a = engine.score(*self.design([[2, 8, 5]] * 3))
        self.assertLess(a['statistic'], 0)

    def test_missing_support_is_none_not_zero(self):
        a = self.demo['missing_support']
        self.assertIsNone(a['statistic'])
        self.assertIsNone(a['p_value'])
        self.assertEqual(a['verdict'], 'NEROZHODNUTO')
        self.assertEqual(a['missing_positions'], [0, 1, 2])

    def test_missing_one_position_cannot_be_ignored(self):
        lengths, x, pos = self.design([[2, 5, 8]] * 3)
        keep = ~((pos == 2) & (lengths == 3))
        a = engine.score(lengths[keep], x[keep], pos[keep])
        self.assertIsNone(a['statistic'])
        self.assertEqual(a['missing_positions'], [2])

    def test_flat_profile_is_distinct_from_missing(self):
        a = engine.score(*self.design([[5, 5, 5]] * 3))
        self.assertEqual(a['statistic'], 0)
        self.assertEqual(a['direction'], 0)

    def test_no_informative_permutations_is_indeterminate(self):
        lengths, x, pos = self.design([[2, 5, 8]] * 3)
        # Every frame has one length; no permitted length swap can change X.
        a = engine.evaluate_synthetic(lengths, x, pos, lengths, np.zeros(len(x), dtype=int))
        self.assertEqual(a['reason'], 'NO_INFORMATIVE_PERMUTATIONS')
        self.assertIsNone(a['p_value'])
        self.assertEqual(a['verdict'], 'NEROZHODNUTO')

    def test_actual_permutation_run_finds_strong_synthetic_trend(self):
        a = self.demo['increasing']
        self.assertEqual(a['permutations'], 999)
        self.assertEqual(a['alpha'], .01)
        self.assertLessEqual(a['p_value'], .01)
        self.assertEqual(a['verdict'], 'PODPORA_SPOLECNEHO_TRENDU')

    def test_constant_permutation_null_is_not_negative_evidence(self):
        lengths, x, pos = self.design([[0, 10, 0], [2, 5, 8], [2, 5, 8]])
        # Fixed category peak in position 0 pins the common statistic at -1.
        frame = np.where(pos == 0, lengths, 0)
        a = engine.evaluate_synthetic(lengths, x, pos, frame, np.zeros(len(x), dtype=int))
        self.assertEqual(a['reason'], 'DEGENERATE_PERMUTATION_NULL')
        self.assertEqual(a['verdict'], 'NEROZHODNUTO')
        self.assertIsNone(a['p_value'])

    def test_actual_opposing_run_is_indeterminate(self):
        self.assertEqual(self.demo['opposite_middle']['verdict'], 'NEROZHODNUTO')
        self.assertEqual(self.demo['opposite_middle']['direction'], 0)

    def test_transcription_opposite_directions_not_combined(self):
        a = dict(self.demo['increasing'])
        b = {**a, 'direction': -a['direction']}
        self.assertEqual(engine.combine_transcriptions(a, b)['verdict'], 'NEROZHODNUTO')

    def test_one_supported_transcription_is_insufficient(self):
        a = self.demo['increasing']
        self.assertEqual(engine.combine_transcriptions(a, self.demo['missing_support'])['verdict'], 'NEROZHODNUTO')

    def test_agreement_does_not_multiply_p_values(self):
        a = self.demo['increasing']
        result = engine.combine_transcriptions(a, a)
        self.assertEqual(result['verdict'], 'PODPORA_SPOLECNEHO_TRENDU')
        self.assertNotIn('p_value', result)

    def test_position_slots_and_single_token_line(self):
        self.assertEqual([engine.position_code(i, 3) for i in (1, 2, 3)], [0, 1, 2])
        self.assertEqual(engine.position_code(1, 1), 3)
        with self.assertRaises(ValueError):
            engine.position_code(0, 3)

    def test_single_token_line_exclusion_is_reported(self):
        lengths, x, pos = self.design([[2, 5, 8]] * 3)
        # No informative permutation cells, so this check stays quick.
        a = engine.evaluate_synthetic(np.r_[lengths, 1], np.r_[x, 1], np.r_[pos, 3],
                                     np.r_[lengths, 1], np.zeros(len(x)+1, dtype=int))
        self.assertEqual(a['excluded_single_token_rows'], 1)
        self.assertEqual(a['included_n'], len(x))

    def test_configuration_cannot_silently_return_to_old_pilot(self):
        with self.assertRaises(ValueError):
            engine.Config(permutations=99)
        with self.assertRaises(ValueError):
            engine.Config(alpha=.05)

    def test_missing_context_not_silently_converted_to_zero(self):
        with self.assertRaises(ValueError):
            engine.evaluate_synthetic([1, 2, 3], [0, float('nan'), 1], [0, 1, 2], [0, 0, 0], [0, 0, 0])

    def test_deterministic_repeat(self):
        self.assertEqual(self.demo, engine.demonstration())


if __name__ == '__main__':
    unittest.main(verbosity=2)
