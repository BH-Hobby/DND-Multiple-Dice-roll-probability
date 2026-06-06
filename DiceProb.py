import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import DiceFunctions as df


Sides=6
Die=5
arr=df.RollDisPoly(Die,Sides)

# convert polynomial into % probability distribution
Probs=(arr/np.sum(arr))*100


#---------------------------Plots------------------------
plt.bar(np.arange(np.size(Probs)), Probs)

plt.xticks(np.arange(0, np.size(Probs) + 1, 1))

plt.show()