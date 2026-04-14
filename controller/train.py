import os
import sys
import traci
from controller.sumo_interface import SumoInterface
from controller.state_extractor import StateExtractor
from controller.reward import RewardCalculator
from rl_agent.agent import Agent

def train(config_path, episodes, model_save_path):
    if 'SUMO_HOME' not in os.environ:
        import sumo
        os.environ['SUMO_HOME'] = sumo.SUMO_HOME

    interface = SumoInterface(config_path)
    actions = [0, 1]
    agent = Agent(actions)
    reward_calc = RewardCalculator()

    for ep in range(episodes):
        interface.start()
        tl_id = traci.trafficlight.getIDList()[0]
        extractor = StateExtractor(tl_id)

        state = extractor.get_state()
        total_reward = 0

        step = 0
        while step < 1000:
            action = agent.choose_action(state)

            target_phase = action * 2
            traci.trafficlight.setPhase(tl_id, target_phase)

            interface.step()
            next_state = extractor.get_state()
            reward = reward_calc.calculate_reward(next_state)

            agent.learn(state, action, reward, next_state)

            state = next_state
            total_reward += reward
            step += 1

            if traci.simulation.getMinExpectedNumber() <= 0:
                break

        interface.close()
        print(f"Episode {ep+1}/{episodes}, Total Reward: {total_reward}")

    agent.save_model(model_save_path)
    print(f"Training complete. Model saved to {model_save_path}")

if __name__ == "__main__":
    train("sumo_network/config.sumocfg", 5, "results/models/rl_model.json")
