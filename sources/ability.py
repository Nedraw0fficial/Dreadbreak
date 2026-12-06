#Projet : Dreadbreak
#Auteurs : Louison GOULARD, Timothé CORMIER

class Ability:
    name = ""
    max_level = 10
    progress_event = None

    def __init__(self):
        self.level = 1
        self.cooldown_timer = 0.0
        self.progress = 0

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

    def notify(self, event_name):
        if event_name != self.progress_event:
            return
        if self.level >= self.max_level:
            return
        self.progress += 1
        if self.progress >= self.progress_needed():
            self.level += 1
            self.progress = 0