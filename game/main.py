from kivy.app import App
from kivy.uix.widget import Widget
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.checkbox import CheckBox
from kivy.uix.label import Label
from kivy.uix.screenmanager import Screen,ScreenManager,SlideTransition
from kivy.uix.button import Button
from kivy.uix.textinput import TextInput
from kivy.uix.behaviors.button import ButtonBehavior
from kivy.lang.builder import Builder


class MainScreen(Screen):
    pass

class Play(Screen):
    pass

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