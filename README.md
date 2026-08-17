# Vehicle Suspension Model

This project shows a simple vehicle suspension model using a mass, spring, and damper system.

The motion of the system is described by:

m*x'' + c*x' + k*x = F(t)

In this project, no external force is applied:

F(t) = 0

## Purpose

The purpose of this project is to see how damping and spring stiffness change the motion of the suspension system.

The model is solved in Python using SciPy.

## Parameters

- Mass: 250 kg
- Spring stiffness: 15000 N/m
- Initial displacement: 0.10 m
- Initial velocity: 0 m/s
- Simulation time: 5 s

## Damping Response

Three damping cases were compared:

- Underdamped: ratio = 0.25
- Critically damped: ratio = 1.00
- Overdamped: ratio = 2.00

![Damping Response](figures/damping_comparison.png)

With low damping, the system oscillates before reaching equilibrium.

Critical damping brings the system back to equilibrium quickly without oscillation.

Overdamping also prevents oscillation, but the system returns more slowly.

## Spring Stiffness Response

Three spring stiffness values were compared:

- 10000 N/m
- 15000 N/m
- 25000 N/m

The damping ratio was kept constant.

![Spring Stiffness Response](figures/stiffness_comparison.png)

As spring stiffness increases, the system oscillates faster.

## Tools

- Python
- NumPy
- SciPy
- Matplotlib