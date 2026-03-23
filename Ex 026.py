#Exercicio 26

import seaborn as sns
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

titanic = pd.read_csv('Titanic-Dataset.csv')
sns.boxplot(x = 'Pclass', y = 'Age', data = titanic, palette=['#1f77b4', '#ff7f0e', '#2ca02c'])
                                                               #Azul      #Laranja   #Verde
#Adicionar título e rótulos nos eixos
plt.title('Distribuição das Idades por Classe no Titanic')
plt.xticks([0,1,2],['Primeira Classe', 'Segunda Classe', 'Terceira Classe'])
plt.xlabel('')
plt.ylabel('Idade')

#Adicionar grade atrás que não sobressaia o gráfico
plt.grid(axis='y', alpha=0.7)
plt.gca().set_axisbelow(True)

plt.show()