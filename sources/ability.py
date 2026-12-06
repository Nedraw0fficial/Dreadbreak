#Projet : Dreadbreak
#Auteurs : Louison GOULARD, Timothé CORMIER

from settings import UNIT


class Ability:
    name = ""
    max_level = 10
    progress_event = None

    def __init__(self):
        self.level = 1
        self.cooldown_timer = 0.0
        self.progress = 0
        self.active = False

    def cooldown(self):
        raise NotImplementedError

    def progress_needed(self):
        raise NotImplementedError

    def can_use(self):
        return self.cooldown_timer <= 0

    def activate(self, player):
        raise NotImplementedError

    def use(self, player):
        if not self.can_use():
            return False
        self.cooldown_timer = self.cooldown()
        self.activate(player)
        return True

    def update(self, dt):
        self.cooldown_timer = max(0.0, self.cooldown_timer - dt)

    def update_active(self, player, dt):
        pass

    def notify(self, event_name):
        if event_name != self.progress_event:
            return
        if self.level >= self.max_level:
            return
        self.progress += 1
        if self.progress >= self.progress_needed():
            self.level += 1
            self.progress = 0


class Dash(Ability):
    name = "Dash"
    progress_event = "dodge"
    duration = 0.12

    def __init__(self):
        super().__init__()
        self.active_timer = 0.0
        self.dash_direction = None

    def distance(self):
        return 1.0 + 0.15 * (self.level - 1)

    def cooldown(self):
        return 2.0

    def progress_needed(self):
        return 10 + 2 * (self.level - 1)

    def activate(self, player):
        self.active = True
        self.active_timer = self.duration
        self.dash_direction = player.facing.copy()

    def update_active(self, player, dt):
        if not self.active:
            return
        step_dt = min(dt, self.active_timer)
        speed = self.distance() * UNIT / self.duration
        player.apply_movement(self.dash_direction, step_dt, speed=speed)
        self.active_timer = max(0.0, self.active_timer - dt)
        if self.active_timer <= 0.0:
            self.active = False
