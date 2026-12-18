
import random
from kivy.app import App
from kivy.uix.widget import Widget
from kivy.graphics import Color, Rectangle, Ellipse
from kivy.clock import Clock
from kivy.core.window import Window
from kivy.uix.label import Label

class ShootingGame(Widget):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.player_x = 0
        self.target_x = 100
        self.target_y = 500
        self.bullets = []
        self.score = 0

        self.score_label = Label(
            text="Score: 0",
            pos=(10, Window.height - 60),
            size_hint=(None, None)
        )
        self.add_widget(self.score_label)

        Clock.schedule_interval(self.update, 1/60)

    def on_size(self, *args):
        self.player_x = self.width / 2

    def on_touch_down(self, touch):
        self.player_x = touch.x
        self.bullets.append([self.player_x, 100])
        return True

    def on_touch_move(self, touch):
        self.player_x = touch.x
        return True

    def update(self, dt):
        self.target_y -= 3

        if self.target_y < 0:
            self.target_y = self.height
            self.target_x = random.randint(30, int(self.width - 70))

        for bullet in self.bullets[:]:
            bullet[1] += 10

            if bullet[1] > self.height:
                self.bullets.remove(bullet)

            elif (abs(bullet[0] - self.target_x) < 25
                  and abs(bullet[1] - self.target_y) < 30):
                self.bullets.remove(bullet)
                self.score += 1
                self.target_y = self.height
                self.target_x = random.randint(30, int(self.width - 70))

        self.score_label.text = "Score: " + str(self.score)
        self.score_label.pos = (10, self.height - 60)

        self.canvas.clear()

        with self.canvas:
            Color(0.02, 0.02, 0.12)
            Rectangle(pos=(0, 0), size=self.size)

            Color(0.15, 0.5, 1)
            Rectangle(
                pos=(self.player_x - 25, 40),
                size=(50, 50)
            )

            Color(1, 0.15, 0.15)
            Ellipse(
                pos=(self.target_x, self.target_y),
                size=(40, 40)
            )

            Color(1, 1, 1)
            for bullet in self.bullets:
                Rectangle(
                    pos=(bullet[0] - 4, bullet[1]),
                    size=(8, 20)
                )

class GameApp(App):
    def build(self):
        return ShootingGame()

GameApp().run()
