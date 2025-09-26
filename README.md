🤖 Autonomous DDoS Defense Agent (Reinforcement Learning)
This project demonstrates an intelligent, fully Autonomous AI Agent that uses Deep Reinforcement Learning (DQN) to combat Distributed Denial of Service (DDoS) attacks in real-time.

The core achievement is building a system that can immediately and intelligently decide the optimal defense strategy—like banning an attacker's IP or rate-limiting traffic—without needing human intervention.

✨ The Project's Success Story
The agent was successfully trained in a simulated environment to solve a core security challenge: keeping network services available while under attack. The training results confirm this achievement:

Learning Confirmed: During training (100,000 steps), the agent's average reward score dramatically improved, climbing from a penalty-heavy start (≈−8,000 points) to a final, consistently high score of +990.20 points.

Proactive Defense: This massive increase in reward proves the agent learned to prioritize effective actions (like IP Ban) that quickly drop network congestion, successfully mitigating the attack.

Real-Time Capability: When deployed for live inference, the agent monitors network conditions and makes a defense decision every 5 seconds, replacing the slow human response time with machine-speed, calculated action.

🧠 How the Agent Makes Decisions
The agent is built on the Reinforcement Learning principle of Perceive → Decide → Act.

Perception: The system monitors key indicators—simulated network performance metrics like DDoS Threat Score and Current Latency—to determine the network's vulnerability state.

Intelligence (DQN): The agent's brain is a Deep Q-Network (DQN) model. This model was trained to maximize reward, which taught it the precise moment and method to apply mitigation.

Action: The agent chooses from a set of discrete tools (IP Ban, Rate Limit, Reroute) and enforces the action, simulating an automatic update to a firewall or security appliance.

🌐 Project Environment & Ethical Testing
The project utilizes an ethical, controlled environment to ensure safety and repeatability:

The Testbed: The defense agent runs on the Windows host machine and monitors traffic flowing between two isolated Virtual Machines: a Kali Linux Attacker (launching a SYN flood) and an Ubuntu Server Victim (hosting a simple web server).

Safe Isolation: The VMs are connected via an Internal Network, ensuring that all simulated attacks and mitigation actions remain safely confined to your local computer.

🛠️ Get Started and Run the Live Demo
To replicate the project and see the agent in action:

Install Dependencies: Ensure your Python environment is active and you have installed all necessary libraries, including stable-baselines3, gymnasium, tensorboard, and psutil.

Training: Run the agent_core.py script once to train and save the policy model (ddos_mitigation_agent.zip).

Run the Live Agent: Once training is complete, start your Kali VM attack and run the production script to see the real-time defense decisions:

Bash
# Example command to run the live decision loop
python production_agent.py
