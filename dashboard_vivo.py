import paho.mqtt.client as mqtt
import matplotlib.pyplot as plt
import matplotlib.animation as animation
import json
import math
import threading
from collections import deque

# Configurações da Rede
MQTT_BROKER = "broker.emqx.io"
MQTT_TOPIC = "moovelab/kirlian/imu"

# Criamos "filas" para guardar os últimos 50 pontos
MAX_PONTOS = 50
dados_x = deque([math.nan]*MAX_PONTOS, maxlen=MAX_PONTOS)
dados_y = deque([math.nan]*MAX_PONTOS, maxlen=MAX_PONTOS)
dados_z = deque([math.nan]*MAX_PONTOS, maxlen=MAX_PONTOS)
amostras_lock = threading.Lock()

# Função para avisar que conectou e ASSINAR O TÓPICO (A correção foi aqui!)
def on_connect(client, userdata, flags, reason_code, properties):
    if reason_code == 0:
        print("Conectado ao servidor! Escutando o sensor...")
        client.subscribe(MQTT_TOPIC)
    else:
        print(f"Falha ao conectar. Código: {reason_code}")

# Função para capturar os dados do MQTT
def on_message(client, userdata, msg):
    try:
        payload = json.loads(msg.payload.decode())
        
        # Filtra apenas um sensor para o gráfico ficar limpo
        if not isinstance(payload, dict) or payload.get("id") != "esp32_01":
            return
        values = [payload.get(key) for key in ("ax", "ay", "az")]
        if not all(type(v) in (int, float) and math.isfinite(v) for v in values):
            return
        with amostras_lock:
            dados_x.append(values[0])
            dados_y.append(values[1])
            dados_z.append(values[2])
    except (ValueError, UnicodeError, OverflowError):
        return

# Configuração do Cliente MQTT
client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2)
client.on_connect = on_connect  # Dizemos ao cliente para usar a função de conexão
client.on_message = on_message
client.connect(MQTT_BROKER, 1883, 60)

# Inicia a escuta da rede em SEGUNDO PLANO
client.loop_start() 

# ---------------- CONFIGURAÇÃO DO GRÁFICO ----------------
fig, ax = plt.subplots(figsize=(10, 6))
fig.canvas.manager.set_window_title('Moove Lab - Telemetria')

ax.set_title('Monitoramento Biomecânico em Tempo Real (Sensor 01)', fontsize=14)
ax.set_ylabel('Aceleração (g)')
ax.set_ylim(-20, 20) 
ax.grid(True, linestyle=':', alpha=0.7)

# Inicializa as linhas
linha_x, = ax.plot(dados_x, label='Aceleração X', color='red', linewidth=2)
linha_y, = ax.plot(dados_y, label='Aceleração Y', color='green', linewidth=2)
linha_z, = ax.plot(dados_z, label='Aceleração Z', color='blue', linewidth=2)
ax.legend(loc='upper right')

def atualizar_grafico(frame):
    with amostras_lock:
        x, y, z = list(dados_x), list(dados_y), list(dados_z)
    linha_x.set_ydata(x)
    linha_y.set_ydata(y)
    linha_z.set_ydata(z)
    return linha_x, linha_y, linha_z

ani = animation.FuncAnimation(fig, atualizar_grafico, interval=100, cache_frame_data=False)

print("Iniciando Dashboard Real-Time. Vá no Wokwi e mexa o sensor!")
plt.tight_layout()
try:
    plt.show()
finally:
    client.disconnect()
    client.loop_stop()