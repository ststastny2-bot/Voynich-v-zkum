#!/usr/bin/env python3
"""Revised rule engine for synthetic validation only, 2026-12-31.

No manuscript reader or final inference entry point. The historical pilot is
unchanged. A common direction across all three predeclared positions is
required. Missing support and a degenerate permutation null are indeterminate.
"""
from dataclasses import dataclass
import json
from pathlib import Path
import numpy as np

POSITIONS = (0, 1, 2)  # first, interior, last; 3 = single-token line


@dataclass(frozen=True)
class Config:
    permutations: int = 999
    alpha: float = 0.01
    seed: int = 20261231

    def __post_init__(self):
        if self.permutations != 999 or self.alpha != 0.01:
            raise ValueError('This revision fixes permutations=999 and alpha=0.01')


def position_code(slot, line_size):
    """Use physical token slots, including uncertain slots; 1-based indexing."""
    if not isinstance(slot, int) or not isinstance(line_size, int):
        raise ValueError('Integer physical slots required')
    if line_size < 1 or not 1 <= slot <= line_size:
        raise ValueError('Invalid physical slot')
    if line_size == 1:
        return 3
    if slot == 1:
        return 0
    return 2 if slot == line_size else 1


def score(lengths, x, positions):
    """Signed common-direction score, requiring all three lengths per stratum.

    T=max(min(all adjacent increments), min(all negated increments)).
    Direction is chosen once globally, never separately inside strata.
    Positive T means strictly monotone proportions in one common direction.
    """
    counts, proportions, deltas = {}, {}, []
    missing = []
    for pos in POSITIONS:
        mask = positions == pos
        counts[str(pos)] = [int(np.sum(mask & (lengths == k))) for k in (1, 2, 3)]
        if min(counts[str(pos)]) == 0:
            missing.append(pos)
            continue
        props = [float(np.mean(x[mask & (lengths == k)])) for k in (1, 2, 3)]
        proportions[str(pos)] = props
        deltas.extend((props[1] - props[0], props[2] - props[1]))
    common = {'counts': counts, 'proportions': proportions, 'missing_positions': missing}
    if missing:
        return {**common, 'statistic': None, 'direction': None,
                'reason': 'MISSING_SUPPORT'}
    delta = np.asarray(deltas)
    statistic = float(max(np.min(delta), np.min(-delta)))
    direction = 1 if np.all(delta > 0) else -1 if np.all(delta < 0) else 0
    reason = 'COMMON_TREND' if direction else 'NO_COMMON_STRICT_TREND'
    return {**common, 'statistic': statistic, 'direction': direction, 'reason': reason}


