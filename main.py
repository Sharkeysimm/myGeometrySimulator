from ursina import *

app = Ursina()

ball = Entity(
    model = 'sphere',
    color = color.red,
    scale = 2,
    position = (4, 0, 0)
)

Cube.eternal = False

def spawn_cube():
    global cube
    cube = Entity(
        model='cube',
        color=color.azure,
        scale=2
    )

def delete_cube():
    global cube
    destroy(cube)

button_dict = {
    'Spawn Cube': spawn_cube,
    'Delete Cube': delete_cube,
}

ButtonList(
    button_dict=button_dict, 
    button_height=3, 
    width=0.5, 
    popup=False, 
    color=Button.default_color, 
    highlight_color=color.white33, 
    selected_color=color.azure, 
    font=Text.default_font, 
    clear_selected_on_enable=True
    )

EditorCamera(
    rotation_speed=200, 
    pan_speed=Vec2(5, 5), 
    move_speed=10, 
    zoom_speed=1.25, 
    zoom_smoothing=8, 
    ignore_scroll_on_ui=True, 
    rotation_smoothing=0, 
    rotate_key='right mouse', 
    rotate_around_mouse_hit=False
)

app.run()
