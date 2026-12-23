import numpy as np
import pygame
import sys
import cv2


cap = cv2.VideoCapture('eye.mp4')

if cap.isOpened():
    print('Video Found Successfully')
else:
    print('Video Not Found')
    sys.exit()


fps = cap.get(cv2.CAP_PROP_FPS)
width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))

print('FPS:', fps)
print('WIDTH:', width)
print('HEIGHT:', height)

if fps <= 0:
    fps = 30


pygame.init()


screen_width = 380
screen_height = 650

screen = pygame.display.set_mode((screen_width, screen_height))
pygame.display.set_caption('VIRAL INSTA')

fourcc=cv2.VideoWriter_fourcc(*'mp4v')

output=cv2.VideoWriter('output.mp4',fourcc,fps,(screen_width,screen_height))



ascii_chars = " .:-=+*#%@"

#done here: Font settings
font_size = 8
font = pygame.font.SysFont('Courier New', font_size)

char_width = font.size("M")[0]
line_height = font.get_linesize()

#done here: Calculate ASCII dimensions without distorting video
columns = 78

rows = int(
    columns * char_width * height /
    (width * line_height)
)

print("ASCII columns:", columns)
print("ASCII rows:", rows)

#done here: Improve image contrast
clahe = cv2.createCLAHE(
    clipLimit=2.0,
    tileGridSize=(8, 8)
)

#Create clock
clock = pygame.time.Clock()

running = True
frame_count=0
while running:

    ret, frame = cap.read()

    if not ret:
        break

    # Handle events
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    if not running:
        break

    #Convert frame to grayscale
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    #done here: Resize while preserving original aspect ratio
    gray = cv2.resize(
        gray,
        (columns, rows),
        interpolation=cv2.INTER_AREA
    )

    #done here: Enhance contrast
    gray = clahe.apply(gray)

    #Convert brightness into ASCII indexes
    indexes = (
        gray.astype(np.float32) / 255 *
        (len(ascii_chars) - 1)
    ).astype(np.uint8)

    #Convert indexes into characters
    ascii_frame = np.array(list(ascii_chars))[indexes]

    #Convert ASCII array into text
    ascii_text = ""

    for row in ascii_frame:

        for char in row:
            ascii_text += char

        ascii_text += '\n'

    # Clear screen
    screen.fill((0, 0, 0))

    #done here: Centre the complete ASCII image
    x = (screen_width - columns * char_width) // 2
    y = (screen_height - rows * line_height) // 2

    for line in ascii_text.splitlines():

        text_surface = font.render(
            line,
            True,
            (245,210,120)
        )

        screen.blit(text_surface, (x, y))

        y += line_height

    #Update display
    pygame.display.flip()

    


    #st
    frame = pygame.surfarray.array3d(screen)


    frame = np.transpose(frame, (1, 0, 2))


    frame = cv2.cvtColor(frame, cv2.COLOR_RGB2BGR)


    output.write(frame)
    frame_count+=1
    #end

    #Control playback speed
    clock.tick(fps)

#Finally done

output.release()


print('Frames saved ',frame_count)
print('Original FPS ',fps)
print('Expected duration ',frame_count/fps)

cap.release()
pygame.quit()
sys.exit()
