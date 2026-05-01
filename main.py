import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

july_data = {
    'Day': ['Monday','Tuesday','Wednesday','Thursday','Friday','Saturday','Sunday'],
    'New Births': [12,15,11,9,1,9,21]
}

august_data = {
    'Day': ['Monday','Tuesday','Wednesday','Thursday','Friday','Saturday','Sunday'],
    'New Births': [17,5,2,11,1,8,29]
}

df_july = pd.DataFrame(july_data)
df_august = pd.DataFrame(august_data)

plt.figure(figsize=(8,5))
plt.plot(df_july['Day'], df_july['New Births'], marker='o', linestyle='--', linewidth=2, color='blue', label='July')
plt.plot(df_august['Day'], df_august['New Births'], marker='s', linestyle='-', linewidth=2, color='red', label='August')
plt.xlabel('Day')
plt.ylabel('New Births')
plt.title('Birth Rate Comparison')
plt.legend()
plt.tight_layout()
plt.show()

x = np.arange(1,11)
y = 6*x**2 + x + 1

plt.figure(figsize=(8,5))
plt.plot(x, y, marker='^', linestyle='-', linewidth=2, color='green')
plt.xlabel('x')
plt.ylabel('y')
plt.title('y = 6x² + x + 1')
plt.tight_layout()
plt.show()