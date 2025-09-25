🤖 Autonomous DDoS Mitigation Agent (Reinforcement Learning)
This project develops an Autonomous AI Agent capable of real-time detection and self-correction of Distributed Denial of Service (DDoS) attacks in a simulated network environment.

Unlike traditional reactive systems, this agent uses Deep Q-Network (DQN) Reinforcement Learning (RL) to learn the most effective, adaptive, and efficient mitigation strategy (Rate Limiting, IP Banning) to maintain service availability while minimizing False Positives.

✨ Project Highlights
Agentic AI: Implements a full Perceive → Reason → Act → Learn loop for security.

Adaptive Defense: Learns optimal policies (when to act, and how aggressively) via an RL Reward Function.

Technology Stack: Leverages Gymnasium for environment simulation and Stable Baselines3 (DQN) for scalable deep reinforcement learning.

Key Achievement: Transformed a static DDoS detection model into a proactive, mission-critical response system.

📐 RL Architecture and Components
The core of this project is a customized Markov Decision Process (MDP) model defined in the network_env.py file.

Component	Description	Implementation
Environment (E)	A simulated network state, monitoring latency and attack severity.	NetworkEnv(gym.Env) class
State Space (S)	The agent's observation vector.	Box(4,) space: [DDoS_Score, Current_Latency, Server_CPU_Load, Banned_IP_Count]
Action Space (A)	The discrete actions the agent can choose at any step.	Discrete(4) space: [0: Do Nothing, 1: Ban IP, 2: Rate Limit, 3: Reroute Traffic]
Reward Function (R)	Defines success. Incentivizes keeping latency low while penalizing unnecessary actions (False Positives).	Positive: Low Latency during attack (+5). Bonus: Successful mitigation (+50). Negative: High Latency (-10) or Action during peacetime (-5).
Algorithm	Deep Q-Network (DQN)	stable_baselines3.DQN

🚀 Getting Started (How to Run)
These steps assume you have Python 3.9+ installed on a Windows machine.

Prerequisites
Python 3.9+

Repository Files: network_env.py and agent_core.py

Installation and Setup
Navigate and Create Virtual Environment:

Bash
# Use 'py' for the Python Launcher on Windows
py -m venv ddos_agent_env
cd ddos_agent_env
.\ddos_agent_env\Scripts\Activate.ps1
(ddos_agent_env) pip install numpy gymnasium stable-baselines3[extra] torch tensorboard
(ddos_agent_env) python agent_core.py

The script will run the 100,000 timestep training loop, save the model, and print the final evaluation.

📈 Results and Evaluation
NOTE: Fill in the results below after the script has finished running.


🛠️ Files and Code Structure
agent_core.py: The entry point. Handles RL model creation, training, saving, loading, and evaluation loop.

network_env.py: Defines the custom Gymnasium Environment. Contains the state representation, action logic, and the reward function.

ddos_agent_env/: The isolation folder for the Python virtual environment.

ddos_mitigation_agent.zip: The final trained model file (DQN Policy).

ddos_agent_tensorboard/: Directory containing training logs.
