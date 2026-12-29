# Continuous Control

A reinforcement learning agent that moves 20 simulated robot arms so that each hand stays on a moving target. It needed
112 episodes and 29 minutes to reach the goal of the task, a mean score of 30 over 100 episodes.

This is my solution of project 2 of Udacity's Deep Reinforcement Learning Nanodegree. The agent uses
[DDPG](https://arxiv.org/abs/1509.02971). The simulation is [Reacher](https://github.com/Unity-Technologies/ml-agents/blob/0.4.0/docs/Learning-Environment-Examples.md#reacher) from Unity ML-Agents.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/diagrams/one-memory.dark.svg">
  <img alt="The steps of 20 arms go to one replay buffer; the critic and the actor learn from 128 random steps, and the actor moves all arms" src="docs/diagrams/one-memory.svg" width="840">
</picture>

![Robot arms that follow their targets](https://user-images.githubusercontent.com/10624937/43851024-320ba930-9aff-11e8-8493-ee547c6af349.gif)

*Trained arms. The animation is from Udacity's [project page](https://github.com/udacity/deep-reinforcement-learning/tree/master/p2_continuous-control).*

## What is here

| File | Content |
| --- | --- |
| `ddpg_agent.py` | the agent: replay buffer, noise, the update of both networks |
| `model.py` | the actor and the critic, two hidden layers of 256 and 128 units each |
| `Continuous_Control.ipynb` | the training run and the test; `Continuous_Control.html` shows it without Jupyter |
| `checkpoint_actor.pth`, `checkpoint_critic.pth` | the weights after that run |
| [`report.md`](report.md) | algorithm, parameters, score plot, ideas for later |

## Ask the trained actor for actions

This part needs no Unity.

```sh
make setup
uv run python
```

```python
>>> import numpy as np
>>> from ddpg_agent import Agent
>>> agent = Agent(state_size=33, action_size=4, n_agents=20, random_seed=7)
>>> agent.load()
>>> agent.act(np.zeros((20, 33)), add_noise=False).shape
(20, 4)
```

An arm is described by 33 numbers: position, rotation and speeds. An action is 4 torques between −1 and 1.

## Train it again

1. Download the simulation with 20 arms:
   [Linux](https://s3-us-west-1.amazonaws.com/udacity-drlnd/P2/Reacher/Reacher_Linux.zip),
   [Linux without a screen](https://s3-us-west-1.amazonaws.com/udacity-drlnd/P2/Reacher/Reacher_Linux_NoVis.zip),
   [macOS](https://s3-us-west-1.amazonaws.com/udacity-drlnd/P2/Reacher/Reacher.app.zip),
   [Windows](https://s3-us-west-1.amazonaws.com/udacity-drlnd/P2/Reacher/Reacher_Windows_x86_64.zip).
2. Install the Python client `unityagents` 0.4. The original one needs Python 3.6. The copy in
   [drlnd-banana-navigation](https://github.com/slavadubrov/drlnd-banana-navigation/tree/master/python) is changed for
   Python 3.12 and newer. It is tested with a fake simulation only.
3. Set the path of the simulation in `Continuous_Control.ipynb` and run the notebook.

The run in the notebook used Python 3.6. The
[original instructions](https://github.com/slavadubrov/Udacity_Continuous_Control/blob/2c6c3c9c51ed940705c2af3e804386152cf0ebfb/README.md) and
[package versions](https://github.com/slavadubrov/Udacity_Continuous_Control/blob/2c6c3c9c51ed940705c2af3e804386152cf0ebfb/requirements.txt) are in the history.

## Development

`make check` runs Ruff, Pyrefly, Skylos and the tests on Python 3.14. The oldest supported version is 3.12. `make help`
lists every target.

License: [MIT](LICENSE).
