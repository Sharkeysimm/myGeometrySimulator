from ursina import *

app = Ursina()

ball = Entity(
    model = 'sphere',
    color = color.red,
    scale = 2,
    position = (4, 0, 0)
)

def spawn_cube():
    cube = Entity(
        model='cube',
        color=color.azure,
        scale=2
    )

Button(
    text='Spawn Cube', 
    parent=camera.ui, 
    model=Default, 
    radius=0.1, 
    origin=(3.5, -8),
    text_origin=(0, 0), 
    text_size=1, 
    text_color=Default, 
    color=Default, 
    collider='box', 
    highlight_scale=1, 
    scale=(0.20, 0.05),
    disabled=False,
    on_click=spawn_cube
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
