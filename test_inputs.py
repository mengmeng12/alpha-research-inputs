"""Synthetic checks. No private files required."""
import unittest

import numpy as np
import pandas as pd

from inputs import FACTORS, attach_sd, targets, validate


class InputTest(unittest.TestCase):
    def setUp(self):
        sessions = pd.bdate_range('2009-08-03', '2009-12-31')
        self.p = pd.DataFrame({'TEST': 100. + np.arange(len(sessions))}, index=sessions)
        self.t = pd.Timestamp('2009-10-30')
        history = self.p.loc[:self.t, 'TEST'].tail(22).to_numpy()
        self.r = history[1:]/history[:-1]-1
        self.x = pd.DataFrame(dict(date=[self.t], ticker=['TEST'], **dict.fromkeys(FACTORS, 0.)))
        self.x['F15'] = -self.r.max()

    def test_clock_and_missing(self):
        self.p.loc['2009-11-04', 'TEST'] = np.nan
        y = targets(self.p, self.x).set_index('horizon')
        self.assertEqual(y.loc['M', 'entry'], pd.Timestamp('2009-11-02'))
        self.assertEqual(y.loc['M', 'exit'], pd.Timestamp('2009-12-01'))
        self.assertEqual(y.loc['1', 'exit'], pd.Timestamp('2009-11-03'))
        self.assertAlmostEqual(y.loc['1', 'forward_return'], 1/self.p.loc['2009-11-02', 'TEST'])
        self.assertTrue(pd.isna(y.loc['2', 'forward_return']))
        self.assertTrue(pd.notna(y.loc['2', 'exit']))
        self.assertTrue(y.loc['60', ['exit', 'label_available_at', 'forward_return']].isna().all())

    def test_month_boundary(self):
        self.x['date'] = pd.Timestamp('2009-11-30')
        y = targets(self.p, self.x).set_index('horizon')
        self.assertTrue(pd.isna(y.loc['M', 'exit']))
        self.assertTrue(pd.isna(y.loc['M', 'forward_return']))
        self.assertTrue(pd.notna(y.loc['20', 'forward_return']))

    def test_feature_availability(self):
        expected = attach_sd(self.p, self.x)
        self.assertAlmostEqual(expected.SD21.iloc[0], self.r.std(ddof=1))
        self.p.loc[self.p.index > self.t] *= 100
        pd.testing.assert_frame_equal(attach_sd(self.p, self.x), expected)
        self.x['F15'] = np.nan
        self.assertTrue(attach_sd(self.p, self.x).SD21.isna().all())

    def test_bad_keys_and_timing(self):
        x = attach_sd(self.p, self.x)
        y = targets(self.p, x)
        validate(x, y)
        with self.assertRaisesRegex(ValueError, 'feature keys'):
            validate(pd.concat([x, x]), y)
        with self.assertRaisesRegex(ValueError, 'label keys'):
            validate(x, pd.concat([y, y]))
        with self.assertRaisesRegex(ValueError, 'label times'):
            validate(x, y.assign(label_available_at=y.entry))
        with self.assertRaisesRegex(ValueError, 'label values'):
            validate(x, y.fillna({'forward_return': 0}))


if __name__ == '__main__':
    unittest.main()
