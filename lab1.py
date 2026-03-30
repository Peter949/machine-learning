import numpy as np

#Chapter B

a = np.array([[1],[5],[-3],[2]])
b = np.array([[8],[2],[4],[7]])

#a

a1 = b - a
a2 = np.transpose(2*a)+np.transpose(3*b)

print(f'{a1}\n{a2}')

b1 = np.dot(np.transpose(a), b)

print(b1)

#b

def normalize(v):
    return v/np.linalg.norm(v)

print(normalize(a))

#c

people_data = np.array([[170, 65], [174, 80], [179, 90], [166, 62]])

def calc(v):
    return np.mean(v, axis=0)

def calc2(v):
    leng = len(v)
    new_v = [1, 1, 1, 1]
    v = v.T
    v = np.dot(v, new_v)
    return v/leng

result = np.array([calc2(people_data)])
print(result, result.shape)

#Chapter C

#a

def signed_dist(x, th, th0):
    return (np.dot(th.T, x) + th0)/np.linalg.norm(th)

x = np.array([[-2],[-2]])
th = np.array([[-1],[3.5]])
th0 = 3
print(signed_dist(x, th, th0))

#b

def positive(x, th, th0):
    a = signed_dist(x, th, th0)
    if(a > 0):
        return 1
    elif(a == 0):
        return 0
    else:
        return -1

print(positive(x, th, th0))

#c

d = 

data = np.array()
labels = np.array()

def score(data, labels, th, th0):

