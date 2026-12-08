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

## Interpretação e limites

O script `motor_angulo.py` usa médias móveis de cinco amostras e relações trigonométricas entre as componentes da aceleração para estimar a inclinação do sensor. Não determina, por si só, o ângulo anatômico de uma articulação: movimentos com aceleração linear, orientação de montagem e ausência de calibração podem alterar os valores. A janela é definida em amostras, não em segundos, e a interpretação temporal depende da taxa de aquisição. Não há validação clínica documentada.

O painel `dashboard_vivo.py` é uma demonstração: usa MQTT sem TLS na porta 1883 e valores zero quando faltam componentes no payload. Não trate esses zeros como medições verificadas. Para coletas privadas ou de pesquisa, configure um broker com acesso restrito e transporte autenticado/criptografado, valide a integridade das mensagens e registre as unidades, taxas e calibração dos sensores. Não publique dados identificáveis de participantes.

## Aquisição

Para executar o gravador, instale as dependências com `python -m pip install "paho-mqtt>=2,<3" filelock`. O gravador acrescenta cada amostra a `dados_biomecanica.csv` e mantém o cabeçalho ao reiniciar.

[recebedor.py](recebedor.py) acompanha mensagens MQTT. [recebedor2.py](recebedor2.py) grava a coleta em CSV e [dashboard_vivo.py](dashboard_vivo.py) mostra o sinal recebido ao vivo. Configure o broker e o tópico da sua bancada antes da aquisição. Para processar uma coleta própria, [analise_grafica.py](analise_grafica.py) lê o CSV com a coluna timestamp. Os dados públicos em [amostras](amostras/) usam tempo_s.
