from kivy.app import App
from kivy.uix.widget import Widget
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.stacklayout import StackLayout 
from kivy.uix.checkbox import CheckBox
from kivy.uix.label import Label
from kivy.uix.screenmanager import Screen,ScreenManager,SlideTransition
from kivy.uix.button import Button
from kivy.uix.textinput import TextInput
from kivy.uix.behaviors.button import ButtonBehavior
from kivy.lang.builder import Builder
from kivy.graphics import Rectangle,Color
from kivy.properties import (NumericProperty, ReferenceListProperty, ObjectProperty, StringProperty)

class brick(Widget):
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
                       brick(
                             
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
           
    def counter_check(self):                            
            self.count+=1
            self.Score = str(self.count)
      
    

class GameOver(Screen):
    pass

class manager(ScreenManager):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        
        
        self.add_widget(MainScreen())
        self.add_widget(Play())
        self.add_widget(GameOver())
        self.transition = SlideTransition()


class Slider(App):
    def build(self):
        Builder.load_file("game.kv")  
        return manager()
            
       

if __name__ == '__main__':
    Slider().run()