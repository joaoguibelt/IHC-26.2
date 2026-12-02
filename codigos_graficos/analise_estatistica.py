import pandas as pd
import numpy as np
from scipy import stats

# 1. Carregamento dos dados
filepath = "Carga Cognitiva e Desengajamento em Jogos Digitais (respostas).xlsx"
xls = pd.ExcelFile(filepath)
df = pd.read_excel(filepath, sheet_name=xls.sheet_names[0])

# Limpar espaços extras nos nomes das colunas
df.columns = [c.strip() for c in df.columns]

# Mapeamento de nomes curtos para manipulação limpa
col_map = {
    df.columns[3]: 'Idade',
    df.columns[4]: 'Situacao',
    df.columns[5]: 'Horas_Semana',
    df.columns[6]: 'Duracao_Sessao',
    df.columns[7]: 'Plataformas',
    df.columns[8]: 'Perfis_Jogo',
    # Bloco 2: Carga Cognitiva e Rotina
    df.columns[9]: 'B2_Exaustao',
    df.columns[10]: 'B2_Alivio_Estresse',
    df.columns[11]: 'B2_Pouco_Tempo',
    # Bloco 3: Experiência Atual de Desengajamento
    df.columns[12]: 'B3_Mais_Tempo',
    df.columns[13]: 'B3_Piloto_Auto',
    df.columns[14]: 'B3_Frustracao_Sem_Closure',
    df.columns[15]: 'B3_Sem_Save',
    df.columns[16]: 'B3_Pressao_Social',
    df.columns[17]: 'B3_Culpa',
    # Bloco 4: Aceitação de Design Ético e Amigável
    df.columns[18]: 'B4_Etico_Loading',
    df.columns[19]: 'B4_Etico_Grayscale',
    df.columns[20]: 'B4_Amigavel_Resumo',
    df.columns[21]: 'B4_Amigavel_Pausa',
    df.columns[22]: 'B4_Controle_Opcional',
    df.columns[23]: 'Comentarios'
}
df = df.rename(columns=col_map)
df['Idade'] = pd.to_numeric(df['Idade'])

# 2. Variáveis auxiliares e índices compostos
df['Grupo_Rotina'] = df['Situacao'].apply(
    lambda x: 'Apenas Estuda' if x == 'Apenas cursando graduação/pós-graduação' else 'Estuda e Trabalha/Estagia'
)
df['Joga_Competitivo'] = df['Perfis_Jogo'].str.contains('competitivos', case=False, na=False)
df['Joga_Multiplayer'] = df['Perfis_Jogo'].str.contains('multiplayer', case=False, na=False)

# Médias compostas por dimensão
df['Idx_Carga_Cognitiva'] = df[['B2_Exaustao', 'B2_Alivio_Estresse', 'B2_Pouco_Tempo']].mean(axis=1)
df['Idx_Desengaj_Negativo'] = df[[
    'B3_Mais_Tempo', 'B3_Piloto_Auto', 'B3_Frustracao_Sem_Closure',
    'B3_Sem_Save', 'B3_Pressao_Social', 'B3_Culpa'
]].mean(axis=1)
df['Idx_Design_Etico'] = df[['B4_Etico_Loading', 'B4_Etico_Grayscale']].mean(axis=1)
df['Idx_Design_Amigavel'] = df[['B4_Amigavel_Resumo', 'B4_Amigavel_Pausa']].mean(axis=1)

# 3. Estatística Descritiva
print("=== PERFIL DEMOGRÁFICO E HÁBITOS (N = {}) ===".format(len(df)))
print(f"Idade: Média = {df['Idade'].mean():.2f}, DP = {df['Idade'].std():.2f}, "
      f"Mediana = {df['Idade'].median():.1f} (Min={df['Idade'].min()}, Max={df['Idade'].max()})\n")

for col in ['Grupo_Rotina', 'Horas_Semana', 'Duracao_Sessao']:
    print(f"--- {col} ---")
    vc = df[col].value_counts()
    pct = df[col].value_counts(normalize=True) * 100
    print(pd.DataFrame({'n': vc, '%': pct.round(1)}), "\n")

