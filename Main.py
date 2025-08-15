from turtle import Screen
from snake import Snake
from food import Food,BonusFood
from scoreboard import ScoreBoard
import time
sc=Screen()
sc.setup(width=600,height=600)
sc.bgcolor("black")
sc.title("Snakuuu Game")
sc.tracer(0)

snake=Snake()
food=Food()
score=ScoreBoard()
bonus_food = BonusFood()
bonus_active = False
bonus_start_time = None
bonus_triggers_handled = set()  # to avoid re-spawning at same score


sc.listen()
sc.onkey(snake.up,"Up")
sc.onkey(snake.down,"Down")
sc.onkey(snake.right,"Right")
sc.onkey(snake.left,"Left")


#MOVE SNAKE
game_is_on=True
while game_is_on:
    sc.update()
    time.sleep(0.1)

    snake.move()

        # Trigger bonus food at specific scores only once
    if score.score % 10 == 0 and score.score != 0 and score.score not in bonus_triggers_handled:
        bonus_food.refresh()
        bonus_food.goto(bonus_food.xcor(), bonus_food.ycor())
        bonus_active = True
        bonus_food.visible = True
        bonus_start_time = time.time()
        bonus_triggers_handled.add(score.score)
        sc.update()

    # Bonus food timeout after 5 seconds
    if bonus_active and time.time() - bonus_start_time > 3:
        bonus_food.goto(1000, 1000)
        bonus_food.visible = False
        bonus_active = False

    # Bonus food collision
    if bonus_active and snake.head.distance(bonus_food) < 25:
        bonus_food.goto(1000, 1000)
        bonus_food.visible = False
        bonus_active = False
        for _ in range(3):
            snake.extend_snake()
        score.score += 3
        score.clear()
        score.update_score()

#food collision
    if snake.head.distance(food)<15:
        food.refresh()
        snake.extend_snake()
        score.increase_score()

#wall collision
    if snake.head.xcor()>280 or snake.head.xcor()<-280 or snake.head.ycor()>280 or snake.head.ycor()<-280:
        game_is_on=False
        score.game_over()
    for seg in snake.segments[1:]:
        if snake.head.distance(seg)<10:
            game_is_on=False
            score.game_over()
sc.exitonclick()