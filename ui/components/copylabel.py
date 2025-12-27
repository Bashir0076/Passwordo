from kivymd.uix.label import MDLabel
from kivymd.toast import toast


from kivy.properties import StringProperty
from kivy.core.clipboard import Clipboard
from kivy.clock import Clock
from kivy.uix.behaviors import ButtonBehavior




class CopyableLabel(ButtonBehavior, MDLabel):
    text_to_copy = StringProperty("")
    long_press_duration = 1  # seconds

    def __init__(self, text_to_copy="", **kwargs):
        super().__init__(**kwargs)
        self._long_press_event = None
        self._is_touching = False
        self.text_to_copy = text_to_copy if text_to_copy else self.text
    
    def on_touch_down(self, touch):
        self._is_touching = True
        if self.collide_point(*touch.pos):
            self._long_press_event = Clock.schedule_once(
                self._do_long_press, self.long_press_duration
            )
        return super().on_touch_down(touch)

    def on_touch_up(self, touch):
        self._is_touching = False
        self._long_press_event = None
        return super().on_touch_up(touch)

    def _do_long_press(self, dt):
        if self._is_touching: 
            Clipboard.copy(self.text_to_copy or self.text)
            toast("Copied", duration=1.0)
