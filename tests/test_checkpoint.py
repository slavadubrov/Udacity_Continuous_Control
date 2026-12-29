import unittest

import numpy as np

from ddpg_agent import Agent


class CheckpointTests(unittest.TestCase):
    def test_saved_weights_load_and_give_actions_in_range(self):
        agent = Agent(state_size=33, action_size=4, n_agents=20, random_seed=7)
        agent.load()
        actions = agent.act(np.zeros((20, 33)), add_noise=False)
        self.assertEqual(actions.shape, (20, 4))
        self.assertLessEqual(abs(actions).max(), 1)
