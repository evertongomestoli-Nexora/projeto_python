# main.py

import sys
import logging
import pandas as pd
import seaborn as sns

# Importa a classe do pacote dentro de src
from src.f1.domain.models import FastestLapEntry

# Configuração de logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
    handlers=[logging.StreamHandler(sys.stdout)]
)

def main():
    logging.info("Iniciando aplicação F1 Dashboard...")

    # Exemplo de uso da classe FastestLapEntry
    lap = FastestLapEntry(lap_time="1:20.345", driver="Hamilton")
    logging.info(f"Entrada criada: {lap}")

    # Exemplo simples de dataframe com pandas
    data = {
        "Driver": ["Hamilton", "Verstappen", "Leclerc"],
        "LapTime": ["1:20.345", "1:20.567", "1:21.002"]
    }
    df = pd.DataFrame(data)
    logging.info("DataFrame de voltas rápidas criado:")
    logging.info(df)

    # Exemplo de visualização com seaborn
    sns.set(style="darkgrid")
    plot = sns.barplot(x="Driver", y="LapTime", data=df)
    plot.set_title("Comparação de Voltas Rápidas")
    logging.info("Gráfico gerado com seaborn.")

if __name__ == "__main__":
    main()
