from kivy.app import App
from kivy.uix.widget import Widget
from kivy.uix.stacklayout import StackLayout 
from kivy.uix.screenmanager import Screen,ScreenManager,SlideTransition
from kivy.lang.builder import Builder
from kivy.graphics import Rectangle,Color
from kivy.properties import (NumericProperty, ReferenceListProperty, ObjectProperty, StringProperty)
from kivy.vector import Vector
class Paddle(Widget):
     def bounce_ball(self,ball):
          if self.collide_widget(ball):
               vx,vy = ball.velocity
               offset = (ball.center_y-self.center_y)/(self.height/2)
               bounced = Vector(-1 * vx,vy)
               vel = bounced*1.1
               ball.velocity = vel.x,vel.y+offset
     
     

class Ball(Widget):
    velocity_x = NumericProperty(0)
    velocity_y = NumericProperty(0)
    velocity = ReferenceListProperty(velocity_x,velocity_y)

    def move(self):
         self.pos = Vector(*self.velocity)+self.pos

class Brick(Widget):
    def __init__(self,color = (1,0.4,0.2,1), **kwargs):
             super().__init__(**kwargs)       
                
             with self.canvas:
                  Color(*color)
                  self.rect = Rectangle(pos=self.pos,size=self.size)
             self.bind(pos=self.update_pos,size=self.update_pos)  
    def update_pos(self,*args):
        self.rect.pos = self.pos
        self.rect.size = self.size

    

class wall(StackLayout):
    def __init__(self, **kwargs):
         super().__init__(**kwargs)
         #stacks = StackLayout()
         self.spacing = 10
         self.padding = 10
         for i in range(0,55):
                 self.add_widget(
                       Brick(
                             
                             size_hint=(None, None),
                             size=(60,30)
                             )
                 )
             
   
class MainScreen(Screen):
    pass

class Play(Screen):
    Score = StringProperty("1")
    count = 1 
    def __init__(self, **kw):
        super().__init__(**kw)
        self.add_widget(wall())
        self.add_widget(Ball())
        self.add_widget(Paddle())
    def counter_check(self):                            
            self.count+=1
            self.Score = str(self.count)
      
    

class GameOver(Screen):
    pass

class Manager(ScreenManager):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        
        
        self.add_widget(MainScreen())
        self.add_widget(Play())
        self.add_widget(GameOver())
        self.transition = SlideTransition()


class Slider(App):
    def build(self):
        Builder.load_file("game.kv")  
        return Manager()
            
       

if __name__ == '__main__':
    Slider().run()