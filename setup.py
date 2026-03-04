import turtle as trtl
import random
import leaderboard as lb

wn = trtl.Screen()
wn.setup(500,600)
wn.bgcolor("black")

#leaderboard
font_setup = ("Arial", 20, "normal")
board_name = "leader.txt"
drawer_leaderboard = trtl.Turtle()
drawer_leaderboard.hideturtle()
drawer_leaderboard.color("white")
drawer_leaderboard.up()
drawer_leaderboard.goto(-100,0)
drawer_leaderboard.write("What is your name?", font = font_setup)
player_name = input()
drawer_leaderboard.clear()

#create player
player = trtl.Turtle()
player.up()
player.goto(0,-200)
player.speed(0)
player_x_vel = 0
player_length = 80
player_height = 10
player_coords = ((-player_height/2, player_length/2), (-player_height/2, -player_length/2), (player_height/2, -player_length/2), (player_height/2,player_length/2))
wn.register_shape("Player", player_coords)
player.shape("Player")
player.color("white")

#ball
balls = []
my_ball = None
ball_x_vel = 0
ball_y_vel = 0

#timer
counter_interval = 20 #every 1000 is a second

#score
score = 0
score_keeper = trtl.Turtle()
score_keeper.up()
score_keeper.hideturtle()
score_keeper.color("white")
score_keeper.goto(200,280)
score_changed = False




#lives
lives = 3
list_lives = []

def living():
    for step in range(lives):
        new_life = trtl.Turtle()
        new_life.shape("turtle")
        new_life.color("red")
        new_life.up()
        new_life.goto(-220 + step * 40, 290)
        list_lives.append(new_life)








#create barriers
barriers = []
barrier_startx = -200
barrier_starty = 150
barrier_length = 30
barrier_height = 10
colors = ["red", "orange", "yellow", "green"]
barrier_coords = ((-barrier_height/2, barrier_length/2), (-barrier_height/2, -barrier_length/2), (barrier_height/2, -barrier_length/2), (barrier_height/2,barrier_length/2))
wn.register_shape("Barrier", barrier_coords)




def left():
    global player_x_vel
    if(player.xcor()- 10 > -200):
        player_x_vel = player_x_vel - 5
def right():
    global player_x_vel
    if(player.xcor() + 10 < 200):
        player_x_vel = player_x_vel + 5


def draw_score():
    global score, score_changed
    score_keeper.goto(200,260)
    score_keeper.clear()
    score_keeper.write(score, font = font_setup)
    score_changed = False


def new_ball():
    global my_ball, ball_x_vel,ball_y_vel
    my_ball = trtl.Turtle()
    my_ball.up()
    my_ball.goto(0,-100)
    my_ball.shape("circle")
    my_ball.color("white")
    ball_x_vel = random.randint(-10,10)
    ball_y_vel = random.randint(5,20)


def reset_ball():
    global my_ball, ball_x_vel,ball_y_vel
    my_ball.goto(0,-100)
    ball_x_vel = random.randint(-10,10)
    ball_y_vel = random.randint(5,20)




def create_level():
    barrier_changey = 0
    barrier_changex = 0
    for step in range(5):
        barrier_changex = 0
        for step in range(11):
            new_barrier = trtl.Turtle()
            new_barrier.speed(0)
            new_barrier.shape("Barrier")
            random_color = random.randint(0,3)
            new_barrier.color(colors[random_color])
            new_barrier.up()
            new_barrier.goto(barrier_startx + barrier_changex,barrier_starty + barrier_changey)
            barriers.append(new_barrier)
            barrier_changex = barrier_changex + 40
        barrier_changey = barrier_changey + 20




def turn():
    global score_changed
    ball_turn()
    player_turn()
    if(score_changed):
        draw_score()
    if(len(barriers) == 0):
        reset_ball()
        create_level()
    if(len(list_lives) > 0):
        wn.ontimer(turn, counter_interval)
    else:
        end_game()


def end_game():
    global ball_x_vel, ball_y_vel
    my_ball.hideturtle()
    score_keeper.clear()
    for step in barriers:
        step.hideturtle()
    score_keeper.goto(-150,150)
    score_keeper.write("FINAL SCORE: ",font = font_setup)
    score_keeper.goto(50,150)
    score_keeper.write(score, font = font_setup)
    score_keeper.goto(-100,-200)
    score_keeper.write("r to retry", font = font_setup)
    barriers.clear()
    player.hideturtle()
    player.goto(0,-200)
    ball_x_vel = 0
    ball_y_vel = 0
    manage_leaderboard()
    wn.onkeypress(reset, "r")

def reset():
    global drawer_leaderboard, my_ball, player, score
    wn.onkeypress(None, "r")
    drawer_leaderboard.clear()
    score = 0
    living()
    create_level()
    my_ball.showturtle()
    player.showturtle()
    reset_ball()
    turn()
