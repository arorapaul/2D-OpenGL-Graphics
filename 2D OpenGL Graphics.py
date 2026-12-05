#TASK 1
from OpenGL.GL import *
from OpenGL.GLUT import *
from OpenGL.GLU import *

import random

rain_dx =0.0

bg_color = [0.0,0.5,0.8]
transition_color = [0.0,0.5,0.8]
transition_speed = 0.01

droplets = []
for i in range(70):
    x = random.randint(800, 1250)
    y = random.randint(800, 1000)
    droplets.append([x, y])

def draw_rectangles(x1,y1,x2,y2,r,b,g):
    glColor3f(r,g,b)
    glBegin(GL_TRIANGLES)

    glVertex2f(x1,y1)
    glVertex2f(x2,y1)
    glVertex2f(x2,y2)

    glVertex2f(x1,y1)
    glVertex2f(x2,y2)
    glVertex2f(x1,y2)

    glEnd()
def specialkeys(key,x,y):
    global rain_dx
    if key == GLUT_KEY_LEFT:
        rain_dx -= 0.2
    elif key == GLUT_KEY_RIGHT:
        rain_dx+= 0.2
   
    rain_dx = max(-2.5, min(2.5, rain_dx))  
    glutPostRedisplay()


def raindrops():
    glColor3f(1.0,1.0,1.0)
    glBegin(GL_LINES)
    for x1,y1 in droplets:
        glVertex2f(x1,y1)
        glVertex2f(x1+rain_dx*5, y1-10)
    glEnd()

def update(r):
    transition()
    speed = 10
    for drops in droplets:
        drops[0]+= rain_dx
        drops[1]-=speed
        

        if drops[1]<0:
            drops[0]= random.randint(50, 750)
            
            drops[1]=  random.randint(550,600)
            
    glutPostRedisplay()  # Redraw the scene
    glutTimerFunc(30, update, 0)  # Call update every 30 ms


def display():
    glClearColor(*bg_color,1.0)
    glClear(GL_COLOR_BUFFER_BIT)
    
    draw_rectangles(300,100,500,300,0.82,0.70,0.55)

    draw_rectangles(370,100,430,200,0.0,0.0,0.0)

    draw_rectangles(320,220,360,260,0.0,0.0,0.0)

    draw_rectangles(420,220,460,260,0.0,0.0,0.0)

    glColor3f(0.55,0.27,0.07)
    glBegin(GL_TRIANGLES)
    glVertex2f(300,300)
    glVertex2f(500,300)
    glVertex2f(400,400)
    glEnd()



    

   
    raindrops()

    glFlush()
def my_keyboard_function(key,x,y):
    global transition_color
    if key == b'd':
        transition_color = [0.0,0.5,0.8]
    elif key == b'n':
        transition_color =[0.0,0.0,0.1]
    glutPostRedisplay()
def transition():
    global bg_color, transition_speed
    for i in range(3):
        if abs(bg_color[i]-transition_color[i])>0.01:
            if bg_color[i] < transition_color[i]:
                bg_color[i]+=transition_speed
            else:
                bg_color[i]-=transition_speed
def main():
    glutInit()
    glutInitDisplayMode(GLUT_SINGLE | GLUT_RGB)
    glutInitWindowSize(800, 600)
    glutCreateWindow(b"Rainy Day")
    gluOrtho2D(0, 800, 0, 600)
    glutDisplayFunc(display)
    glutTimerFunc(30, update, 0)
    glutSpecialFunc(specialkeys)
    glutKeyboardFunc(my_keyboard_function)
    glutMainLoop()

if __name__ == "__main__":
    main()

#TASK 2

# from OpenGL.GL import *
# from OpenGL.GLUT import *
# from OpenGL.GLU import *

# import random
# frozen = False
# blinking = False
# blink_state = True

# ball_x = ball_y = 0
# speed = 0.2
# size = 5
# list_ball = []
# def mouse(button,state,x,y):
#     global blinking,blink_state
#     if button == GLUT_RIGHT_BUTTON and state == GLUT_DOWN:
#         x1 = x
#         y1 = 600 - y
#         dx = random.choice([-1,1])
#         dy = random.choice([-1,1])

#         r = random.random()
#         g = random.random()
#         b= random.random()

#         info = {'x': x1, 'y':y1 , 'dx':dx,'dy':dy,'r':r,'g':g,'b':b, 'visible' : True, 'blinking' : False} 
#         list_ball.append(info)
#     elif button == GLUT_LEFT_BUTTON and state == GLUT_DOWN:
#         blinking = not blinking
#         blink_state = True
#         if not blinking:
#             for ball in list_ball:
#                 ball['visible'] = True
# def keyboard(key,x,y):
#     global frozen
#     if key == b' ':
#         frozen = not frozen

# def draw_points(x, y, s):
#     glPointSize(s)
#     glBegin(GL_POINTS)
#     glVertex2f(x,y) 
#     glEnd()
# def draw_all_balls():
#     for ball in list_ball:
#         if ball['visible']:
#             glColor3f(ball['r'],ball['g'],ball['b'])
#         else:
#             glColor3f(0, 0, 0)   
#         draw_points(ball['x'], ball['y'], size) 
# def display():
#     glClearColor(0, 0, 0, 1)
#     glClear(GL_COLOR_BUFFER_BIT)  
#     draw_all_balls()                 
#     glFlush()
# def update(value):
#     if not frozen:
#      for ball in list_ball:
#         ball['x'] += ball['dx']*speed
#         ball['y'] += ball['dy']*speed

#         if ball['x'] < 0 or ball['x'] > 800:
#             ball['dx'] = -ball['dx']
#         if ball['y']< 0  or ball['y']>600:
#             ball['dy'] = -ball['dy'] 
#     glutPostRedisplay()  
#     glutTimerFunc(30, update, 0)
# def special_key(key,x,y):
#     global speed
#     if key == GLUT_KEY_UP:
#         speed*= 1.1
#     elif key == GLUT_KEY_DOWN:
#         speed/=1.1


# def toggle_blinking(value):
#     global blink_state
#     if blinking and not frozen:
#         blink_state = not blink_state
#         for ball in list_ball:
#             ball['visible'] = blink_state
#         glutPostRedisplay()
#     glutTimerFunc(500, toggle_blinking, 0)

# def main():
#     glutInit()
#     glutInitDisplayMode(GLUT_SINGLE | GLUT_RGB)
#     glutInitWindowSize(800, 600)
#     glutCreateWindow(b"Moving Balls")
#     glMatrixMode(GL_PROJECTION)
#     glLoadIdentity()
#     gluOrtho2D(0, 800, 0, 600)
#     glMatrixMode(GL_MODELVIEW)

#     glutDisplayFunc(display)
#     glutMouseFunc(mouse)
#     glutKeyboardFunc(keyboard)
#     glutSpecialFunc(special_key)

#     glutTimerFunc(30, update, 0)
#     glutTimerFunc(500, toggle_blinking, 0)  # Start blinking timer
#     glutMainLoop()

# if __name__ == "__main__":
#     main()