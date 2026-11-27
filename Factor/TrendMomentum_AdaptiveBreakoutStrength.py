# ==============================================================================
# Factor Category: TrendMomentum
# Factor Name: TrendMomentum_AdaptiveBreakoutStrength
# Description: factor signal definition
# ==============================================================================

import numpy as np
from _factor_common import run_factor


N_LIST = [5, 10, 15, 20, 25, 30, 35, 40, 45, 50, 55, 60, 65, 70, 75, 80, 85, 90, 95, 100, 105, 110, 115, 120]
def _calc_signal(df, n_value):
    close = df['adj_close']
    high = df.get('high', close)
    low = df.get('low', close)

    lookback = max(2, n_value)
    min_periods = max(2, lookback // 2)

    prev_high = high.shift(1).rolling(window=lookback, min_periods=min_periods).max()
    prev_low = low.shift(1).rolling(window=lookback, min_periods=min_periods).min()
    breakout_pos = (close - prev_low) / (prev_high - prev_low + 1e-8) - 0.5

    fast_span = max(2, lookback // 2)
    ema_fast = close.ewm(span=fast_span, adjust=False).mean()
    ema_slow = close.ewm(span=lookback, adjust=False).mean()
    trend_strength = ema_fast / (ema_slow + 1e-8) - 1

    signal = breakout_pos * np.tanh(10 * trend_strength)
    return signal.replace([np.inf, -np.inf], np.nan).fillna(0)

def main():
    run_factor(__file__, _calc_signal, globals())

if __name__ == '__main__':
    main()


