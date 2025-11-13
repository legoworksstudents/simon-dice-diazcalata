input.onButtonPressed(Button.A, function () {
    PlanetX_AILens.cameraImage()
    if (PlanetX_AILens.colorCheck(PlanetX_AILens.ColorLs.green)) {
        basic.showString("verde")
        lista.push("verde")
    }
    if (PlanetX_AILens.colorCheck(PlanetX_AILens.ColorLs.black)) {
        lista.push("negro")
    }
    if (PlanetX_AILens.colorCheck(PlanetX_AILens.ColorLs.blue)) {
        lista.push("azul")
    }
    if (PlanetX_AILens.colorCheck(PlanetX_AILens.ColorLs.red)) {
        lista.push("rojo")
    }
    if (PlanetX_AILens.colorCheck(PlanetX_AILens.ColorLs.white)) {
        lista.push("blanco")
    }
    if (PlanetX_AILens.colorCheck(PlanetX_AILens.ColorLs.yellow)) {
        lista.push("amarillo")
    }
})
input.onButtonPressed(Button.AB, function () {
    lista = []
})
input.onButtonPressed(Button.B, function () {
    for (let valor of lista) {
        if (valor == "verde") {
            nezhaV2.comboMove(60, nezhaV2.VerticallDirection.Up, 50, nezhaV2.DistanceAndAngleUnit.cm)
            nezhaV2.comboMove(60, nezhaV2.VerticallDirection.Down, 50, nezhaV2.DistanceAndAngleUnit.cm)
            nezhaV2.move(nezhaV2.MotorPostion.M1, 50, nezhaV2.MovementDirection.CW, 0, nezhaV2.SportsMode.Degree)
        }
        if (valor == "negro") {
            nezhaV2.moveToAbsAngle(nezhaV2.MotorPostion.M1, nezhaV2.ServoMotionMode.CW, 500)
            nezhaV2.comboMove(60, nezhaV2.VerticallDirection.Up, 65, nezhaV2.DistanceAndAngleUnit.cm)
            nezhaV2.moveToAbsAngle(nezhaV2.MotorPostion.M1, nezhaV2.ServoMotionMode.CW, 500)
            nezhaV2.comboMove(60, nezhaV2.VerticallDirection.Down, 65, nezhaV2.DistanceAndAngleUnit.cm)
        }
        if (valor == "azul") {
            nezhaV2.move(nezhaV2.MotorPostion.M1, 50, nezhaV2.MovementDirection.CW, 500, nezhaV2.SportsMode.Degree)
            nezhaV2.comboMove(60, nezhaV2.VerticallDirection.Up, 60, nezhaV2.DistanceAndAngleUnit.cm)
            nezhaV2.comboMove(60, nezhaV2.VerticallDirection.Down, 60, nezhaV2.DistanceAndAngleUnit.cm)
        }
        if (valor == "rojo") {
            nezhaV2.moveToAbsAngle(nezhaV2.MotorPostion.M1, nezhaV2.ServoMotionMode.CW, 112)
            nezhaV2.comboMove(60, nezhaV2.VerticallDirection.Up, 65, nezhaV2.DistanceAndAngleUnit.cm)
        }
        if (valor == "blanco") {
            nezhaV2.moveToAbsAngle(nezhaV2.MotorPostion.M1, nezhaV2.ServoMotionMode.CCW, 90)
            nezhaV2.comboMove(60, nezhaV2.VerticallDirection.Up, 65, nezhaV2.DistanceAndAngleUnit.cm)
            nezhaV2.comboMove(100, nezhaV2.VerticallDirection.Down, 65, nezhaV2.DistanceAndAngleUnit.cm)
            nezhaV2.moveToAbsAngle(nezhaV2.MotorPostion.M1, nezhaV2.ServoMotionMode.CCW, 32)
        }
        if (valor == "amarillo") {
            nezhaV2.comboMove(100, nezhaV2.VerticallDirection.Down, 65, nezhaV2.DistanceAndAngleUnit.cm)
            nezhaV2.move(nezhaV2.MotorPostion.M1, 50, nezhaV2.MovementDirection.CW, 0, nezhaV2.SportsMode.Degree)
        }
    }
})
let lista: string[] = []
PlanetX_AILens.initModule()
PlanetX_AILens.switchfunc(PlanetX_AILens.FuncList.Color)
nezhaV2.setComboMotor(nezhaV2.MotorPostion.M1, nezhaV2.MotorPostion.M2)
nezhaV2.setWheelPerimeter(17.6, nezhaV2.Uint.cm)
lista = []