def evaluate_synthetic(lengths, x, positions, frame_ids, folio_ids, config=Config()):
    """Conditional permutation diagnostic for a supplied synthetic design.

    Shuffle lengths within frame x position x synthetic folio. Fixed margins
    retain the support mask in every permutation. Finite, binary X required;
    missing context must be resolved outside this synthetic-only interface.
    This does not establish exchangeability of real manuscript observations.
    """
    arrays = [np.asarray(a) for a in (lengths, x, positions, frame_ids, folio_ids)]
    if any(a.ndim != 1 for a in arrays) or len({len(a) for a in arrays}) != 1:
        raise ValueError('Equal-length one-dimensional arrays required')
    lengths, x, positions, frame_ids, folio_ids = arrays
    if not np.all(np.isin(lengths, (1, 2, 3))) or not np.all(np.isin(x, (0, 1))):
        raise ValueError('Lengths must be 1/2/3 and X finite binary')
    if not np.all(np.isin(positions, (0, 1, 2, 3))):
        raise ValueError('Unknown position code')
    if frame_ids.dtype.kind not in 'iu' or folio_ids.dtype.kind not in 'iu':
        raise ValueError('Integer frame and synthetic folio identifiers required')
    if np.any(frame_ids < 0) or np.any(folio_ids < 0):
        raise ValueError('Identifiers must be nonnegative')
    excluded = int(np.sum(positions == 3))
    keep = positions != 3
    lengths, x, positions, frame_ids, folio_ids = [a[keep] for a in arrays]
    observed = score(lengths, x, positions)
    base = {**observed, 'p_value': None, 'verdict': 'NEROZHODNUTO',
            'excluded_single_token_rows': excluded, 'included_n': len(lengths),
            'alpha': config.alpha, 'permutations': config.permutations,
            'exchangeable_cells': 0, 'permutation_range': None}
    if observed['statistic'] is None:
        return base
    cell_keys = np.column_stack((frame_ids, positions, folio_ids))
    _, codes = np.unique(cell_keys, axis=0, return_inverse=True)
    groups = [np.flatnonzero(codes == c) for c in np.unique(codes)]
    # Constant X or constant length inside a cell cannot change this statistic.
    groups = [g for g in groups if len(np.unique(lengths[g])) > 1
              and len(np.unique(x[g])) > 1]
    base['exchangeable_cells'] = len(groups)
    if not groups:
        return {**base, 'reason': 'NO_INFORMATIVE_PERMUTATIONS'}
    rng = np.random.default_rng(config.seed)
    null = np.empty(config.permutations)
    for rep in range(config.permutations):
        shuffled = lengths.copy()
        for g in groups:
            shuffled[g] = rng.permutation(lengths[g])
        perm_score = score(shuffled, x, positions)
        if perm_score['statistic'] is None:
            raise RuntimeError('Permutation changed fixed support margins')
        null[rep] = perm_score['statistic']
    lo, hi = float(np.min(null)), float(np.max(null))
    base['permutation_range'] = [lo, hi]
    if hi - lo <= 1e-12:
        return {**base, 'reason': 'DEGENERATE_PERMUTATION_NULL'}
    p = float((1 + np.sum(null >= observed['statistic'] - 1e-12))
              / (1 + config.permutations))
    base['p_value'] = p
    if observed['direction'] == 0:
        return base  # no common strict trend, even if a diagnostic p is small
    if p <= config.alpha:
        return {**base, 'verdict': 'PODPORA_SPOLECNEHO_TRENDU', 'reason': 'CANDIDATE_SUPPORT'}
    return {**base, 'reason': 'SUPPORT_NOT_OBTAINED'}


def combine_transcriptions(zl, it):
    """Conjunction, never product/average of p-values or independence claim."""
    supported = 'PODPORA_SPOLECNEHO_TRENDU'
    if (zl.get('verdict') == supported and it.get('verdict') == supported
            and zl.get('direction') in (-1, 1)
            and zl['direction'] == it.get('direction')
            and zl.get('p_value') is not None and it.get('p_value') is not None
            and zl['p_value'] <= 0.01 and it['p_value'] <= 0.01):
        return {'verdict': supported, 'direction': zl['direction'],
                'meaning': 'synthetic diagnostic only; not semantic ordinality'}
    return {'verdict': 'NEROZHODNUTO', 'direction': None,
            'meaning': 'agreement/support requirements not met'}


def demonstration():
    """Balanced toy design, not copied from manuscript counts; no power estimate."""
    lengths = np.tile(np.repeat([1, 2, 3], 40), 3)
    pos = np.repeat([0, 1, 2], 120)
    frame = np.zeros(len(lengths), dtype=int)
    folio = np.zeros(len(lengths), dtype=int)
    increasing = np.tile(np.r_[np.zeros(40), np.tile([0, 1], 20), np.ones(40)], 3)
    reversed_middle = increasing.copy()
    reversed_middle[pos == 1] = 1 - reversed_middle[pos == 1]
    result = {
        'scope': 'balanced deterministic synthetic demonstration; no power estimate',
        'config': Config().__dict__,
        'increasing': evaluate_synthetic(lengths, increasing, pos, frame, folio),
        'opposite_middle': evaluate_synthetic(lengths, reversed_middle, pos, frame, folio),
        'missing_support': evaluate_synthetic(lengths[lengths != 3], increasing[lengths != 3],
                                              pos[lengths != 3], frame[lengths != 3], folio[lengths != 3]),
    }
    return result


if __name__ == '__main__':
    result = demonstration()
    target = Path(__file__).with_name('ordinalita-pravidla-v2-demonstrace.json')
    target.write_text(json.dumps(result, ensure_ascii=False, indent=2, allow_nan=False) + '\n')
    print(json.dumps(result, ensure_ascii=False, indent=2, allow_nan=False))
