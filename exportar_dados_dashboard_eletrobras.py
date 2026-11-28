# Exportador v30 — gera o JSON do dashboard a partir dos CSVs produzidos pelo notebook v28/v29.
# Pode ser executado no mesmo runtime após o notebook ou em runtime separado,
# desde que a pasta PROJETO_ELETROBRAS/dados_tratados contenha os CSVs da célula 76.

from pathlib import Path
import json
import datetime as dt
import math
import pandas as pd
import numpy as np

ROOT = Path('/content/drive/MyDrive/PROJETO_ELETROBRAS')
try:
    ROOT = Path(PROJETO)
except Exception:
    pass

try:
    TRATADOS = Path(PASTA_TRATADOS)
except Exception:
    TRATADOS = ROOT / 'dados_tratados'

# Usa primeiro as variáveis do runtime; se não existirem (por exemplo, em
# uma execução separada), lê os CSVs já exportados pela célula 76.
TABLES = {
    'monthly': ('base_estatistica_2017_2025', 'base_estatistica_mensal_2017_2025'),
    'annual_tariffs': ('base_anual_tarifas_2017_2025_corrigida',),
    'annual_summary': ('resumo_anual_estatistico',),
    'coverage': ('cobertura_estatistica', 'cobertura_variaveis_estatisticas'),
    'global_descriptive': ('estatistica_global', 'estatistica_descritiva_global'),
    'period_descriptive': ('estatistica_por_periodo', 'estatistica_descritiva_por_periodo'),
    'dec_history_unweighted': ('dec_fec_historico_nao_ponderado_mensal',),
    'dec_history_stats': ('estatistica_dec_fec_historico_2017_2019',),
    'regression_hac': ('resultados_modelo_hac', 'resultados_regressao_segmentada_HAC'),
    'hac_sensitivity': ('resumo_sensibilidade_HAC', 'resultados_sensibilidade_HAC_lags_3_6_9_12'),
    'pre_post': ('contraste_pre_pos', 'contraste_descritivo_pre_pos'),
    'tariff_pre_post': ('contraste_tarifas_2017_2025_corrigido',),
    'model_comparison': ('comparacao_modelos_tarifa_real', 'comparacao_modelos_tarifa_real_media_geral_painel_fixo'),
    'correlations_levels': ('correlacoes_pares_niveis',),
    'correlations_differences': ('correlacoes_pares_diferencas', 'correlacoes_pares_primeiras_diferencas'),
    'correlations_yoy': ('correlacoes_pares_yoy',),
    'epe_validation': ('epe_validacao_geografica_diagnostico',),
    'annual_dec_fec': ('indicadores_brasil_ano',),
    'decfec_coverage': ('resumo_cobertura_dec_fec', 'dec_fec_cobertura_anual'),
}

# Nome do CSV correspondente quando a variável não estiver no runtime.
CSV_NAMES = {
    'monthly': 'base_estatistica_mensal_2017_2025.csv',
    'annual_tariffs': 'base_anual_tarifas_2017_2025_corrigida.csv',
    'annual_summary': 'resumo_anual_estatistico.csv',
    'coverage': 'cobertura_variaveis_estatisticas.csv',
    'global_descriptive': 'estatistica_descritiva_global.csv',
    'period_descriptive': 'estatistica_descritiva_por_periodo.csv',
    'dec_history_unweighted': 'dec_fec_historico_nao_ponderado_mensal.csv',
    'dec_history_stats': 'estatistica_dec_fec_historico_2017_2019.csv',
    'regression_hac': 'resultados_regressao_segmentada_HAC.csv',
    'hac_sensitivity': 'resumo_sensibilidade_HAC.csv',
    'pre_post': 'contraste_descritivo_pre_pos.csv',
    'tariff_pre_post': 'contraste_tarifas_2017_2025_corrigido.csv',
    'model_comparison': 'comparacao_modelos_tarifa_real_media_geral_painel_fixo.csv',
    'correlations_levels': 'correlacoes_pares_niveis.csv',
    'correlations_differences': 'correlacoes_pares_primeiras_diferencas.csv',
    'correlations_yoy': 'correlacoes_pares_yoy.csv',
    'epe_validation': 'epe_validacao_geografica_diagnostico.csv',
    'annual_dec_fec': 'dec_fec_amostra_anual.csv',
    'decfec_coverage': 'dec_fec_cobertura_anual.csv',
}


def _is_missing(x):
    try:
        y = pd.isna(x)
        return bool(y) if not hasattr(y, '__len__') else False
    except Exception:
        return False


def _json_value(x):
    if x is None or _is_missing(x):
        return None
    if isinstance(x, (bytes, bytearray, memoryview)):
        return bytes(x).decode('utf-8', errors='replace')
    if isinstance(x, (pd.Timestamp, dt.datetime, dt.date, np.datetime64)):
        return pd.Timestamp(x).isoformat()
    if isinstance(x, (np.integer,)):
        return int(x)
    if isinstance(x, (np.floating, float)):
        return float(x) if math.isfinite(float(x)) else None
    if isinstance(x, (np.bool_,)):
        return bool(x)
    if isinstance(x, (str, int, bool)):
        return x
    return str(x)


def _as_dataframe(obj):
    if obj is None:
        return None
    if isinstance(obj, pd.Series):
        obj = obj.rename_axis('Variavel').reset_index(name='Valor')
    if isinstance(obj, pd.DataFrame):
        return obj.copy()
    try:
        return pd.DataFrame(obj)
    except Exception:
        return None


