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
class Slider(App):
    def build(self): 
        #since the name of the app and kv file are not same builer should be added   
        Builder.load_file("game.kv")  
        
        sm = ScreenManager()
        sm.add_widget(MainScreen())
        sm.add_widget(Play())
        sm.transition = SlideTransition()

        
        return sm

if __name__ == '__main__':
    Slider().run()