import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

NOME_ARQUIVO = "dados_biomecanica.csv"

print("Carregando dados para cálculo de ângulos...")
df = pd.read_csv(NOME_ARQUIVO)
df['timestamp'] = pd.to_datetime(df['timestamp'])

sensores = df['sensor_id'].unique()
print(f"Calculando trigonometria para os sensores: {sensores}")

TAMANHO_JANELA = 5 

for sensor in sensores:
    # Filtra os dados do sensor atual
    df_alvo = df[df['sensor_id'] == sensor].copy()
    
    # Primeiro, suavizamos o sinal bruto para evitar que o ângulo "trema"
    df_alvo['ax_smooth'] = df_alvo['ax'].rolling(window=TAMANHO_JANELA, min_periods=1).mean()
    df_alvo['ay_smooth'] = df_alvo['ay'].rolling(window=TAMANHO_JANELA, min_periods=1).mean()
    df_alvo['az_smooth'] = df_alvo['az'].rolling(window=TAMANHO_JANELA, min_periods=1).mean()

    # Aplica as fórmulas trigonométricas (convertendo o resultado de radianos para graus)
    # Pitch (Inclinação Frontal)
    df_alvo['pitch_graus'] = np.degrees(np.arctan2(
        df_alvo['ax_smooth'], 
        np.sqrt(df_alvo['ay_smooth']**2 + df_alvo['az_smooth']**2)
    ))

    # Roll (Inclinação Lateral)
    df_alvo['roll_graus'] = np.degrees(np.arctan2(
        df_alvo['ay_smooth'], 
        np.sqrt(df_alvo['ax_smooth']**2 + df_alvo['az_smooth']**2)
    ))

    # Cria a janela de gráficos
    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(10, 8), sharex=True)
    fig.suptitle(f'Biomecânica: Ângulos de Articulação ({sensor})', fontsize=16)

    # Gráfico do Pitch
    ax1.plot(df_alvo['timestamp'], df_alvo['pitch_graus'], color='purple', linewidth=2)
    ax1.set_ylabel('Pitch Frontal (Graus º)')
    ax1.set_title('Movimento de Flexão/Extensão')
    ax1.grid(True, linestyle=':', alpha=0.7)

    # Gráfico do Roll
    ax2.plot(df_alvo['timestamp'], df_alvo['roll_graus'], color='orange', linewidth=2)
    ax2.set_ylabel('Roll Lateral (Graus º)')
    ax2.set_xlabel('Tempo')
    ax2.set_title('Movimento de Adução/Abdução')
    ax2.grid(True, linestyle=':', alpha=0.7)

    plt.xticks(rotation=45)
    plt.tight_layout()

# Exibe os gráficos
plt.show()