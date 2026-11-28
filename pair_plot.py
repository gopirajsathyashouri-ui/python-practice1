import pandas as pd 
import matplotlib.pyplot as plt 
import seaborn as sns 

data = {
    'Study_Hours': [2, 3, 4, 5, 6, 7, 8, 2, 5, 9],
    'Marks': [40, 45, 55, 60, 65, 75, 85, 42, 62, 95],
    'Sleep_Hours': [8, 7, 7, 6, 7, 6, 8, 9, 5, 7],
    'Age': [18, 19, 20, 21, 22, 20, 19, 18, 21, 22],
    'Result': [
        'Fail', 'Fail', 'Pass', 'Pass', 'Pass',
        'Pass', 'Pass', 'Fail', 'Pass', 'Pass'
    ]
}
df = pd.DataFrame(data)
sns.pairplot(
    df,
    hue= 'Result')
plt.show()

