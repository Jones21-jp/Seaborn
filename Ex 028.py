#Exercicio 28

import seaborn as sns
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

titanic = pd.read_csv('Titanic-Dataset.csv')
sns.countplot(x = 'Sex',data = titanic, palette=['#1f77b4', '#ff7f0e'])
#Adicionar grade atrás que não sobressaia o gráfico
plt.grid(axis='y', alpha=0.7)
plt.gca().set_axisbelow(True)
plt.show()