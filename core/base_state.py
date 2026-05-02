class BaseState:
    def handle_event(self, event):
        pass
    def update(self, dt):
        pass
    def draw(self, screen):
        pass
    def on_enter(self): # called when pushed
        pass
    def on_exit(self): # called when popped
        pass
    def on_resume(self): # called when state below becomes active again
        pass