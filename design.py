from turtle import * 


def r(x, y):
    rt(x)
    rt(y)
    
    
tracer (4)
fd(100)
bgcolor("black")
color("cyan")
width(3)
   
for i in range(2003):
       fd(i)
       r(90, i)
       r(90, i)
       r(270, i)
       r(90, i)
       circle(100, 90)
       done() 
import turtle as t
t.speed(0)
t.bgcolor('black')
t.pencolor('purple')
for i in range(220) :
    t.rt(i)
    t.circle(120, i)
    t.fd(i)
    t.rt(90)
    t.done()