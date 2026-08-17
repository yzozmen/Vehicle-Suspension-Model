import numpy as np
import matplotlib.pyplot as plt
from scipy.integrate import solve_ivp


# Physical parameters
m = 250.0       # Sprung mass 
k = 15000.0     # Reference spring stiffness 

# Critical damping coefficient
c_critical = 2 * np.sqrt(m * k)

print(f"Critical damping coefficient: {c_critical:.2f} N·s/m")


# Suspension model
def suspension_system(t, y, m, c, k):
    """
    Single-degree-of-freedom mass-spring-damper model.

    Equation of motion:
        m*x'' + c*x' + k*x = F(t)

    Free vibration case:
        F(t) = 0
    """

    x, v = y

    force = 0.0

    dxdt = v
    dvdt = (force - c * v - k * x) / m

    return [dxdt, dvdt]


# Initial conditions
x0 = 0.10       # Initial displacement
v0 = 0.0        # Initial velocity 

# Simulation time
t_start = 0.0
t_end = 5.0
t_eval = np.linspace(t_start, t_end, 1000)


# Damping comparison
damping_cases = {
    "Underdamped (ratio = 0.25)": 0.25 * c_critical,
    "Critically damped (ratio = 1.00)": 1.00 * c_critical,
    "Overdamped (ratio = 2.00)": 2.00 * c_critical
}

plt.figure(figsize=(10, 6))

for label, c in damping_cases.items():

    solution = solve_ivp(
        suspension_system,
        [t_start, t_end],
        [x0, v0],
        t_eval=t_eval,
        args=(m, c, k)
    )

    displacement = solution.y[0]

    plt.plot(
        solution.t,
        displacement,
        label=label
    )

plt.axhline(0, linewidth=0.8)

plt.xlabel("Time (s)")
plt.ylabel("Displacement (m)")
plt.title("Damping Response")

plt.legend()
plt.grid()
plt.tight_layout()

plt.savefig(
    "figures/damping_comparison.png",
    dpi=300
)

plt.show()


# Spring stiffness comparison
stiffness_values = [10000.0, 15000.0, 25000.0]

# Keep damping ratio constant
ratio = 0.25

plt.figure(figsize=(10, 6))

for k_test in stiffness_values:

    c_test = ratio * 2 * np.sqrt(m * k_test)

    solution = solve_ivp(
        suspension_system,
        [t_start, t_end],
        [x0, v0],
        t_eval=t_eval,
        args=(m, c_test, k_test)
    )

    displacement = solution.y[0]

    plt.plot(
        solution.t,
        displacement,
        label=f"k = {k_test:.0f} N/m"
    )

plt.axhline(0, linewidth=0.8)

plt.xlabel("Time (s)")
plt.ylabel("Displacement (m)")
plt.title("Spring Stiffness Response")

plt.legend()
plt.grid()
plt.tight_layout()

plt.savefig(
    "figures/stiffness_comparison.png",
    dpi=300
)

plt.show()