def _load_table(key, variable_names):
    for name in variable_names:
        if name in globals():
            df = _as_dataframe(globals()[name])
            if df is not None:
                return df, f'memoria:{name}'
    filename = CSV_NAMES.get(key)
    if filename:
        path = TRATADOS / filename
        if path.exists():
            try:
                df = pd.read_csv(path, sep=';', encoding='utf-8-sig', low_memory=False)
            except Exception:
                df = pd.read_csv(path, sep=None, engine='python', encoding='utf-8-sig', low_memory=False)
            return df, str(path)
    return None, None


def _serialize(df, source):
    # to_json do pandas converte NaN/NaT em null e preserva números como números.
    # Valores textuais/bytes em colunas object são normalizados campo a campo.
    d = df.copy()
    for col in d.columns:
        if d[col].dtype == 'object':
            d[col] = d[col].map(_json_value)
    records = json.loads(d.to_json(orient='records', date_format='iso', force_ascii=False))
    return {
        'source': source,
        'rows': records,
        'columns': [str(c) for c in d.columns],
        'n': len(d),
    }


tables = {}
missing = []
for key, names in TABLES.items():
    df, source = _load_table(key, names)
    if df is not None:
        tables[key] = _serialize(df, source)
    else:
        missing.append(f'{key} ({CSV_NAMES.get(key, "sem CSV associado")})')

if 'monthly' not in tables:
    raise FileNotFoundError(
        'Não encontrei a tabela mensal para o dashboard. Execute o notebook até a célula 76. '
        f'Procurei em memória e em: {TRATADOS / CSV_NAMES["monthly"]}'
    )

monthly_rows = tables['monthly']['rows']
monthly_cols = tables['monthly']['columns']
if not monthly_rows:
    raise ValueError('A tabela mensal foi encontrada, mas está vazia.')
if 'Data_ref' not in monthly_cols:
    raise ValueError('A tabela mensal não contém a coluna Data_ref.')

# Campos efetivamente usados nos gráficos/KPIs. A checagem ajuda a identificar
# diferenças de nomes entre uma versão do notebook e o dashboard.
required_for_charts = [
    'Tarifa_total_media_distribuidoras', 'Tarifa_total_real_base2020',
    'TUSD_media_distribuidoras', 'TE_media_distribuidoras',
    'Energia_eletrica_residencial', 'IPCA_geral',
    'Indice_preco_energia_dez2019_100', 'Indice_IPCA_geral_dez2019_100',
    'EPE_Consumo_residencial_MWh', 'EPE_MWh_por_unidade_consumidora',
    'DEC_mensal_historico_nao_ponderado', 'FEC_mensal_historico_nao_ponderado',
    'DEC_mensal_global', 'FEC_mensal_global'
]
columns_missing = [c for c in required_for_charts if c not in monthly_cols]

# Cobertura recalculada diretamente da tabela mensal real.
coverage = []
for col in required_for_charts:
    if col not in monthly_cols:
        continue
    values = [row.get(col) for row in monthly_rows]
    valid = []
    dates = []
    for row, value in zip(monthly_rows, values):
        try:
            n = float(value)
            ok = math.isfinite(n)
        except (TypeError, ValueError):
            ok = False
        if ok:
            valid.append(n)
            dates.append(row.get('Data_ref'))
    coverage.append({
        'Variavel': col,
        'N_validos': len(valid),
        'N_ausentes': len(monthly_rows) - len(valid),
        'Cobertura_pct': round(100 * len(valid) / len(monthly_rows), 2),
        'Primeira_data_valida': dates[0] if dates else None,
        'Ultima_data_valida': dates[-1] if dates else None,
    })

payload = {
    'metadata': {
        'titulo': 'Projeto Eletrobras — indicadores do consumidor de energia',
        'versao_notebook': 'v28+',
        'periodo': '2017-01 a 2025-12',
        'meses_no_calendario': len(monthly_rows),
        'exportado_em': dt.datetime.now().astimezone().isoformat(),
        'pasta_origem': str(TRATADOS),
        'fontes': ['ANEEL — tarifas homologadas e DEC/FEC', 'EPE — consumo residencial', 'IBGE/SIDRA — IPCA'],
        'observacoes': [
            'O calendário de 108 meses não significa cobertura completa de todas as fontes.',
            'Tarifas representam média entre distribuidoras, não tarifa nacional ponderada por consumidores nem conta final.',
            'EPE é identificado conforme o tipo de consumidor efetivamente validado no notebook (Cativo ou Total).',
            'DEC/FEC 2017–2019 sem NumCon são média simples histórica e ficam separados do painel ponderado por NumCon de 2020–2025.',
            '2022 é mantido como período de transição; as análises são descritivas e não estabelecem causalidade.'
        ],
        'tabelas_ausentes': missing,
        'colunas_de_grafico_ausentes': columns_missing,
    },
    'tables': tables,
    'coverage_calculated': coverage,
}

out = ROOT / 'dashboard_eletrobras_dados_2017_2025.json'
out.parent.mkdir(parents=True, exist_ok=True)
with out.open('w', encoding='utf-8') as f:
    json.dump(payload, f, ensure_ascii=False, allow_nan=False, separators=(',', ':'))

print('\n===== EXPORTAÇÃO DO DASHBOARD =====')
print('JSON salvo em:', out)
print('Pasta de tabelas:', TRATADOS)
print('Meses no calendário:', len(monthly_rows))
print('Tabelas incluídas:', ', '.join(tables.keys()))
if missing:
    print('Tabelas complementares não encontradas:', '; '.join(missing))
if columns_missing:
    print('ATENÇÃO — colunas de gráfico ausentes:', ', '.join(columns_missing))
else:
    print('Todas as colunas principais dos gráficos foram encontradas.')
print('Tamanho:', round(out.stat().st_size / 1024, 1), 'KB')
try:
    from google.colab import files
    files.download(str(out))
except Exception:
    print('Fora do Colab: copie o JSON desse caminho para o computador.')
