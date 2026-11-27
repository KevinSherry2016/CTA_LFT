# ==============================================================================
# Factor Category: TermStructure
# Factor Name: Carry_TermStructure
# Description: carry factor based on main/sub-main spread annualized by tenor gap
# ==============================================================================

import re
import numpy as np
import pandas as pd
from _factor_common import run_factor


N_LIST = [1]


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


def _calc_signal(df, n_value):
    _ = n_value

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
    carry = carry.replace([np.inf, -np.inf], np.nan).fillna(0)
    return carry

def main():
    run_factor(__file__, _calc_signal, globals())

if __name__ == '__main__':
    main()
