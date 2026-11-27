# ==============================================================================
# Factor Category: Carry
# Factor Name: Carry_Slope
# Description: rolling slope of carry term-structure signal
# ==============================================================================

import re
import numpy as np
import pandas as pd
from _factor_common import run_factor


N_LIST = [5, 10, 15, 20, 25, 30, 35, 40, 45, 50, 55, 60, 65, 70, 75, 80, 85, 90, 95, 100, 105, 110, 115, 120]


def _extract_delivery_month_start(ts_code):
    if not isinstance(ts_code, str):
        return pd.NaT

    match = re.match(r'^[A-Za-z]+(\d{4})\.\w+$', ts_code)
    if not match:
        return pd.NaT

    yymm = match.group(1)
    year = 2000 + int(yymm[:2])
    month = int(yymm[2:])
    if month < 1 or month > 12:
        return pd.NaT

    return pd.Timestamp(year=year, month=month, day=1)


def _calc_base_carry(df):
    main_close = pd.to_numeric(df.get('close', np.nan), errors='coerce')
    sub_close = pd.to_numeric(df.get('sub_close', np.nan), errors='coerce')

    main_contract = df.get('mapping_ts_code', pd.Series(index=df.index, dtype='object'))
    sub_contract = df.get('sub_mapping_ts_code', pd.Series(index=df.index, dtype='object'))

    main_delivery = main_contract.apply(_extract_delivery_month_start)
    sub_delivery = sub_contract.apply(_extract_delivery_month_start)

    trade_date = pd.to_datetime(df.index.astype(str), format='%Y%m%d', errors='coerce')
    main_days_to_expiry = (main_delivery - trade_date).dt.days
    sub_days_to_expiry = (sub_delivery - trade_date).dt.days
    tenor_days_diff = sub_days_to_expiry - main_days_to_expiry

    price_spread = (main_close / (sub_close + 1e-8)) - 1.0
    annualization = 365.0 / tenor_days_diff.replace(0, np.nan)

    carry = price_spread * annualization
    return carry.replace([np.inf, -np.inf], np.nan)


def _slope_normalized(arr):
    if np.isnan(arr).any():
        return np.nan
    x = np.arange(len(arr), dtype=float)
    x = x - x.mean()
    denom = (x ** 2).sum() + 1e-12
    slope = ((arr - arr.mean()) * x).sum() / denom
    return slope / (np.abs(arr).mean() + 1e-8)


def _calc_signal(df, n_value):
    carry = _calc_base_carry(df)
    signal = carry.rolling(window=n_value).apply(_slope_normalized, raw=True)
    return signal.replace([np.inf, -np.inf], np.nan).fillna(0)

def main():
    run_factor(__file__, _calc_signal, globals())

if __name__ == '__main__':
    main()
