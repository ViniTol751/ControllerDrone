import paho.mqtt.client as paho
from paho import mqtt
import time

# ========== VARIÁVEL GLOBAL ==========
conectado = False

# ========== CALLBACK DE CONEXÃO ==========
def on_connect(client, userdata, flags, rc, properties=None):
    global conectado
    if rc == 0:
        print("✅ Conectado ao HiveMQ Cloud!")
        conectado = True
    else:
        print(f"❌ Falha na conexão: {rc}")

# ========== CRIAR CLIENTE ==========
client = paho.Client(client_id="drone_publisher", userdata=None, protocol=paho.MQTTv5)
client.tls_set(tls_version=mqtt.client.ssl.PROTOCOL_TLS)   
client.username_pw_set("drone_controller", "Casa1596-")

# ⚠️ CONFIGURAR CALLBACK
client.on_connect = on_connect

# ========== CONECTAR ==========
print("🔌 Conectando ao broker...")
client.connect("28fe50f769b9408f9127efc31bfdbf0d.s1.eu.hivemq.cloud", 8883)

# ⚠️ INICIAR LOOP
client.loop_start()

# ⚠️ AGUARDAR CONEXÃO
print("⏳ Aguardando conexão...")
while not conectado:
    time.sleep(0.1)

print("\n📡 Iniciando publicação...\n")

# ========== PUBLICAR ==========
contador = 0

try:
    while True:
        contador += 1
        mensagem = f"Mensagem {contador}"
        
        # Publicar
        result = client.publish("teste/dados", payload=mensagem, qos=1)
        
        if result.rc == 0:
            print(f"📤 Enviado: {mensagem}")
        else:
            print(f"❌ Falha ao enviar: {result.rc}")
        
        time.sleep(2)

except KeyboardInterrupt:
    print("\n🛑 Parando...")
    client.loop_stop()
    client.disconnect()
    print("✅ Desconectado!")