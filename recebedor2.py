import paho.mqtt.client as mqtt
import json
import csv
from datetime import datetime
from filelock import FileLock

MQTT_BROKER = "broker.emqx.io"
MQTT_TOPIC = "moovelab/kirlian/imu"
NOME_ARQUIVO = "dados_biomecanica.csv"

def gravar_amostra(caminho, amostra):
    with FileLock(f"{caminho}.lock"):
        with open(caminho, mode="a", newline="") as arquivo:
            writer = csv.writer(arquivo)
            if arquivo.tell() == 0:
                writer.writerow(["timestamp", "sensor_id", "ax", "ay", "az"])
            writer.writerow(amostra)


# Função atualizada para receber os 5 parâmetros da Versão 2
def on_connect(client, userdata, flags, reason_code, properties):
    if reason_code == 0:
        print("Conectado ao servidor! Escutando os sensores...")
        client.subscribe(MQTT_TOPIC)
    else:
        print(f"Falha ao conectar. Código: {reason_code}")

def on_message(client, userdata, msg):
    try:
        payload = json.loads(msg.payload.decode())
        agora = datetime.now().strftime("%Y-%m-%d %H:%M:%S.%f")[:-3]
        
        sensor_id = payload.get("id")
        ax = payload.get("ax")
        ay = payload.get("ay")
        az = payload.get("az")

        print(f"[{agora}] {sensor_id} -> X: {ax} | Y: {ay} | Z: {az}")

    except (ValueError, AttributeError):
        return

    gravar_amostra(NOME_ARQUIVO, [agora, sensor_id, ax, ay, az])


# Utilizando a versão 2 da API
if __name__ == "__main__":
    client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2)
    client.on_connect = on_connect
    client.on_message = on_message

    print(f"Conectando a {MQTT_BROKER}...")
    client.connect(MQTT_BROKER, 1883, 60)
    client.loop_forever()