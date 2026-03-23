#Exercicio 29

import seaborn as sns
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

titanic = pd.read_csv('Titanic-Dataset.csv')

g = sns.FacetGrid(data=titanic, col = 'Sex')
g.map(sns.histplot, 'Age',bins = 10)

#Adicionar grade atrás que não sobressaia o gráfico em todos os subplots
for ax in g.axes.flat:
    ax.grid(axis='y', alpha=0.7)
    ax.set_axisbelow(True)
plt.show()