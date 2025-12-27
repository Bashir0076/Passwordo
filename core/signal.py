#TODO: ducument and explain this with comments


class Signal:
        """Useful when you want multiple callbacks for a single action"""
        def __init__(self):
                self.callbacks = []
        def emit(self, *args):
                for c in self.callbacks:
                        c(*args)
        def connect_to(self, *callbacks):
                for c in callbacks:
                        if not self.is_connected_to(c):
                                self.callbacks.append(c)                                
                        else:
                                raise BaseException(f"Signal is already connected to callback!!")
        def disconnect_from(self, *callbacks):
                for c in callbacks:
                        if self.is_connected_to(c):
                                self.callbacks.remove(c)
                        else:
                                raise BaseException(f"Signal is already disconnected from callback!!")
        def is_connected_to(self, callback):
                return bool(self.callbacks.count(callback))


