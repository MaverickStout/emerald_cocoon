from collections import deque

class GameStateManager():
    def __init__(self):
        self._stack = deque()

    def push(self, state):
        self._stack.append(state)

    def pop(self):
        if not self._stack:
            return None
        return self._stack.pop()
    
    def switch(self, state):
        if not self._stack:
            self.push(state)
        else:
            self._stack.pop()
            self._stack.append(state)

    def handle_event(self, event):
        if self._stack:
            top_element = self._stack[-1]
            return top_element.handle_event(event)

    def update(self, dt):
        if self._stack:
            top_element = self._stack[-1]
            top_element.update(dt)

    def draw(self, screen):
        if self._stack:
            top_element = self._stack[-1]
            top_element.draw(screen)