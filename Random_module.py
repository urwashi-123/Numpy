import numpy as np
import random
arr=np.array([1,4,8,3])
print(np.random.seed(1))
print(np.random.shuffle(arr))
print(np.random.choice([1,2,3,4,5],(4,4)))