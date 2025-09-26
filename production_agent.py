import time
import numpy as np
import psutil
import random # Used to simulate the DDoS Detection Score
from stable_baselines3 import DQN

# --- 1. CONFIGURATION ---
MODEL_PATH = "ddos_mitigation_agent.zip"
REFRESH_RATE = 5 # Check and act every 5 seconds

# --- 2. REAL-TIME SENSOR MODULE (The new NetworkEnv.step replacement) ---
def collect_real_time_metrics():
    """
    Simulates gathering the required 4-feature State Vector from the network.
    In a real SOC system, this would be API calls to monitoring tools.
    """
    
    # 1. DDoS Score: SIMULATED (The output of your original ML model)
    #    We simulate an attack that comes and goes to test the agent's response.
    #    It's 80% likely to be an attack (score > 0.5)
    ddos_score = random.uniform(0.4, 1.0) if random.random() > 0.2 else random.uniform(0.0, 0.4)
    
    # 2. Server Latency (Estimated/Mocked based on assumed attack severity)
    #    High score -> High Latency (e.g., up to 90ms)
    latency = 10 + (ddos_score * 80) 
    
    # 3. Server CPU Load (Actual reading from your PC)
    cpu_load = psutil.cpu_percent(interval=None)
    
    # 4. Banned IP Count (We assume we can read this from a mock firewall)
    banned_ip_count = 0 
    
    # Package into the required 4-feature observation space (S)
    obs = np.array([ddos_score, latency, cpu_load, banned_ip_count], dtype=np.float32)
    
    print("-" * 50)
    print(f"[{time.strftime('%H:%M:%S')}] Sensing Network State...")
    print(f"   DDoS Threat Score: {ddos_score:.2f} (Agent's primary input)")
    print(f"   Current Latency:   {latency:.2f} ms")
    
    return obs

# --- 3. REAL-WORLD ACTION MODULE (Enforcement/Tools) ---
def execute_real_world_action(action_index, obs):
    """
    Replaces the simulated action from the environment with real logging/enforcement.
    """
    
    action_map = {
        0: "Action: Do Nothing (Network is safe or threat is low)",
        1: f"Action: ENFORCED IP BAN (Banned IP Count: {int(obs[3] + 1)})",
        2: "Action: APPLY RATE LIMIT (Targeting volumetric flow)",
        3: "Action: REROUTE TRAFFIC (Diverting to scrubbing center)",
    }
    
    action_taken = action_map.get(action_index, "Unknown Action")
    
    # Log the decision taken by the AI Agent
    print(f"   Agent Decision: {action_taken}")
    
    if action_index != 0:
        print("   >>> ENFORCEMENT TRIGGERED: Action logged to SIEM system.")

# --- 4. PRODUCTION LOOP ---
try:
    # Load the TRAINED Model (Inference Mode)
    model = DQN.load(MODEL_PATH)
    print(f"--- AI Agent Loaded Successfully: {MODEL_PATH} ---")
    
    while True:
        # A. PERCEIVE: Get the current network state
        current_obs = collect_real_time_metrics()
        
        # B. DECIDE: The agent predicts the best action based on the state (S)
        #    'deterministic=True' ensures the agent chooses the learned best action every time
        action_index, _ = model.predict(current_obs, deterministic=True)
        
        # C. ACT: Execute the real-world tool/action
        execute_real_world_action(int(action_index), current_obs)
        
        # Wait for the next check interval
        time.sleep(REFRESH_RATE)

except FileNotFoundError:
    print(f"\nERROR: Model file not found at {MODEL_PATH}.")
    print("Please ensure you ran agent_core.py successfully to train and save the model.")
except Exception as e:
    print(f"\nAn error occurred: {e}")