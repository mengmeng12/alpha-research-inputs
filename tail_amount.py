"""Paired forecasts for monthly excess losses on a unit short. Prints aggregates only."""
import sys
from pathlib import Path

import numpy as np
import pandas as pd
from sklearn import __version__ as sklearn_version
from sklearn.ensemble import HistGradientBoostingRegressor
from threadpoolctl import threadpool_limits

from inputs import FACTORS, KEY, require, verify

ROOT = Path(__file__).resolve().parent
BASE = [f for f in FACTORS if f != "F15"] + ["SD21"]
PROBS = [f"p{k}" for k in range(1, 6)]


def read():
    source = ROOT / "runs" / "dev_v1"
    verify(source)
    x = pd.read_parquet(source / "features.parquet")
    y = pd.read_parquet(source / "labels.parquet", filters=[("horizon", "==", "M")])
    require(x[KEY].equals(y[KEY]), "misaligned monthly keys")
    frame = x.merge(y, on=KEY, validate="one_to_one")
    require(len(frame) == 127148 and frame.date.nunique() == 238, "unexpected development panel")
    sys.path.insert(0, str(ROOT.parent / "information-theoretic-alpha"))
    from p3_delivery import load_predictions
    predictions = load_predictions()
    return frame, predictions


def excess(returns):
    return (returns - 0.10).clip(lower=0)


def training_mask(frame, cutoff):
    mature = frame.label_available_at.lt(cutoff) & frame.date.lt(cutoff)
    complete = mature.groupby(frame.date).transform("all")
    return complete & frame.forward_return.notna()


def class_amounts(train):
    ranks = train.groupby("date").forward_return.rank(pct=True, method="average")
    classes = np.ceil(5 * ranks).astype(int)
    amounts = excess(train.forward_return).groupby(classes).mean().reindex(range(1, 6))
    require(amounts.notna().all(), "unidentified class amount")
    return amounts.to_numpy()


def matched_probs(pred, keys, cutoff):
    result = {}
    expected = pd.MultiIndex.from_frame(keys)
    for (model, included), part in pred.groupby(["model_id", "include_F15"]):
        require(part.training_cutoff.eq(cutoff).all() and part.available_at.equals(part.date)
                and part.horizon.eq("M").all(), "probability timing or horizon")
        probs = part.set_index(KEY)[PROBS]
        require(probs.index.is_unique and len(probs) == len(keys)
                and expected.isin(probs.index).all(), "probability keys")
        result[f"{model}_{int(included)}"] = probs.reindex(expected).to_numpy()
    require(set(result) == {"logit_0", "logit_1", "tree_0", "tree_1"}, "missing arms")
    return result


def direct(train, test, target, included):
    columns = BASE + (["F15"] if included else [])
    fill = train[columns].median().fillna(0.0)
    model = HistGradientBoostingRegressor(
        loss="squared_error", max_depth=2, max_iter=20, learning_rate=0.1,
        min_samples_leaf=100, early_stopping=False, random_state=42,
    )
    model.fit(train[columns].fillna(fill), target)
    return model.predict(test[columns].fillna(fill)).clip(min=0.0)


def monthly_errors(frame, predictions):
    rows = []
    for year in range(2000, 2010):
        cutoff = pd.Timestamp(year=year, month=1, day=1)
        train = frame.loc[training_mask(frame, cutoff)]
        test = frame.loc[frame.date.dt.year.eq(year)]
        require(train.label_available_at.max() < cutoff and test.available_at.eq(test.date).all(),
                "look-ahead")
        probs = matched_probs(predictions.loc[predictions.date.dt.year.eq(year)], test[KEY], cutoff)
        target = excess(train.forward_return)
        estimated = pd.DataFrame(index=test.index)
        estimated["zero"] = 0.0
        estimated["mean"] = target.mean()
        for flag in [False, True]:
            estimated[f"direct_{int(flag)}"] = direct(train, test, target, flag)
        mapping = class_amounts(train)
        for name, p in probs.items():
            estimated[name] = p @ mapping
        require(np.isfinite(estimated.to_numpy()).all(), "missing prediction")
        valid = test.forward_return.notna()
        actual = excess(test.loc[valid, "forward_return"])
        error = estimated.loc[valid].sub(actual, axis=0)
        scores = pd.concat({"mse": error**2, "mae": error.abs(),
                            "prediction": estimated.loc[valid]}, axis=1)
        rows.append(scores.groupby(test.loc[valid, "date"]).mean())
    return pd.concat(rows)


def interval(delta, block=6, draws=10000):
    values = np.asarray(delta, dtype=float)
    n = len(values)
    require(n >= block > 0 and np.isfinite(values).all(), "invalid bootstrap input")
    rng = np.random.default_rng(42)
    starts = rng.integers(n - block + 1, size=(draws, (n + block - 1)//block))
    idx = (starts[:, :, None] + np.arange(block)).reshape(draws, -1)[:, :n]
    return np.quantile(values[idx].mean(axis=1), [0.025, 0.975])


def report():
    frame, pred = read()
    panel = frame.loc[frame.date.dt.year >= 2000]
    realized = excess(panel.forward_return)
    require(len(panel) == 77037 and realized.count() == 77029, "unexpected cohort")
    table = monthly_errors(frame, pred)
    require(table.index.to_period("M").equals(pd.period_range("2000-01", "2009-10", freq="M")),
            "incomplete month sequence")
    print("sklearn", sklearn_version, "months", len(table), "scored", realized.count(),
          "positive", int((realized > 0).sum()), "monthly mean Y",
          realized.groupby(panel.date).mean().mean())
    print(table.mean().unstack(0).to_string(float_format=lambda x: f"{x:.12g}"))
    for model in ["direct", "tree", "logit"]:
        gain = table.mse[model + "_0"] - table.mse[model + "_1"]
        print(model, "gain", gain.mean(), "95% interval", interval(gain),
              "wins", int(gain.gt(0).sum()), "ties", int(gain.eq(0).sum()))


if __name__ == "__main__":
    with threadpool_limits(limits=1):
        report()
