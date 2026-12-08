import numpy as np
import matplotlib.pyplot as plt
from math import erf, sqrt, pi
from pathlib import Path

# Reference value
I = 0.746824132812427

# Sample sizes and number of repetitions
N_values = [100, 1000, 10000, 100000]
M = 100

rng = np.random.default_rng(42)
rmse_values = []

# Theoretical standard deviation
sigma = sqrt(
    sqrt(pi) / (2 * sqrt(2)) * erf(sqrt(2)) - I**2
)

print(f"Reference value = {I:.15f}")
print("Random seed = 42; repetitions = 100")
print(f"Theoretical standard deviation = {sigma:.8f}")
print()

for N in N_values:

    # Single Monte Carlo experiment
    U = rng.random(N)
    V = np.exp(-U**2)

    I_hat = np.mean(V)
    S_N = np.std(V, ddof=1)

    # 95% confidence interval
    margin = 1.96 * S_N / np.sqrt(N)
    lower = I_hat - margin
    upper = I_hat + margin

    # Repeat the experiment M times
    estimates = np.zeros(M)

    for j in range(M):
        U = rng.random(N)
        estimates[j] = np.mean(np.exp(-U**2))

    # Empirical RMSE
    rmse = np.sqrt(np.mean((estimates - I)**2))
    rmse_values.append(rmse)

    print(f"N = {N}")
    print(f"Estimate = {I_hat:.8f}")
    print(f"95% CI = [{lower:.8f}, {upper:.8f}]")
    print(f"Absolute error = {abs(I_hat - I):.8f}")
    print(f"Empirical RMSE = {rmse:.8f}")
    print(f"Theoretical RMSE = {sigma / sqrt(N):.8f}")
    print()

# Theoretical RMSE
N_array = np.array(N_values)
theoretical_rmse = sigma / np.sqrt(N_array)

# Log-log plot
plt.loglog(
    N_values, rmse_values,
    "o-", label="Empirical RMSE"
)

plt.loglog(
    N_values, theoretical_rmse,
    "--", label=r"Theoretical RMSE ($\sigma N^{-1/2}$)"
)

plt.xlabel("Sample Size N")
plt.ylabel("RMSE")
plt.title("Monte Carlo Integration Error")
plt.grid(True, which="both")
plt.legend()
plt.tight_layout()
plt.savefig(
    Path(__file__).with_name("SI140A_HW_10_RMSE.png"),
    dpi=220
)
plt.close()
