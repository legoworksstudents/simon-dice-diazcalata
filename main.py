def on_button_pressed_a():
    PlanetX_AILens.camera_image()
    if PlanetX_AILens.color_check(PlanetX_AILens.ColorLs.GREEN):
        basic.show_string("verde")
        lista.append("verde")
    if PlanetX_AILens.color_check(PlanetX_AILens.ColorLs.BLACK):
        lista.append("negro")
    if PlanetX_AILens.color_check(PlanetX_AILens.ColorLs.BLUE):
        lista.append("azul")
    if PlanetX_AILens.color_check(PlanetX_AILens.ColorLs.RED):
        lista.append("rojo")
    if PlanetX_AILens.color_check(PlanetX_AILens.ColorLs.WHITE):
        lista.append("blanco")
    if PlanetX_AILens.color_check(PlanetX_AILens.ColorLs.YELLOW):
        lista.append("amarillo")
input.on_button_pressed(Button.A, on_button_pressed_a)

def on_button_pressed_ab():
    global lista
    lista = []
input.on_button_pressed(Button.AB, on_button_pressed_ab)

def on_button_pressed_b():
    for valor in lista:
        if valor == "verde":
            nezhaV2.combo_move(60,
                nezhaV2.VerticallDirection.UP,
                50,
                nezhaV2.DistanceAndAngleUnit.CM)
            nezhaV2.combo_move(60,
                nezhaV2.VerticallDirection.DOWN,
                50,
                nezhaV2.DistanceAndAngleUnit.CM)
            nezhaV2.move(nezhaV2.MotorPostion.M1,
                50,
                nezhaV2.MovementDirection.CW,
                0,
                nezhaV2.SportsMode.DEGREE)
        if valor == "negro":
            nezhaV2.move_to_abs_angle(nezhaV2.MotorPostion.M1, nezhaV2.ServoMotionMode.CW, 359)
            nezhaV2.combo_move(60,
                nezhaV2.VerticallDirection.UP,
                65,
                nezhaV2.DistanceAndAngleUnit.CM)
            nezhaV2.combo_move(60,
                nezhaV2.VerticallDirection.DOWN,
                65,
                nezhaV2.DistanceAndAngleUnit.CM)
        if valor == "azul":
            nezhaV2.move(nezhaV2.MotorPostion.M1,
                50,
                nezhaV2.MovementDirection.CW,
                500,
                nezhaV2.SportsMode.DEGREE)
            nezhaV2.combo_move(60,
                nezhaV2.VerticallDirection.UP,
                60,
                nezhaV2.DistanceAndAngleUnit.CM)
            nezhaV2.combo_move(60,
                nezhaV2.VerticallDirection.DOWN,
                60,
                nezhaV2.DistanceAndAngleUnit.CM)
        if valor == "rojo":
            nezhaV2.move_to_abs_angle(nezhaV2.MotorPostion.M1, nezhaV2.ServoMotionMode.CW, 112)
            nezhaV2.combo_move(60,
                nezhaV2.VerticallDirection.UP,
                65,
                nezhaV2.DistanceAndAngleUnit.CM)
        if valor == "blanco":
            nezhaV2.move_to_abs_angle(nezhaV2.MotorPostion.M1, nezhaV2.ServoMotionMode.CCW, 90)
            nezhaV2.combo_move(60,
                nezhaV2.VerticallDirection.UP,
                65,
                nezhaV2.DistanceAndAngleUnit.CM)
            nezhaV2.combo_move(100,
                nezhaV2.VerticallDirection.DOWN,
                65,
                nezhaV2.DistanceAndAngleUnit.CM)
            nezhaV2.move_to_abs_angle(nezhaV2.MotorPostion.M1, nezhaV2.ServoMotionMode.CCW, 32)
        if valor == "amarillo":
            nezhaV2.combo_move(100,
                nezhaV2.VerticallDirection.DOWN,
                65,
                nezhaV2.DistanceAndAngleUnit.CM)
            nezhaV2.move(nezhaV2.MotorPostion.M1,
                50,
                nezhaV2.MovementDirection.CW,
                0,
                nezhaV2.SportsMode.DEGREE)
input.on_button_pressed(Button.B, on_button_pressed_b)

lista: List[str] = []
PlanetX_AILens.init_module()
PlanetX_AILens.switchfunc(PlanetX_AILens.FuncList.COLOR)
nezhaV2.set_combo_motor(nezhaV2.MotorPostion.M1, nezhaV2.MotorPostion.M2)
nezhaV2.set_wheel_perimeter(17.6, nezhaV2.Uint.CM)
lista = []