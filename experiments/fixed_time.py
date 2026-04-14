import os
import sys
import traci
from controller.sumo_interface import SumoInterface

def run_fixed_time(config_path):
    if 'SUMO_HOME' not in os.environ:
        import sumo
        os.environ['SUMO_HOME'] = sumo.SUMO_HOME

    interface = SumoInterface(config_path)
    interface.start()

    total_waiting_time = 0
    step = 0
    while step < 1000:
        interface.step()

        for tl_id in traci.trafficlight.getIDList():
            for lane_id in traci.trafficlight.getControlledLanes(tl_id):
                total_waiting_time += traci.lane.getWaitingTime(lane_id)

        step += 1
        if traci.simulation.getMinExpectedNumber() <= 0:
            break

    interface.close()
    print(f"Fixed Time Baseline: Total Waiting Time: {total_waiting_time}")
    return total_waiting_time

if __name__ == "__main__":
    run_fixed_time("sumo_network/config.sumocfg")
