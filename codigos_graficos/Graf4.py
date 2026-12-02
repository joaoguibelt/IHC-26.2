import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

plt.rcParams['font.sans-serif'] = 'DejaVu Sans'
plt.rcParams['axes.edgecolor'] = '#333333'
plt.rcParams['axes.linewidth'] = 0.8

filepath = "Carga Cognitiva e Desengajamento em Jogos Digitais (respostas).xlsx"
xls = pd.ExcelFile(filepath)
df = pd.read_excel(filepath, sheet_name=xls.sheet_names[0])
df.columns = [c.strip() for c in df.columns]

col_map = {
    df.columns[4]: 'Situacao',
    df.columns[9]: 'B2_Exaustao',
    df.columns[10]: 'B2_Alivio_Estresse',
    df.columns[12]: 'B3_Mais_Tempo',
    df.columns[13]: 'B3_Piloto_Auto',
    df.columns[17]: 'B3_Culpa'
}
df = df.rename(columns=col_map)

df['Grupo_Rotina'] = df['Situacao'].apply(
    lambda x: 'Apenas Estuda' if x == 'Apenas cursando graduação/pós-graduação' else 'Estuda e Trabalha/Estagia'
)

metrics = [
    ('B2_Exaustao', 'Exaustão mental diária'),
    ('B2_Alivio_Estresse', 'Jogo p/ alívio de estresse'),
    ('B3_Culpa', 'Culpa pós-sessão longa'),
    ('B3_Mais_Tempo', 'Joga além do planejado'),
    ('B3_Piloto_Auto', 'Piloto automático cansado')
]

labels_plot = [m[1] for m in metrics]
cols_plot = [m[0] for m in metrics]

means_est = [df[df['Grupo_Rotina'] == 'Apenas Estuda'][c].mean() for c in cols_plot]
sds_est = [df[df['Grupo_Rotina'] == 'Apenas Estuda'][c].std(ddof=1) for c in cols_plot]
conc_est = [(df[df['Grupo_Rotina'] == 'Apenas Estuda'][c] >= 4).mean() * 100 for c in cols_plot]

means_trab = [df[df['Grupo_Rotina'] == 'Estuda e Trabalha/Estagia'][c].mean() for c in cols_plot]
sds_trab = [df[df['Grupo_Rotina'] == 'Estuda e Trabalha/Estagia'][c].std(ddof=1) for c in cols_plot]
conc_trab = [(df[df['Grupo_Rotina'] == 'Estuda e Trabalha/Estagia'][c] >= 4).mean() * 100 for c in cols_plot]

y = np.arange(len(labels_plot))
height = 0.36

fig, ax = plt.subplots(figsize=(9.2, 4.8), dpi=300)

ax.barh(y + height/2, means_est, height, xerr=sds_est, capsize=3,
        label='Apenas Estuda (n = 27)', color='#91bfdb', edgecolor='#333333',
        error_kw=dict(ecolor='#444444', lw=1))
ax.barh(y - height/2, means_trab, height, xerr=sds_trab, capsize=3,
        label='Estuda e Trabalha/Estagia (n = 31)', color='#4575b4', edgecolor='#333333',
        error_kw=dict(ecolor='#222222', lw=1))

for i in range(len(labels_plot)):
    ax.text(means_est[i] + sds_est[i] + 0.08, y[i] + height/2,
            f"M={means_est[i]:.2f} ({conc_est[i]:.0f}%)", va='center', ha='left', fontsize=8, color='#2c5282')
    ax.text(means_trab[i] + sds_trab[i] + 0.08, y[i] - height/2,
            f"M={means_trab[i]:.2f} ({conc_trab[i]:.0f}%)", va='center', ha='left', fontsize=8, fontweight='bold', color='#1a365d')

ax.set_yticks(y)
ax.set_yticklabels(labels_plot, fontsize=9.5)
ax.invert_yaxis()
ax.set_xlim(0, 6.3)
ax.set_xticks([1, 2, 3, 4, 5])
ax.set_xlabel('Média e Desvio Padrão na Escala Likert (1 a 5) [e % de respstas 4–5]', fontsize=9.5)
ax.set_title('Comparação Descritiva por Rotina: Apenas Estuda vs. Dupla Jornada', fontsize=11.5, fontweight='bold', pad=24)
ax.legend(loc='upper center', bbox_to_anchor=(0.48, 1.11), ncol=2, frameon=False, fontsize=9)
sns.despine(top=True, right=True)
plt.tight_layout()
plt.savefig('fig4_comparacao_rotina.png', dpi=300)
plt.close()