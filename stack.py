class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class Stack:
    def __init__(self):
        self.top = None
        self._size = 0

    def is_empty(self):
        return self.top is None

    def push(self, value):
        new_node = Node(value)
        new_node.next = self.top
        self.top = new_node
        self._size += 1

    def pop(self):
        if self.is_empty():
            return None
        popped_value = self.top.data
        self.top = self.top.next
        self._size -= 1
        return popped_value

    def peek(self):
        if self.is_empty():
            return None
        return self.top.data

    def clear(self):
        self.top = None
        self._size = 0

    def size(self):
        return self._size
```[span_20](start_span)[span_20](end_span)[span_21](start_span)[span_21](end_span)

#### `dibujo.py`
```python
import tkinter as tk
from stack import Stack


class AplicacionDibujo:
    def __init__(self, window):
        self.window = window
        self.window.title("Dibujo con stacks")

        self.canvas = tk.Canvas(
            window, width=700, height=450, bg="white"
        )
        self.canvas.pack(padx=10, pady=10)

        self.current_color = "black"
        self.current_stroke = []
        self.previous_x = None
        self.previous_y = None
        self.history = Stack()

        self.canvas.bind("<ButtonPress-1>", self.start_stroke)
        self.canvas.bind("<B1-Motion>", self.draw_stroke)
        self.canvas.bind("<ButtonRelease-1>", self.end_stroke)

        self.toolbar = tk.Frame(window)
        self.toolbar.pack(pady=5)

        tk.Button(
            self.toolbar, text="Deshacer", command=self.undo
        ).pack(side=tk.LEFT, padx=4)

        for color, name in [
            ("black", "Negro"),
            ("blue", "Azul"),
            ("red", "Rojo"),
        ]:
            tk.Button(
                self.toolbar,
                text=name,
                command=lambda color=color: self.change_color(color),
            ).pack(side=tk.LEFT, padx=4)

        tk.Button(
            self.toolbar, text="Limpiar", command=self.clear_canvas
        ).pack(side=tk.LEFT, padx=4)

    def start_stroke(self, event):
        self.current_stroke = []
        self.previous_x = event.x
        self.previous_y = event.y

        radius = 3
        dot = self.canvas.create_oval(
            event.x - radius,
            event.y - radius,
            event.x + radius,
            event.y + radius,
            fill=self.current_color,
            outline=self.current_color,
        )
        self.current_stroke.append(dot)

    def draw_stroke(self, event):
        if self.previous_x is None or self.previous_y is None:
            return

        segment = self.canvas.create_line(
            self.previous_x,
            self.previous_y,
            event.x,
            event.y,
            fill=self.current_color,
            width=6,
            capstyle=tk.ROUND,
        )
        self.current_stroke.append(segment)
        self.previous_x = event.x
        self.previous_y = event.y

    def end_stroke(self, event):
        if self.current_stroke:
            self.history.push(self.current_stroke)
        self.current_stroke = []
        self.previous_x = None
        self.previous_y = None

    def undo(self):
        if self.history.is_empty():
            return
        last_stroke = self.history.pop()
        for item in last_stroke:
            self.canvas.delete(item)

    def change_color(self, color):
        self.current_color = color

    def clear_canvas(self):
        self.canvas.delete("all")
        self.history.clear()
        self.current_stroke = []
        self.previous_x = None
        self.previous_y = None


if __name__ == "__main__":
    window = tk.Tk()
    app = AplicacionDibujo(window)
    window.mainloop()
```[span_22](start_span)[span_22](end_span)[span_23](start_span)[span_23](end_span)[span_24](start_span)[span_24](end_span)[span_25](start_span)[span_25](end_span)

¿Quieres que también agregue el **reto opcional** (controles para cambiar el grosor del trazo) o las respuestas a las preguntas de análisis del final del documento?