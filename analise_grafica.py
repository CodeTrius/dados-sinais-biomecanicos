import pandas as pd
import matplotlib.pyplot as plt

NOME_ARQUIVO = "dados_biomecanica.csv"

# 1. Carregar os dados
print("Carregando dados do CSV...")
df = pd.read_csv(NOME_ARQUIVO)
df['timestamp'] = pd.to_datetime(df['timestamp'])

# 2. Descobrir todos os sensores únicos no arquivo
sensores = df['sensor_id'].unique()
print(f"Encontrados {len(sensores)} sensores: {sensores}")

TAMANHO_JANELA = 5 

# 3. Criar um gráfico para CADA sensor encontrado
for sensor in sensores:
    print(f"Processando gráficos para: {sensor}")
    
    # Filtra os dados só para o sensor atual do loop
    df_alvo = df[df['sensor_id'] == sensor].copy()
    
    # Aplica o filtro de média móvel
    df_alvo['ax_smooth'] = df_alvo['ax'].rolling(window=TAMANHO_JANELA, min_periods=1).mean()
    df_alvo['ay_smooth'] = df_alvo['ay'].rolling(window=TAMANHO_JANELA, min_periods=1).mean()
    df_alvo['az_smooth'] = df_alvo['az'].rolling(window=TAMANHO_JANELA, min_periods=1).mean()

    # Cria a figura (janela) para este sensor
    fig, (ax1, ax2, ax3) = plt.subplots(3, 1, figsize=(10, 8), sharex=True)
    fig.suptitle(f'Análise Biomecânica - Tratamento de Ruído ({sensor})', fontsize=16)

    # Eixo X
    ax1.plot(df_alvo['timestamp'], df_alvo['ax'], label='Bruto', color='lightgray', linestyle='--')
    ax1.plot(df_alvo['timestamp'], df_alvo['ax_smooth'], label='Filtrado', color='red')
    ax1.set_ylabel('Acel. X (g)')
    ax1.legend(loc='upper right')
    ax1.grid(True, linestyle=':', alpha=0.7)

    # Eixo Y
    ax2.plot(df_alvo['timestamp'], df_alvo['ay'], label='Bruto', color='lightgray', linestyle='--')
    ax2.plot(df_alvo['timestamp'], df_alvo['ay_smooth'], label='Filtrado', color='green')
    ax2.set_ylabel('Acel. Y (g)')
    ax2.legend(loc='upper right')
    ax2.grid(True, linestyle=':', alpha=0.7)

    # Eixo Z
    ax3.plot(df_alvo['timestamp'], df_alvo['az'], label='Bruto', color='lightgray', linestyle='--')
    ax3.plot(df_alvo['timestamp'], df_alvo['az_smooth'], label='Filtrado', color='blue')
    ax3.set_ylabel('Acel. Z (g)')
    ax3.set_xlabel('Tempo')
    ax3.legend(loc='upper right')
    ax3.grid(True, linestyle=':', alpha=0.7)

    plt.xticks(rotation=45)
    plt.tight_layout()

# 4. Exibir todas as janelas geradas de uma vez
plt.show()