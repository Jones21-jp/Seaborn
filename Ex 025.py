#Exercicio 25

import seaborn as sns
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

titanic = pd.read_csv('Titanic-Dataset.csv')
sns.histplot(titanic['Fare'], bins= 30, color='Red')
plt.grid(True)
plt.show()