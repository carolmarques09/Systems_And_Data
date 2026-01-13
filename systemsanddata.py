import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

df_json = pd.read_json(r'c:\Users\Lenovo\Downloads\vscode notes\systemsanddata\accounts_anonymized.json')
df_json2 = pd.read_json(r'c:\Users\Lenovo\Downloads\vscode notes\systemsanddata\support_cases_anonymized.json')

df = pd.DataFrame(np.random.rand(10, 4), columns=['A', 'B', 'C', 'D'])

df.plot(kind='area', title='SalesForce Data Visualization')
plt.show()