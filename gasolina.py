import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv('gasolina.csv', sep=',')
sns.set(style="darkgrid")
ax = sns.lineplot(x="dia", y="venda", data=df)
plt.xlabel("Dia")
plt.ylabel("Preço")
plt.title("Preço médio da gasolina na cidade de São Paulo")
plt.savefig('gasolina.png')
