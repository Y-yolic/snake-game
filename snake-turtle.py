import turtle
import random

turtle.register_shape("tu1.gif")
turtle.register_shape("tu2.gif")
turtle.register_shape("tu3.gif")
turtle.setup(600,400)
turtle.bgcolor("white")
turtle.title("贪吃蛇")
#创建窗口

#蛇头
head=turtle.Turtle()
head.shape("tu2.gif")
head.color("red")
head.penup()
head.goto(0,0)

#身体
body=[]
#分数
score=0
score_display=turtle.Turtle()
score_display.hideturtle()
score_display.penup()
score_display.goto(0,160)
score_display.write("分数:0",align="center",font=("Arial",16,"bold"))

#食物
food=turtle.Turtle()
food.shape("tu3.gif")
food.color("blue")
food.penup()
food.goto(100,0)

#身体碰撞
def is_collision():
    for b in body:
        if b==body[0]:#防止误判头身过于贴近死亡
            continue
        if head.distance(b)<20:
            return True
    return False


#移动函数
def move():
    #移动身体
    for i in range(len(body)-1,0,-1):
        body[i].goto(body[i-1].xcor(),body[i-1].ycor())
    if len(body)>0:
        body[0].goto(head.xcor(),head.ycor())
    head.forward(20)
    #判定死亡
    x=head.xcor()
    y=head.ycor()
    if x>280 or x<-280 or y>180 or y<-180 or is_collision():
        head.goto(0,0)
        head.setheading(0)
        for b in body:
            b.hideturtle()
        body.clear()
        global score
        score=0
        score_display.clear()
        score_display.write(str(score),align="center",font=("Arial",16,"bold"))
    #清除身体

    #检查是否吃到食物
    if head.distance(food)<20:
        x=random.randrange(-280,280)
        y=random.randrange(-180,180)
        food.goto(x,y)
        n_body=turtle.Turtle()
        n_body.shape("tu1.gif")
        n_body.color("red")
        n_body.penup()
        body.append(n_body)
        score+=10
        score_display.clear()
        score_display.write(str(score),align="center",font=("Arial",16,"bold"))
    turtle.ontimer(move,200)
c_direction=0#初始方向向右
#方向控制
def go_up():
    global c_direction
    if c_direction !=270:
        head.setheading(90)
        c_direction=90

def go_down():
    global c_direction
    if c_direction !=90:
        head.setheading(270)
        c_direction=270

def go_left():
    global c_direction
    if c_direction !=0:
        head.setheading(180)
        c_direction=180

def go_right():
    global c_direction
    if c_direction !=180:
        head.setheading(0)
        c_direction=0

#绑定按键
turtle.listen()
turtle.onkey(go_up,"Up")
turtle.onkey(go_down,"Down")
turtle.onkey(go_left,"Left")
turtle.onkey(go_right,"Right")

#开始移动
move()

turtle.done()
