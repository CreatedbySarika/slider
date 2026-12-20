from kivy.app import App

from kivy.uix.widget import Widget
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.checkbox import CheckBox
from kivy.uix.label import Label
from kivy.uix.screenmanager import Screen,ScreenManager
from kivy.uix.button import Button
from kivy.uix.textinput import TextInput
from kivy.uix.behaviors.button import ButtonBehavior

class MainScreen(Screen):

    def __init__(self, **kw):
        super().__init__(**kw)
        bl = BoxLayout(minimum_height='10',orientation ='vertical')
       #bl.orientation(vertical)
        bl.spacing=10
        bl.padding=200
        
        playB = Button(text="Play")
        QuitB = ButtonBehavior(text="Quit")
        QuitB.on_press(Play)        
        bl.add_widget(playB)
        bl.add_widget(QuitB)
        self.add_widget(bl)       

class Play(Screen):
    def __init__(self, **kw):
        super().__init__(**kw)
        blp = BoxLayout()
        l = Label(text='this is the play area')

        blp.add_widget(l)
        self.add_widget(blp)

class Slider(App):
    def build(self):
        box = BoxLayout()
        
        sm = ScreenManager()
        #sm.add_widget(MainScreen(name="menu"))
        sm.add_widget(Play(name="Play"))

        #sm.add_widget(box)
        

        return sm

if __name__ == '__main__':
    Slider().run()