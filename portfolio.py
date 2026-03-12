import numpy as np

def portfolio_return(weights, returns):
    return np.dot(weights, returns)

def portfolio_risk(weights, cov_matrix):
    return np.sqrt(np.dot(weights.T, np.dot(cov_matrix, weights)))

# example data
returns = np.array([0.12, 0.10, 0.07])
weights = np.array([0.4, 0.4, 0.2])

cov_matrix = np.array([
[0.005, -0.010, 0.004],
[-0.010, 0.040, -0.002],
[0.004, -0.002, 0.023]
])

print("Expected return:", portfolio_return(weights, returns))
print("Portfolio risk:", portfolio_risk(weights, cov_matrix))