def manage_leaderboard():
    
  global score, board_name
  global drawer_leaderboard

  # get the names and scores from the leaderboard file
  leader_names_list = lb.get_names(board_name)
  leader_scores_list = lb.get_scores(board_name)

  # show the leaderboard with or without the current player
  if (len(leader_scores_list) < 5 or score >= int(leader_scores_list[4])):
    lb.update_leaderboard(board_name, leader_names_list, leader_scores_list, player_name, score)
    lb.draw_leaderboard(True, leader_names_list, leader_scores_list,drawer_leaderboard, score)

  else:
    lb.draw_leaderboard(False, leader_names_list, leader_scores_list, drawer_leaderboard, score)


def ball_turn():
    global ball_x_vel, ball_y_vel, my_ball, player_height,player_length, barrier_length, barrier_height, player_x_vel, score,score_changed
    #check if it hits walls
    if(my_ball.xcor() + ball_x_vel < -220):
        ball_x_vel = -ball_x_vel
    elif(my_ball.xcor() + ball_x_vel > 220):
        ball_x_vel = -ball_x_vel
    elif(my_ball.ycor() + ball_y_vel > 300):
        ball_y_vel = -ball_y_vel
    elif(my_ball.ycor() + ball_y_vel < -250):
        if(len(list_lives) > 0):
            current_life = list_lives.pop()
            current_life.hideturtle()
            reset_ball()
        else:
            end_game()
   
    #check if it hits barriers
    hit_barriers = []
    removed = False
    for step in barriers:
        if(abs(my_ball.xcor() + ball_x_vel - step.xcor()) <= barrier_length/2 + 10 and abs(my_ball.ycor() + ball_y_vel - step.ycor()) <= barrier_height/2 + 20/2):
            barrier_direction(step)
            hit_barriers.append(step)
            removed = True
    greatest_barrier = None


    #removes only the closest barrier
    if(removed):
        for step in hit_barriers:
            if(hit_barriers.index(step) == 0):
                greatest_barrier = step
            else:
                if(my_ball.distance(step) < my_ball.distance(greatest_barrier)):
                    greatest_barrier = step
        hit_barriers.clear()
        barriers.remove(greatest_barrier)
        greatest_barrier.hideturtle()
        score_changed = True
        score = score + 10






    #check if it hits paddle
    if(abs(my_ball.xcor() + ball_x_vel  - player.xcor() - player_x_vel) <= player_length/2 + 20/2 and abs(my_ball.ycor() + ball_y_vel - player.ycor()) <= player_height/2 + 20/2):
        player_direction()
    my_ball.goto(my_ball.xcor() + ball_x_vel, my_ball.ycor() + ball_y_vel)


def player_turn():
    global player_x_vel
    player.goto(player.xcor() + player_x_vel, player.ycor())
    player_x_vel = player_x_vel/2


def remove(barrier):
    barrier.hideturtle()
    barriers.remove(barrier)


def barrier_direction(object_hit):
    global ball_x_vel, ball_y_vel
    if((object_hit.xcor() + barrier_length/2 < my_ball.xcor() +ball_x_vel -2 or object_hit.xcor() - barrier_length/2 > my_ball.xcor()+ball_x_vel + 2) and (object_hit.ycor() + barrier_height/2 < my_ball.ycor() + 2 +ball_y_vel or object_hit.ycor() - barrier_height/2 > my_ball.ycor()+ball_y_vel -2)):
        ball_x_vel = -ball_x_vel
        ball_y_vel = -ball_y_vel
    elif(object_hit.xcor() + barrier_length/2 < my_ball.xcor() or object_hit.xcor() - barrier_length/2 > my_ball.xcor()):
        ball_x_vel = -ball_x_vel
    else:
        ball_y_vel = -ball_y_vel


def player_direction():
    global ball_x_vel, ball_y_vel, player_x_vel
    if((player.xcor() + player_length/2 < my_ball.xcor() or player.xcor() - player_length/2 > my_ball.xcor()) and (player.ycor() + player_height/2 > my_ball.ycor() or player.ycor() - player_height/2 < my_ball.ycor())):
        ball_x_vel = -ball_x_vel + player_x_vel
        ball_y_vel = -ball_y_vel
    elif(player.xcor() + player_length/2 < my_ball.xcor() or player.xcor() - player_length/2 > my_ball.xcor()):
        ball_x_vel = -ball_x_vel + player_x_vel
    else:
        ball_y_vel = -ball_y_vel



living()
create_level()
new_ball()
wn.onkeypress(left, "a")
wn.onkeypress(right, "d")
wn.listen()
wn.ontimer(turn, counter_interval)




wn.mainloop()
