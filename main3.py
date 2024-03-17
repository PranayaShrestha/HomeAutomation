from kivy.app import App
from kivy.uix.floatlayout import FloatLayout
from kivy.uix.image import Image
from kivy.uix.label import Label

# Initial image index and list
image_index = 0
image_list = ['1.png', '3.png', '5.png']  # Add paths to your image files
text_list = ['Text 1', 'Text 2', 'Text 3']  # Text corresponding to each image

def build_layout():
    # Create the layout
    layout = FloatLayout()

    # Create background image
    background_image = Image(source='bgimage.png', allow_stretch=True, keep_ratio=False)
    layout.add_widget(background_image)

    # Create initial circular image display
    circular_image = Image(source=image_list[image_index], size_hint=(None, None), size=(200, 200), pos_hint={'center_x': 0.5, 'center_y': 0.6})
    layout.add_widget(circular_image)

    # Create label to display text below the image
    image_label = Label(text=text_list[image_index], size_hint=(None, None), size=(200, 50), pos_hint={'center_x': 0.5, 'center_y': 0.3})
    layout.add_widget(image_label)

    circular_image.bind(on_touch_down=on_image_click)
    image_label.bind(on_touch_dowm= on_image_click)

    return layout

def on_image_click(instance, touch):
    global image_index  # Access the global variable
    if instance.collide_point(*touch.pos):
        # Increment image index and cycle through the image list
        image_index = (image_index + 1) % len(image_list)
        # Update circular image source
        instance.source = image_list[image_index]
        # Update label text
        instance.parent.children[2].text = text_list[image_index]

class CircularImageApp(App):
    def build(self):
        return build_layout()

if __name__ == '__main__':
    CircularImageApp().run()
