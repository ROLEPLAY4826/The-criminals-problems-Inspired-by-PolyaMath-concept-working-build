import pygame as pg
import random as rd
import time
import asyncio
import math

pg.init()

width = 1920
heigth = 1080
screen = pg.display.set_mode((width, heigth), 0, 0)

# Colors
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
RED = (255, 0, 0)
GREEN = (0, 255, 0)
BLUE = (0, 0, 255)
CYAN = (0, 225, 225)

FPS = 60
clock = pg.time.Clock()

# Positions
criminal_posX = []
criminal_posY = []

# criminals
criminals = 100

def main():
    running = True

    while running:
        for event in pg.event.get():
            if event.type == pg.QUIT:
                running = False

        criminal_posX = []
        criminal_posY = []
        NotDetectedCriminal = []
        destinationIndex = 0
        LeastValue = 99999999

        # Calculate
        for index in range(criminals):
            criminal_posX.append(rd.randint(20, width - 20))
            criminal_posY.append(rd.randint(20, heigth - 20))

        # Fill
        screen.fill(BLACK)

        # Calculate criminals
        for mainCriminal in range(criminals):
            destinationIndex = 0
            LeastValue = 99999999

            calculateMain = math.sqrt(criminal_posX[mainCriminal] ** 2 + criminal_posY[mainCriminal] ** 2)

            # DEBUG STUFF
            #print("-----------")
            #print(mainCriminal)
            #print("-----------")

            for eachCriminal in range(criminals):
                calculate = math.sqrt(criminal_posX[eachCriminal] ** 2 + criminal_posY[eachCriminal] ** 2)
                DoneCalculate = abs(calculateMain - eachCriminal)

                testCalculation = math.sqrt((abs((criminal_posX[eachCriminal] - criminal_posX[mainCriminal]) ** 2) + abs((criminal_posY[eachCriminal] - criminal_posY[mainCriminal]) ** 2)))

                if (testCalculation < LeastValue) and not (mainCriminal == eachCriminal): # Almost perfect/good
                    destinationIndex = eachCriminal
                    LeastValue = testCalculation

                    print("CHANGE")

                # DEBUG STUFF
                #print(f"testCalculation: {testCalculation}")
                #print(f"destinationIndex: {destinationIndex}")
                #print(f"eachCriminal: {eachCriminal}")
                #print(f"mainCriminal: {mainCriminal}")

            # draw sights
            NotDetectedCriminal.append(destinationIndex)
            pg.draw.line(screen, GREEN, (criminal_posX[mainCriminal], criminal_posY[mainCriminal]), (criminal_posX[destinationIndex], criminal_posY[destinationIndex]), 1)
            
        # draw all criminals
        for drawRED in range(criminals):
            pg.draw.circle(screen, RED, (criminal_posX[drawRED], criminal_posY[drawRED]), 2)
        
        # draw all detected criminals
        for drawBLUE in NotDetectedCriminal:
            pg.draw.circle(screen, BLUE, (criminal_posX[drawBLUE], criminal_posY[drawBLUE]), 2)

        # Refresh the screen
        pg.display.flip()
        clock.tick(FPS)
        time.sleep(3)
        
    pg.quit()

if __name__ == "__main__":
    main()