# Tabela descritiva das questões Likert
likert_cols = [c for c in df.columns if c.startswith(('B2_', 'B3_', 'B4_'))]
desc_rows = []
for col in likert_cols:
    s = df[col]
    concordo = ((s >= 4).sum() / len(s)) * 100
    discordo = ((s <= 2).sum() / len(s)) * 100
    desc_rows.append({
        'Variavel': col,
        'Media': round(s.mean(), 2),
        'DP': round(s.std(), 2),
        'Mediana': s.median(),
        'IIQ': s.quantile(0.75) - s.quantile(0.25),
        '%_Concordancia (4-5)': round(concordo, 1),
        '%_Discordancia (1-2)': round(discordo, 1)
    })
df_desc = pd.DataFrame(desc_rows)
print("=== ESTATÍSTICA DESCRITIVA - ESCALAS LIKERT ===")
print(df_desc.to_string(index=False))
df_desc.to_csv("tabela_descritiva_likert.csv", index=False)

# 4. Estatística Inferencial (Testes Não-Paramétricos para Dados Ordinais/Likert)
print("\n=== CORRELAÇÕES DE SPEARMAN (p < 0.05) ===")
b2_vars = ['B2_Exaustao', 'B2_Alivio_Estresse', 'B2_Pouco_Tempo', 'Idx_Carga_Cognitiva']
b3_vars = ['B3_Mais_Tempo', 'B3_Piloto_Auto', 'B3_Frustracao_Sem_Closure',
           'B3_Sem_Save', 'B3_Pressao_Social', 'B3_Culpa', 'Idx_Desengaj_Negativo']

corr_results = []
for v1 in b2_vars:
    for v2 in b3_vars:
        rho, p = stats.spearmanr(df[v1], df[v2])
        corr_results.append({'Var_Carga': v1, 'Var_Desengaj': v2, 'Spearman_rho': round(rho, 3), 'p_valor': round(p, 4)})
        if p < 0.05:
            print(f"  {v1} <-> {v2}: rho = {rho:.3f} (p = {p:.4f}) *")
pd.DataFrame(corr_results).to_csv("tabela_correlacoes_spearman.csv", index=False)

print("\n=== TESTE PAREADO DE WILCOXON: DESIGN ÉTICO (FRICÇÃO) VS AMIGÁVEL (CLOSURE) ===")
w_stat, w_p = stats.wilcoxon(df['Idx_Design_Etico'], df['Idx_Design_Amigavel'])
print(f"  Design Ético   -> Média: {df['Idx_Design_Etico'].mean():.2f} (DP={df['Idx_Design_Etico'].std():.2f}), Mediana: {df['Idx_Design_Etico'].median():.2f}")
print(f"  Design Amigável-> Média: {df['Idx_Design_Amigavel'].mean():.2f} (DP={df['Idx_Design_Amigavel'].std():.2f}), Mediana: {df['Idx_Design_Amigavel'].median():.2f}")
print(f"  Wilcoxon W = {w_stat:.1f}, p = {w_p:.6f}")

print("\n=== COMPARAÇÃO POR ROTINA: APENAS ESTUDA VS TRABALHA/ESTAGIA (MANN-WHITNEY U) ===")
g_estuda = df[df['Grupo_Rotina'] == 'Apenas Estuda']
g_trabalha = df[df['Grupo_Rotina'] == 'Estuda e Trabalha/Estagia']
for col in ['B2_Exaustao', 'B3_Piloto_Auto', 'B3_Culpa', 'Idx_Desengaj_Negativo', 'Idx_Design_Etico', 'Idx_Design_Amigavel']:
    u, p = stats.mannwhitneyu(g_estuda[col], g_trabalha[col])
    print(f"  {col}: Apenas Estuda (M={g_estuda[col].mean():.2f}, Med={g_estuda[col].median()}) vs "
          f"Trabalha/Estagia (M={g_trabalha[col].mean():.2f}, Med={g_trabalha[col].median()}) -> U={u:.1f}, p={p:.4f}")