# System Architecture

```mermaid
graph TD
    A[SUMO Simulation] -->|TraCI| B[SumoInterface]
    B --> C[StateExtractor]
    B --> D[RewardCalculator]
    C -->|State| E[RL Agent]
    D -->|Reward| E
    E -->|Action| B
    E -->|Q-Values| F[Q-Table]
    F <--> G[(JSON Storage)]
```

# Control Flow

1. **Initialize**: Load SUMO network, routes, and Agent (with Q-Table).
2. **Step**:
    a. Extract state (halting vehicles, occupancy) from simulation.
    b. Agent chooses action (Green Phase) based on epsilon-greedy policy.
    c. Apply action to SUMO via TraCI.
    d. Step simulation forward.
    e. Calculate reward (negative halting count).
    f. Update Q-Table using Q-Learning rule.
3. **Repeat**: Until end of episode or simulation.
4. **Save**: Export updated Q-Table to JSON.
