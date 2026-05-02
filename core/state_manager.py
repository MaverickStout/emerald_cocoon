from collections import deque
import base_state as bs

class GameStateManager():
    def __init__(self):
        self._stack = deque()

    def push(self, state):
        self._stack.append(state)
        state.on_enter()

    def pop(self):
        if self._stack:
            top_element = self._stack[-1]
            top_element.on_exit()
            self._stack.pop()
            if self._stack:
                self._stack[-1].on_resume()
    
    def switch(self, state):
        if self._stack:
            self._stack[-1].on_exit()
            self._stack.pop()

        self._stack.append(state)
        state.on_enter()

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