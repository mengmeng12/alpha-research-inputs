"""Offline synthetic checks for the second-round amount study."""
import unittest

import numpy as np
import pandas as pd

from tail_amount import class_amounts, excess, interval, matched_probs, training_mask


class TailAmountTest(unittest.TestCase):
    def test_actual_excess(self):
        r = pd.Series([-.2, .06, .10, .17, np.nan])
        np.testing.assert_allclose(excess(r), [0., 0., 0., .07, np.nan])

    def test_complete_cohorts_and_exclusive_boundary(self):
        frame = pd.DataFrame({
            "date": pd.to_datetime(["1999-09-30"]*2 + ["1999-10-29"]*2 + ["1999-11-30"]),
            "label_available_at": pd.to_datetime(
                ["1999-11-01"]*2 + ["1999-12-01", "2000-01-01", "2000-01-03"]),
            "forward_return": [0., np.nan, .1, .2, .3],
        })
        self.assertEqual(training_mask(frame, pd.Timestamp("2000-01-01")).tolist(),
                         [True, False, False, False, False])

    def test_same_class_different_amount(self):
        frame = pd.DataFrame({"date": [1]*5 + [2]*5,
                              "forward_return": [-.3, -.1, 0., .05, .12,
                                                 -.1, 0., .05, .1, .50]})
        np.testing.assert_allclose(class_amounts(frame), [0., 0., 0., 0., .21])

    def test_join_permutation_and_duplicate_rejection(self):
        cutoff = pd.Timestamp("2000-01-01")
        keys = pd.DataFrame({"date": [pd.Timestamp("2000-01-31")]*2, "ticker": ["A", "B"]})
        pred = pd.concat([
            keys.assign(training_cutoff=cutoff, available_at=keys.date, horizon="M",
                        model_id=name, include_F15=flag, p1=[1, 0], p2=0, p3=0, p4=0, p5=[0, 1])
            for name in ["logit", "tree"] for flag in [True, False]
        ], ignore_index=True)
        for probs in matched_probs(pred.iloc[::-1], keys, cutoff).values():
            np.testing.assert_array_equal(probs[:, 0], [1, 0])
        with self.assertRaisesRegex(ValueError, "probability keys"):
            matched_probs(pd.concat([pred, pred.iloc[:1]]), keys, cutoff)

    def test_equal_loss_and_one_complete_block(self):
        np.testing.assert_array_equal(interval(np.zeros(118)), [0, 0])
        np.testing.assert_allclose(interval([1, 2, 3, 4, 5, 6]), [3.5, 3.5])


if __name__ == "__main__":
    unittest.main()
