#Exercicio 24

import seaborn as sns
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

titanic = pd.read_csv('Titanic-Dataset.csv')
print(titanic.info())
sns.jointplot(data=titanic, x = 'Fare', y = 'Age')
plt.grid(True)
plt.show()