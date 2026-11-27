# ==============================================================================
# Factor Category: TrendMomentum
# Factor Name: TrendMomentum_EMASpreadChange
# Description: factor signal definition
# ==============================================================================

from _factor_common import run_factor


N_LIST = [5, 10, 15, 20, 25, 30, 35, 40, 45, 50, 55, 60, 65, 70, 75, 80, 85, 90, 95, 100, 105, 110, 115, 120]
def _calc_signal(df, n_value):
    close = df['adj_close']
    fast_n = max(2, n_value // 2)
    slow_n = max(fast_n + 1, n_value)
    fast = close.ewm(span=fast_n, adjust=False).mean()
    slow = close.ewm(span=slow_n, adjust=False).mean()
    spread = fast / (slow + 1e-8) - 1
    return spread.diff().fillna(0)

def main():
    run_factor(__file__, _calc_signal, globals())

if __name__ == '__main__':
    main()


