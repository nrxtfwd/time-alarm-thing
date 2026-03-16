from enum import Enum
import random
import time
import asyncio
import threading

CORRECT_PIN = 7145
TIME_DELAY = 10

class State(Enum):
    INACTIVE = 1,
    ACTIVE = 2,
    RING = 3,
    ALERT = 4

state = State.INACTIVE

async def enter_pin(event = ''):
    global state
    pin = ''
    text = "Enter correct PIN "
    if event:
        text += 'or ' + event + ' '
    while (not pin.isdigit() or int(pin) != CORRECT_PIN) and pin != event:
        pin = input(text)
    if pin == event:
        print(event)
        return 
    else:
        print("Correct PIN Entered")
        state = State.INACTIVE
        return True

async def update_state():
    global state
    print("Current State: %s" % state)
    print("-------------")
    if state == State.INACTIVE:
        last_input = ''
        while last_input != 'BUTTON':
            last_input = input("Press BUTTON")
        state = State.ACTIVE
        print("Button Pressed")
    elif state == State.ACTIVE:
       result = await enter_pin('Sensor Activated')
       if not result:
           state = State.ALERT
    elif state == State.ALERT:
        result = await enter_pin()
        if not result:
            state = State.RING
            print("RING")
    elif state == State.RING:
        result = await enter_pin('Press BUTTON')
        if not result:
            state = State.RING
    await update_state()

asyncio.run(update_state())
