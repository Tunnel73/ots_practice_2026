import turtle


def perform_switch_case(state, t, turn):
    x = round(t.position()[0] / 5)
    y = round(t.position()[1] / 5)
    num_turns = 5

    if state == "INIT":
        state = "DOWN1"
        t.setheading(270)
        return state, turn

    if state == "DOWN1":
        t.forward(5)
        y = round(t.position()[1] / 5)

        if y <= -30:
            state = "RIGHT1"
            t.setheading(0)
            turn += 1
        return state, turn

    if state == "RIGHT1":
        t.forward(5)
        x = round(t.position()[0] / 5)

        if x >= 5:
            state = "UP1"
            t.setheading(90)
            turn += 1
        return state, turn

    if state == "UP1":
        t.forward(5)
        y = round(t.position()[1] / 5)

        if y >= 0:
            state = "RIGHT2"
            t.setheading(0)
            turn += 1
        return state, turn

    if state == "RIGHT2":
        t.forward(5)
        x = round(t.position()[0] / 5)

        if x >= 10:
            state = "DOWN2"
            t.setheading(270)
            turn += 1
        return state, turn

    if state == "DOWN2":
        t.forward(5)
        y = round(t.position()[1] / 5)

        if y <= -30:
            state = "RIGHT3"
            t.setheading(0)
            turn += 1
        return state, turn

    if state == "RIGHT3":
        t.forward(5)
        x = round(t.position()[0] / 5)

        if x >= 15:
            state = "UP2"
            t.setheading(90)
            turn += 1
        return state, turn

    if state == "UP2":
        t.forward(5)
        y = round(t.position()[1] / 5)

        if y >= 0:
            state = "RIGHT4"
            t.setheading(0)
            turn += 1
        return state, turn

    if state == "RIGHT4":
        t.forward(5)
        x = round(t.position()[0] / 5)

        if x >= 20:
            state = "DOWN3"
            t.setheading(270)
            turn += 1
        return state, turn

    if state == "DOWN3":
        t.forward(5)
        y = round(t.position()[1] / 5)

        if y <= -30:
            state = "RIGHT5"
            t.setheading(0)
            turn += 1
        return state, turn

    if state == "RIGHT5":
        t.forward(5)
        x = round(t.position()[0] / 5)

        if x >= 25:
            state = "UP3"
            t.setheading(90)
            turn += 1
        return state, turn

    if state == "UP3":
        t.forward(5)
        y = round(t.position()[1] / 5)

        if y >= 0:
            state = "RIGHT6"
            t.setheading(0)
            turn += 1
        return state, turn

    if state == "RIGHT6":
        t.forward(5)
        x = round(t.position()[0] / 5)

        if x >= 30:
            state = "DOWN4"
            t.setheading(270)
            turn += 1
        return state, turn

    if state == "DOWN4":
        t.forward(5)
        y = round(t.position()[1] / 5)

        if y <= -30:
            state = "RIGHT7"
            t.setheading(0)
            turn += 1
        return state, turn

    if state == "RIGHT7":
        t.forward(5)
        x = round(t.position()[0] / 5)

        if x >= 35:
            state = "UP4"
            t.setheading(90)
            turn += 1
        return state, turn

    if state == "UP4":
        t.forward(5)
        y = round(t.position()[1] / 5)

        if y >= 0:
            state = "RIGHT8"
            t.setheading(0)
            turn += 1
        return state, turn

    if state == "RIGHT8":
        t.forward(5)
        x = round(t.position()[0] / 5)

        if x >= 40:
            state = "DOWN5"
            t.setheading(270)
            turn += 1
        return state, turn

    if state == "DOWN5":
        t.forward(5)
        y = round(t.position()[1] / 5)

        if y <= -30:
            state = "STOP"
            t.setheading(0)
            turn += 1
        return state, turn

    return state, turn


def draw():
    start_state = "INIT"
    end_state = "STOP"
    curr_state = start_state

    turtle.setup(900, 500)

    t = turtle.Turtle()
    t.speed(0)

    
    t.penup()
    t.goto(0, 0)
    t.setheading(0)
    t.pendown()

    turn = 1

    while curr_state != end_state:
        curr_state, turn = perform_switch_case(curr_state, t, turn)

    turtle.done()


if __name__ == "__main__":
    draw()
