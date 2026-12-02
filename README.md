# dados-sinais-biomecanicos

Coleta e análise de sinais biomecânicos em Python.

Use medições próprias ou sintéticas nos caminhos CSV indicados pelos scripts.

## Começar pelas amostras

Na raiz do projeto, o exemplo abaixo abre uma coleta com tempo relativo em segundos:

~~~python
import pandas as pd
import matplotlib.pyplot as plt

dados = pd.read_csv("amostras/1dados_biomecanica-relativo.csv")
sensor = dados["sensor_id"].iloc[0]
dados.loc[dados.sensor_id == sensor].plot(x="tempo_s", y=["ax", "ay", "az"])
plt.xlabel("Tempo (s)")
plt.show()
~~~

## Aquisição

Para executar o gravador, instale as dependências com `python -m pip install "paho-mqtt>=2,<3" filelock`. O gravador acrescenta cada amostra a `dados_biomecanica.csv` e mantém o cabeçalho ao reiniciar.

[recebedor.py](recebedor.py) acompanha mensagens MQTT. [recebedor2.py](recebedor2.py) grava a coleta em CSV e [dashboard_vivo.py](dashboard_vivo.py) mostra o sinal recebido ao vivo. Configure o broker e o tópico da sua bancada antes da aquisição. Para processar uma coleta própria, [analise_grafica.py](analise_grafica.py) lê o CSV com a coluna timestamp. Os dados públicos em [amostras](amostras/) usam tempo_s.
