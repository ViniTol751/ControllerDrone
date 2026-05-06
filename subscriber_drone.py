import paho.mqtt.client as paho
from paho import mqtt
import time
import random

# Função callback quando conecta
def on_connect(client, userdata, flags, rc, properties=None):
    if rc == 0:
        print("✅ Conectado ao HiveMQ Cloud!")
        print("👂 Aguardando mensagens...\n")
        
        # Subscrever ao tópico
        client.subscribe("teste/#", qos=1)
    else:
        print(f"❌ Falha: {rc}")

# Função callback quando recebe mensagem
def on_message(client, userdata, msg):
    print(f"📩 [{msg.topic}]: {msg.payload.decode()}")

# Criar cliente com ID aleatório
client_id = f"drone_sub_{random.randint(10000, 99999)}"
print(f"🆔 Client ID: {client_id}")

client = paho.Client(client_id=client_id, userdata=None, protocol=paho.MQTTv5)

# Configurar TLS
client.tls_set(tls_version=mqtt.client.ssl.PROTOCOL_TLS)

# ⚠️ USERNAME CORRETO (IGUAL AO PUBLISHER!)
client.username_pw_set("drone_controller", "Casa1596-")
#                      ^^^^^^^^^^^^^^^^
#                      MESMO USERNAME DO PUBLISHER!

# Configurar callbacks
client.on_connect = on_connect
client.on_message = on_message

# Conectar
print("🔌 Conectando ao broker...\n")
client.connect("28fe50f769b9408f9127efc31bfdbf0d.s1.eu.hivemq.cloud", 8883)

# Loop infinito
client.loop_forever()