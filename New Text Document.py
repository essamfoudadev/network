import numpy as np


def tanh(x):
    return np.tanh(x)


x = np.array([0.6, 0.9])


w1 = np.array([
    [0.2, -0.3],
    [0.4, 0.1]
])

w2 = np.array([
    [0.3],
    [-0.2]
])


b1 = 0.5
b2 = 0.7

#
hidden_input = np.dot(x, w1) + b1
hidden_output = tanh(hidden_input)

final_input = np.dot(hidden_output, w2) + b2
final_output = tanh(final_input)

print("Output of the network:", final_output)