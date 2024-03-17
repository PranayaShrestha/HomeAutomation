from kivy.app import App
from kivy.uix.floatlayout import FloatLayout
from kivy.uix.image import Image
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.uix.dropdown import DropDown
from win10toast import ToastNotifier
import paho.mqtt.client as mqtt


class MQTTKivyApp(App):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)

        # Define MQTT broker settings
        self.MQTT_BROKER = "192.168.1.111"
        self.MQTT_PORT = 1883
        self.MQTT_TOPIC = "eqd"

        # Initialize MQTT client
        self.mqtt_client = mqtt.Client()
        self.mqtt_client.on_connect = self.on_connect
        self.mqtt_client.on_message = self.on_message

        # Connect to MQTT broker
        self.mqtt_client.connect(self.MQTT_BROKER, self.MQTT_PORT, 60)
        self.mqtt_client.loop_start()

    def build(self):
        # Create a label for displaying MQTT messages
        self.label = Label(text="Waiting for MQTT messages...")
        return self.label

    def on_connect(self, client, userdata, flags, rc):
        print("Connected to MQTT broker with result code " + str(rc))
        self.mqtt_client.subscribe(self.MQTT_TOPIC)

    def on_message(self, client, userdata, msg):
        print("Received message: " + msg.payload.decode())
        # Handle received message here, e.g., update UI

class MainScreen(FloatLayout):
    def __init__(self, **kwargs):
        super(MainScreen, self).__init__(**kwargs)

        # Create background image
        background_image = Image(source='bgimage.png', size_hint=(None, None), size=(1000, 1000),
                                 pos_hint={'center_x': 0.5, 'center_y': 0.5})
        self.add_widget(background_image)

        # Create logo image
        logo_image = Image(source='logo2.png', size_hint=(None, None), size=(100, 100), pos_hint={'right': 1, 'top': 1})
        self.add_widget(logo_image)

        # Create initial circular image display
        self.circular_image = Image(source='1.png', size_hint=(None, None), size=(200, 200), pos_hint={'center_x': 0.5, 'center_y': 0.6})
        self.add_widget(self.circular_image)

        # Create label to display text below the image
        self.image_label = Label(text='LPG Regulator Status', size_hint=(None, None), size=(200, 50), pos_hint={'center_x': 0.5, 'center_y': 0.3},
                                 font_size=20, font_name='Verdana', color=(0, 0, 0, 1))  # Set font color to red
        self.add_widget(self.image_label)

        self.circular_image.bind(on_touch_down=self.on_image_click)

        # Create button for dropdown menu
        dropdown_button = Button(text='Options', size_hint=(None, None), size=(100, 50), pos_hint={'left': 1, 'top': 1})
        dropdown_button.bind(on_release=self.show_dropdown)
        self.add_widget(dropdown_button)

        # Create dropdown menu
        self.dropdown = DropDown()
        options = ['Your Profile', 'Your Home Details', 'Settings', 'Get Help', 'Log Out']
        for option in options:
            btn = Button(text=option, size_hint_y=None, height=50)
            btn.bind(on_release=lambda btn: self.dropdown.select(btn.text))
            self.dropdown.add_widget(btn)


    def show_dropdown(self, instance):
        self.dropdown.open(instance)

    def on_image_click(self, instance, touch):
        if instance.collide_point(*touch.pos):
            # Example logic: Change image source and text
            if instance.source == '1.png':
                self.circular_image.source = '3.png'
                self.image_label.text = 'Water Tap Status'
            elif instance.source == '3.png':
                self.circular_image.source = '5.png'
                self.image_label.text = 'Humidity'
            else:
                self.circular_image.source = '1.png'
                self.image_label.text = 'LPG Regulator Status'

    def update_sensor_data(self, dt):
        # Read sensor data (replace this with your sensor reading code)
        sensor_value = self.read_sensor_data()

        # Update UI based on sensor data
        if sensor_value > 50:
            self.label.text = "Sensor value is high"
            # Perform additional actions here if needed
        else:
            self.label.text = "Sensor value is low"
            # Perform additional actions here if needed

    def read_sensor_data(self):
        # Read sensor data from serial port (replace this with your sensor reading code)
        # Example: return a random value for demonstration purposes
        import random
        return random.randint(0, 100)


class ImageApp(App):
    def build(self):
        main_screen = MainScreen()
        return main_screen

class NotificationApp(App):
    def __init__(self, **kwargs):
        super().__init__()
        self.notification_enabled = None

    def build(self):
        # Create a button that triggers the notification
        button = Button(text="Send Notification", on_press=self.send_notification)
        return button

    def send_notification(self, instance):
        if self.notification_enabled:
            # Create a ToastNotifier object
            toaster = ToastNotifier()

            # Display a notification
            toaster.show_toast("Notification Title", "Notification Message", duration=10)
        else:
            print("Notifications are disabled.")


if __name__ == '__main__':
    ImageApp().run()
    NotificationApp().run()
