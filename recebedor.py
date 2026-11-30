import paho.mqtt.client as mqtt

MQTT_BROKER = "broker.emqx.io"
MQTT_TOPIC = "moovelab/kirlian/imu"

# CORREÇÃO: Adicionados 'reason_code' e 'properties' para a Versão 2
def on_connect(client, userdata, flags, reason_code, properties):
    if reason_code == 0:
        print("Conectado ao servidor MQTT! Escutando...")
        client.subscribe(MQTT_TOPIC)
    else:
        print(f"Falha ao conectar. Código: {reason_code}")

def on_message(client, userdata, msg):
    print(f"[{msg.topic}] {msg.payload.decode()}")

# Cria o cliente MQTT com a API versão 2
client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2)
client.on_connect = on_connect
client.on_message = on_message

print(f"Conectando a {MQTT_BROKER}...")
client.connect(MQTT_BROKER, 1883, 60)

# Mantém o script rodando escutando a porta
client.loop_forever()