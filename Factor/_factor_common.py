from __future__ import annotations

from collections.abc import Mapping
import inspect
from pathlib import Path

import pandas as pd


BACKTEST_START_DATE = '20100101'
DEFAULT_EXCLUDED_SECTORS = ('Bond', 'StockIndex', 'Other')


def _safe_name(text: object) -> str:
    return ''.join(ch for ch in str(text) if ch.isalnum() or ch in ['_', '-', '.'])


def _parameter_label(parameter: object) -> str:
    if isinstance(parameter, Mapping):
        labels = {'fast_n': 'F', 'slow_n': 'S', 'signal_n': 'SIG'}
        return '_'.join(
            f"{labels.get(name, name)}{value}"
            for name, value in parameter.items()
        )
    return f'N{parameter}'


def _calculate_signal(calculate, frame: pd.DataFrame, parameter: object) -> pd.Series:
    if isinstance(parameter, Mapping):
        factor_parameters = list(inspect.signature(calculate).parameters.values())[1:]
        if len(factor_parameters) == 1 and factor_parameters[0].name not in parameter:
            return calculate(frame, parameter)
        return calculate(frame, **parameter)
    return calculate(frame, parameter)


def _load_symbol_signal(
    symbol: str,
    market_data_path: Path,
    calculate,
    parameter: object,
) -> pd.Series | None:
    filepath = market_data_path / f'{symbol}.csv'
    if not filepath.exists():
        return None

    frame = pd.read_csv(filepath)
    if 'trade_date' not in frame.columns:
        return None

    frame['trade_date'] = frame['trade_date'].astype(str)
    frame.set_index('trade_date', inplace=True)
    return _calculate_signal(calculate, frame, parameter).rename(symbol)


def _run_and_save(
    factor_name: str,
    target_name: str,
    symbols: list[str],
    market_data_path: Path,
    output_path: Path,
    calculate,
    parameter: object,
    parameter_label: str,
    backtest_start_date: str,
) -> None:
    position_series = {}
    for symbol in symbols:
        signal = _load_symbol_signal(symbol, market_data_path, calculate, parameter)
        if signal is not None:
            position_series[symbol] = signal

    if not position_series:
        print(f'Skip {target_name}: no valid data')
        return

    signals = pd.DataFrame(position_series).sort_index().fillna(0).astype(float)
    signals = signals[signals.index >= backtest_start_date]

    filename = (
        f'{factor_name}_{_safe_name(target_name)}_{parameter_label}_RAW_Position.csv'
    )
    result_path = output_path / filename
    result_path.parent.mkdir(parents=True, exist_ok=True)
    signals.to_csv(result_path, encoding='utf-8-sig')
    print(f'Factor {factor_name} output saved: {result_path}')


def run_factor(current_file: str, calculate, settings: Mapping[str, object]) -> None:
    factor_path = Path(current_file).resolve()
    project_root = factor_path.parent.parent
    info_path = project_root / 'Info.csv'
    market_data_path = project_root / 'main_contract'
    output_path = project_root / 'Result'

    info = pd.read_csv(info_path, encoding='utf-8-sig')
    required_columns = {'sector', 'ts_code'}
    missing_columns = required_columns - set(info.columns)
    if missing_columns:
        raise ValueError(f'{info_path}: missing columns {sorted(missing_columns)}')

    excluded_sectors = [
        str(sector).lower()
        for sector in settings.get('EXCLUDED_SECTORS', DEFAULT_EXCLUDED_SECTORS)
    ]
    valid_info = info[~info['sector'].str.lower().isin(excluded_sectors)]
    excluded_symbols = settings.get('EXCLUDED_SYMBOLS', [])
    if excluded_symbols:
        valid_info = valid_info[~valid_info['ts_code'].isin(excluded_symbols)]
    valid_symbols = set(valid_info['ts_code'].tolist())

    if 'PARAM_LIST' in settings:
        parameters = settings['PARAM_LIST']
    else:
        parameters = settings['N_LIST']

    factor_name = factor_path.stem
    backtest_start_date = str(settings.get('BACKTEST_START_DATE', BACKTEST_START_DATE))
    sector_list = settings.get('SECTOR_LIST', [])
    custom_groups = settings.get('CUSTOM_GROUPS', [])
    run_all = settings.get('RUN_ALL', True)
    run_custom_symbols = settings.get('RUN_CUSTOM_SYMBOLS', True)

    print(f'Loading {factor_name} data...')
    for parameter in parameters:
        parameter_label = _parameter_label(parameter)
        if run_all:
            _run_and_save(
                factor_name, 'ALL', sorted(valid_symbols), market_data_path,
                output_path, calculate, parameter, parameter_label,
                backtest_start_date,
            )

        for sector in sector_list:
            sector_symbols = valid_info.loc[
                valid_info['sector'] == sector, 'ts_code'
            ].tolist()
            if sector_symbols:
                _run_and_save(
                    factor_name, sector, sector_symbols, market_data_path,
                    output_path, calculate, parameter, parameter_label,
                    backtest_start_date,
                )

        if run_custom_symbols:
            for group in custom_groups:
                raw_symbols = group.get('symbols', [])
                if isinstance(raw_symbols, str):
                    raw_symbols = [raw_symbols]
                group_symbols = sorted(set(
                    symbol for symbol in raw_symbols if symbol in valid_symbols
                ))
                target_name = (
                    '_'.join(group_symbols)
                    if group_symbols
                    else group.get('name', 'CustomGroup')
                )
                _run_and_save(
                    factor_name, target_name, group_symbols, market_data_path,
                    output_path, calculate, parameter, parameter_label,
                    backtest_start_date,
                )
