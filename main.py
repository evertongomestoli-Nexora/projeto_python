import seaborn as sns
import logging
import pandas as pd

# Exemplo de DataFrame fictício para teste
df = pd.DataFrame({
    "Driver": ["Hamilton", "Verstappen", "Leclerc"],
    "LapTime": [72.5, 71.8, 73.2]
})

def main():
    # Exemplo de visualização com seaborn
    sns.set(style="darkgrid")
    plot = sns.barplot(x="Driver", y="LapTime", data=df)
    plot.set_title("Comparação de Voltas Rápidas")
    logging.info("Gráfico gerado com seaborn.")

    # Linha extra para praticar commit
    print("Teste de commit no Git")

if __name__ == "__main__":
    main()
