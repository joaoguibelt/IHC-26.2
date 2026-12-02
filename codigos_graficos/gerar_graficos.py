import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# Configuração visual acadêmica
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
    df.columns[11]: 'B2_Pouco_Tempo',
    df.columns[12]: 'B3_Mais_Tempo',
    df.columns[13]: 'B3_Piloto_Auto',
    df.columns[14]: 'B3_Frustracao_Sem_Ponto_Parada',
    df.columns[15]: 'B3_Sem_Save',
    df.columns[16]: 'B3_Pressao_Social',
    df.columns[17]: 'B3_Culpa',
    df.columns[18]: 'B4_Etico_Loading',
    df.columns[19]: 'B4_Etico_Grayscale',
    df.columns[20]: 'B4_Amigavel_Resumo',
    df.columns[21]: 'B4_Amigavel_Pausa',
    df.columns[22]: 'B4_Controle_Opcional'
}
df = df.rename(columns=col_map)

colors = ['#d73027', '#fc8d59', '#e0e0e0', '#91bfdb', '#4575b4']
labels_leg = ['1 - Discordo Tot.', '2 - Discordo', '3 - Neutro', '4 - Concordo', '5 - Concordo Tot.']

# --- FIGURA 1: Carga Cognitiva (B2) e Experiência Atual de Desengajamento (B3) ---
b23_cols = [
    'B2_Exaustao', 'B2_Alivio_Estresse', 'B2_Pouco_Tempo',
    'B3_Culpa', 'B3_Mais_Tempo', 'B3_Frustracao_Sem_Ponto_Parada',
    'B3_Sem_Save', 'B3_Piloto_Auto', 'B3_Pressao_Social'
]
b23_labels = [
    'Exaustão mental diária (B2)',
    'Jogo p/ alívio de estresse (B2)',
    'Sessões c/ pouco tempo livre (B2)',
    'Culpa / arrependimento pós-jogo (B3)',
    'Joga além do tempo planejado (B3)',
    'Frustração ao parar sem um ponto de parada (B3)',
    'Falta de save / pausa segura (B3)',
    'Piloto automático quando cansado (B3)',
    'Pressão social em jogos online (B3)'
]

dist_23 = pd.DataFrame({
    col: df[col].value_counts(normalize=True).reindex([1, 2, 3, 4, 5], fill_value=0) * 100
    for col in b23_cols
}).T
dist_23.index = b23_labels
dist_23 = dist_23.iloc[::-1]

fig, ax = plt.subplots(figsize=(9.5, 5.2), dpi=300)
left = np.zeros(len(dist_23))
for i, score in enumerate([1, 2, 3, 4, 5]):
    vals = dist_23[score].values
    ax.barh(dist_23.index, vals, left=left, color=colors[i], edgecolor='white', height=0.62, label=labels_leg[i])
    for j, v in enumerate(vals):
        if v >= 7:
            text_color = 'white' if score in [1, 5] else '#222222'
            ax.text(left[j] + v/2, j, f"{v:.0f}%", ha='center', va='center', fontsize=8.5, fontweight='bold', color=text_color)
    left += vals

ax.set_xlim(0, 100)
ax.set_xlabel('Percentual de Respostas (%)', fontsize=10)
ax.set_title('Carga Cognitiva e Experiência Atual de Desengajamento (N = 58)', fontsize=11.5, fontweight='bold', pad=28)
ax.legend(loc='upper center', bbox_to_anchor=(0.5, 1.11), ncol=5, frameon=False, fontsize=8.5)
sns.despine(top=True, right=True)
plt.tight_layout()
plt.savefig('fig1_rotina_desengajamento.png', dpi=300)
plt.close()

# --- FIGURA 2: Aceitação das Intervenções de Design (B4) ---
b4_cols = ['B4_Etico_Loading', 'B4_Etico_Grayscale', 'B4_Amigavel_Resumo', 'B4_Amigavel_Pausa', 'B4_Controle_Opcional']
b4_labels = [
    'Atraso no carregamento\n(Design Ético)',
    'Tela em tons de cinza\n(Design Ético)',
    'Tela de resumo de sessão\n(Design Amigável)',
    'Aviso de momento de pausa\n(Design Amigável)',
    'Recursos opcionais/configuráveis\n(Agência do Jogador)'
]

dist_4 = pd.DataFrame({
    col: df[col].value_counts(normalize=True).reindex([1, 2, 3, 4, 5], fill_value=0) * 100
    for col in b4_cols
}).T
dist_4.index = b4_labels
dist_4 = dist_4.iloc[::-1]

fig, ax = plt.subplots(figsize=(9, 4.5), dpi=300)
left = np.zeros(len(dist_4))
for i, score in enumerate([1, 2, 3, 4, 5]):
    vals = dist_4[score].values
    ax.barh(dist_4.index, vals, left=left, color=colors[i], edgecolor='white', height=0.6, label=labels_leg[i])
    for j, v in enumerate(vals):
        if v >= 7:
            text_color = 'white' if score in [1, 5] else '#222222'
            ax.text(left[j] + v/2, j, f"{v:.0f}%", ha='center', va='center', fontsize=8.5, fontweight='bold', color=text_color)
    left += vals

ax.set_xlim(0, 100)
ax.set_xlabel('Percentual de Respostas (%)', fontsize=10)
ax.set_title('Aceitação das Intervenções de Design Ético e Amigável (N = 58)', fontsize=11.5, fontweight='bold', pad=28)
ax.legend(loc='upper center', bbox_to_anchor=(0.5, 1.13), ncol=5, frameon=False, fontsize=8.5)
sns.despine(top=True, right=True)
plt.tight_layout()
plt.savefig('fig2_likert_aceitacao.png', dpi=300)
plt.close()

# --- FIGURA 3: Comparação Descritiva entre Abordagens (Boxplot + Média e Mediana) ---
df['Design Ético'] = df[['B4_Etico_Loading', 'B4_Etico_Grayscale']].mean(axis=1)
df['Design Amigável'] = df[['B4_Amigavel_Resumo', 'B4_Amigavel_Pausa']].mean(axis=1)

df_melt = df[['Design Ético', 'Design Amigável']].melt(var_name='Abordagem', value_name='Escore')

fig, ax = plt.subplots(figsize=(6, 4.2), dpi=300)
sns.boxplot(data=df_melt, x='Abordagem', y='Escore', width=0.4, palette=['#fc8d59', '#4575b4'], ax=ax, boxprops=dict(alpha=0.8))
sns.stripplot(data=df_melt, x='Abordagem', y='Escore', color='#222222', size=5, jitter=0.15, alpha=0.5, ax=ax)

means = [df['Design Ético'].mean(), df['Design Amigável'].mean()]
meds = [df['Design Ético'].median(), df['Design Amigável'].median()]
for idx, (m, med) in enumerate(zip(means, meds)):
    ax.text(idx, 5.15, f"M = {m:.2f} | Med = {med:.1f}", ha='center', va='center', fontsize=9, fontweight='bold', color='#222222')

ax.set_ylim(0.8, 5.5)
ax.set_ylabel('Índice de Aceitação (1 a 5)', fontsize=10)
ax.set_xlabel('')
ax.set_title('Distribuição Descritiva: Design Ético vs. Design Amigável', fontsize=11, fontweight='bold')
sns.despine(top=True, right=True)
plt.tight_layout()
plt.savefig('fig3_comparacao_descritiva.png', dpi=300)
plt.close()