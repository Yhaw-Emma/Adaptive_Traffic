import os
import sys
import traci
from controller.sumo_interface import SumoInterface
from controller.state_extractor import StateExtractor
from rl_agent.agent import Agent

def evaluate(config_path, model_path):
    if 'SUMO_HOME' not in os.environ:
        import sumo
        os.environ['SUMO_HOME'] = sumo.SUMO_HOME

    interface = SumoInterface(config_path)
    actions = [0, 1]
    agent = Agent(actions, epsilon=0.0)
    agent.load_model(model_path)

    interface.start()
    tl_id = traci.trafficlight.getIDList()[0]
    extractor = StateExtractor(tl_id)

    total_waiting_time = 0
    step = 0
    while step < 1000:
        state = extractor.get_state()
        action = agent.choose_action(state, explore=False)

        traci.trafficlight.setPhase(tl_id, action * 2)

        interface.step()

        for lane_id in traci.trafficlight.getControlledLanes(tl_id):
            total_waiting_time += traci.lane.getWaitingTime(lane_id)

        step += 1
        if traci.simulation.getMinExpectedNumber() <= 0:
            break

    interface.close()
    print(f"Evaluation complete. Total Waiting Time: {total_waiting_time}")
    return total_waiting_time

if __name__ == "__main__":
    evaluate("sumo_network/config.sumocfg", "results/models/rl_model.json")
