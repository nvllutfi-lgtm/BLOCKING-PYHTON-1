import turtle as tt

# Set curve size as 10 (relative)
tt.bgcolor('black')
tt.pensize(2)
tt.speed(10)

# Iterate six times in total
for i in range(6):

    # Choose your color combination
    for color in ('red', 'magenta', 'blue',
                  'cyan', 'green', 'white',
                  'yellow'):
        tt.color(color)

        # Draw a circle of chosen size
        tt.circle(100)

        # Move 10 pixels left to draw another circle
        tt.left(10)

# Hide the cursor (turtle)
tt.hideturtle()

tt.done()