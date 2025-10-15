# True or False bases on condition
import numpy as np
arr=np.array([3,5,7]).all()
condition=(arr>2) or (arr<20)
print(condition)