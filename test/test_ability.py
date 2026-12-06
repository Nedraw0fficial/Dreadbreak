#Projet : Dreadbreak
#Auteurs : Louison GOULARD, Timothé CORMIER

import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "sources"))

import pygame
from ability import Ability, Dash


class DummyAbility(Ability):
    name = "Dummy"
    progress_event = "kill"

    def __init__(self):
        super().__init__()
        self.activations = 0

    def cooldown(self):
        return 1.0

    def progress_needed(self):
        return 3

    def activate(self, player):
        self.activations += 1


class FakePlayer:
    def __init__(self, facing):
        self.facing = pygame.Vector2(facing)


class TestAbility(unittest.TestCase):
    def test_progress_and_level_up(self):
        ab = DummyAbility()
        self.assertEqual(ab.level, 1)
        self.assertEqual(ab.progress, 0)

        ab.notify("kill")
        ab.notify("kill")
        self.assertEqual(ab.level, 1)
        self.assertEqual(ab.progress, 2)

        ab.notify("kill")
        self.assertEqual(ab.level, 2)
        self.assertEqual(ab.progress, 0)

    def test_ignores_other_events(self):
        ab = DummyAbility()
        ab.notify("dodge")
        self.assertEqual(ab.level, 1)
        self.assertEqual(ab.progress, 0)

    def test_use_and_cooldown(self):
        ab = DummyAbility()
        self.assertTrue(ab.can_use())
        self.assertTrue(ab.use(None))
        self.assertEqual(ab.activations, 1)
        self.assertFalse(ab.can_use())
        self.assertFalse(ab.use(None))
        self.assertEqual(ab.activations, 1)

        ab.update(0.4)
        self.assertFalse(ab.can_use())
        ab.update(0.6)
        self.assertTrue(ab.can_use())
        self.assertTrue(ab.use(None))
        self.assertEqual(ab.activations, 2)

    def test_max_level_cap(self):
        ab = DummyAbility()
        for _ in range(100):
            ab.notify("kill")
        self.assertEqual(ab.level, ab.max_level)
        self.assertEqual(ab.level, 10)
        self.assertEqual(ab.progress, 0)


class TestDash(unittest.TestCase):
    def test_distance_levels_1_and_10(self):
        dash = Dash()
        dash.level = 1
        self.assertAlmostEqual(dash.distance(), 1.0)

        dash.level = 10
        self.assertAlmostEqual(dash.distance(), 2.35)

    def test_progress_needed_levels_1_and_9_and_total(self):
        dash = Dash()
        dash.level = 1
        self.assertEqual(dash.progress_needed(), 10)

        dash.level = 9
        self.assertEqual(dash.progress_needed(), 26)

        total = 0
        for lvl in range(1, 10):
            dash.level = lvl
            total += dash.progress_needed()
        self.assertEqual(total, 162)

    def test_activate_copies_facing_vector(self):
        player = FakePlayer((1, 0))
        dash = Dash()
        dash.activate(player)

        player.facing.x = 0
        player.facing.y = -1

        self.assertEqual(dash.dash_direction, pygame.Vector2(1, 0))


if __name__ == "__main__":
    unittest.main()