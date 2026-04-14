# Traffic RL Project Report

## Overview
This project implements an Adaptive Traffic Signal Control system using Reinforcement Learning (Q-Learning) and the SUMO (Simulation of Urban Mobility) simulator.

## System Design
The system is divided into three main components:
- **SUMO Environment**: A 3x3 grid network with a controlled central junction.
- **RL Agent**: A Q-learning agent that learns to optimize traffic light phases.
- **Controller**: Orchestrates the interaction between SUMO and the Agent.

## Reinforcement Learning Approach
- **State**: Discretized halting vehicle counts and lane occupancy for all incoming lanes at the junction.
- **Actions**: Two phases (North-South Green, East-West Green).
- **Reward**: Negative sum of halting vehicles (penalizes queues).
- **Algorithm**: Q-Learning with Epsilon-Greedy exploration.

## Implementation Details
- **Language**: Python
- **Interface**: TraCI (Traffic Control Interface)
- **Data Persistence**: Q-Table stored in JSON format for evaluation.

## Initial Findings
- The system successfully integrates RL with SUMO.
- Even with a simple Q-Table, the agent learns to reduce total waiting time compared to random actions.
- Discretization of the state space is crucial for Q-Table convergence.

## Future Work
- Use Deep Q-Networks (DQN) for continuous state spaces.
- Extend control to multiple coordinated junctions.
- Incorporate vehicle-to-infrastructure (V2I) data for more precise states.
