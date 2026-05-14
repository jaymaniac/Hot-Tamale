#Credit Vecteezy.com for Mexican images of peppers, taco, cactus, drum, margarita, senor, senorita, and day of dead images.
#Credit Pixabay for happy music (Deni Martins), dead music (Emmraan), roundover music (WarbringerGhesh), ladder steps (FreeSounds123), cilantro throw and uh oh (FreeSound Community), pinata explosion (Dragon Studios), and screams (UniversField for senor, and FreeSound Community for senorita). 

import pygame, math, random
from pygame.locals import *
from sys import exit

#Use 2D vectors
vector = pygame.math.Vector2

#Initialize pygame
pygame.init()

#Set display surface (tile size is 25x25 so 1450/25 = 58 tiles wide, 950/25 = 38 tiles high)
WINDOW_WIDTH = 1450
WINDOW_HEIGHT = 950
display_surface = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
pygame.display.set_caption("Hot Tamale")

#Set FPS and clock
FPS = 60
clock = pygame.time.Clock()

#Define classes
class Game():
    """A class to help manage gameplay"""

    def __init__(self, mood, player_group, tamale_group, stuffer_group, cilantro_group, senor_group, senorita_group, tile_group, platform_group, ladder_group):
        """Initialize the game"""
        #Set constant variables
        self.STARTING_BONUS_TIME = 50

        #Set game values
        self.score = -50
        self.round_number = 0
        self.frame_count = 0
        self.bonus_time = self.STARTING_BONUS_TIME

        #Set fonts
        self.title_font = pygame.font.Font("fonts/hottamale.ttf", 40)
        self.subtitle_font = pygame.font.Font("fonts/masking.otf", 30)
        self.HUD_font = pygame.font.Font("fonts/market.ttf", 24)

        #Set mood
        self.mood = mood
        self.freeze_game = False

        #Set sounds
        pygame.mixer.music.load("sounds/music_" + self.mood + ".wav")
        self.pause_happy_sound = pygame.mixer.Sound("sounds/end_of_round.wav")
        self.pause_dead_sound = pygame.mixer.Sound("sounds/end_of_round_dead.wav")
        self.scream = pygame.mixer.Sound("sounds/dance_scream.wav")
    
        #Load in a background image (we must resize)
        self.load_bg("images/backgrounds/background" + mood + ".png")

        #Attach groups and sprites
        self.player_group = player_group
        self.tamale_group = tamale_group
        self.stuffer_group = stuffer_group
        self.cilantro_group = cilantro_group
        self.senor_group = senor_group
        self.senorita_group = senorita_group
        self.tile_group = tile_group
        self.platform_group = platform_group
        self.ladder_group = ladder_group
        

        #Create the tile map
        #0 -> no tile, 1-2 -> grass, 3-> frame, 4-7 -> platforms, 8 -> ladders, 9 -> player
        #38 rows and 58 columns
        self.tile_map = [
            [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
            [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
            [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
            [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
            [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
            [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 7, 8, 8, 7, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 7, 7, 8, 8, 7, 7, 7, 8, 8, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
            [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 8, 8, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 8, 8, 0, 0, 0, 8, 8, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
            [0, 0, 7, 7, 7, 7, 7, 8, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 8, 8, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 8, 8, 0, 0, 0, 8, 8, 7, 7, 7, 7, 0, 0, 0, 0, 7, 7, 7, 0, 0],
            [0, 0, 0, 0, 0, 0, 0, 8, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 8, 8, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 8, 8, 0, 0, 0, 8, 8, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
            [0, 0, 0, 0, 0, 0, 0, 8, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 8, 8, 0, 0, 0, 8, 7, 7, 7, 8, 0, 0, 0, 0, 0, 0, 0, 0, 0, 8, 8, 0, 0, 0, 8, 8, 0, 0, 0, 0, 0, 8, 0, 0, 0, 0, 0, 0, 0],
            [0, 0, 0, 0, 0, 0, 0, 8, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 8, 8, 0, 0, 0, 8, 0, 0, 0, 8, 0, 0, 0, 0, 0, 0, 0, 0, 0, 8, 8, 0, 0, 0, 8, 8, 0, 0, 0, 0, 0, 8, 0, 0, 0, 0, 0, 0, 0],
            [0, 0, 0, 0, 0, 0, 0, 8, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 8, 8, 0, 0, 0, 8, 0, 0, 0, 8, 0, 0, 0, 0, 0, 0, 0, 0, 0, 8, 8, 0, 0, 0, 8, 8, 0, 0, 0, 0, 0, 8, 0, 0, 0, 0, 0, 0, 0],
            [0, 0, 0, 0, 0, 0, 0, 8, 0, 0, 8, 7, 7, 7, 7, 0, 0, 0, 0, 8, 8, 0, 0, 0, 8, 0, 0, 0, 8, 0, 0, 0, 0, 0, 0, 0, 0, 0, 8, 8, 0, 0, 0, 8, 8, 0, 0, 0, 0, 0, 8, 0, 0, 0, 0, 0, 0, 0],
            [0, 0, 0, 0, 0, 0, 0, 8, 0, 0, 8, 0, 0, 0, 0, 0, 0, 0, 0, 8, 8, 0, 0, 0, 8, 6, 6, 6, 5, 5, 5, 5, 5, 5, 5, 0, 0, 0, 8, 8, 0, 0, 0, 8, 8, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
            [0, 0, 0, 0, 0, 0, 0, 8, 0, 0, 8, 0, 0, 0, 0, 0, 0, 0, 0, 8, 8, 0, 0, 0, 8, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 8, 8, 0, 0, 0, 8, 8, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
            [0, 0, 0, 0, 0, 0, 0, 8, 0, 0, 8, 0, 0, 0, 0, 0, 0, 0, 0, 8, 8, 0, 0, 0, 8, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 8, 8, 0, 0, 0, 8, 8, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
            [0, 0, 0, 0, 0, 0, 0, 8, 0, 0, 8, 0, 0, 0, 0, 0, 0, 0, 0, 8, 8, 0, 0, 0, 8, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 8, 6, 6, 6, 5, 5, 5, 0, 0, 0, 8, 8, 6, 5, 5, 5, 0, 0, 0, 0],
            [0, 0, 0, 0, 0, 0, 0, 8, 0, 0, 8, 0, 0, 0, 0, 0, 0, 0, 0, 8, 8, 0, 0, 0, 8, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 8, 1, 1, 1, 1, 1, 0, 0, 0, 0, 8, 8, 0, 0, 0, 0, 0, 0, 0, 0],
            [0, 0, 0, 0, 0, 0, 0, 8, 0, 0, 8, 0, 0, 0, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 8, 8, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 8, 0, 0, 0, 0, 0, 0, 0, 0, 0, 8, 8, 0, 0, 0, 0, 0, 0, 0, 0],
            [0, 0, 0, 0, 0, 0, 0, 8, 0, 0, 8, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 8, 8, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 8, 0, 0, 0, 0, 0, 0, 0, 0, 0, 8, 8, 0, 0, 0, 0, 0, 0, 0, 0],
            [0, 0, 0, 0, 0, 0, 0, 8, 0, 0, 8, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 8, 8, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 8, 0, 0, 0, 0, 0, 6, 6, 6, 5, 8, 8, 0, 0, 0, 0, 0, 0, 0, 0],
            [0, 0, 0, 0, 0, 0, 0, 8, 0, 0, 8, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 8, 8, 0, 0, 9, 0, 0, 0, 0, 0, 0, 0, 8, 0, 0, 0, 0, 0, 0, 0, 0, 0, 8, 8, 0, 0, 0, 0, 0, 0, 0, 0],
            [0, 0, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 8, 8, 6, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 8, 0, 0, 0, 0, 0, 0, 0, 8, 8, 6, 5, 5, 5, 5, 5, 0, 0],
            [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 8, 8, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 8, 0, 0, 0, 0, 0, 0, 0, 8, 8, 2, 1, 1, 1, 1, 1, 0, 0],
            [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 8, 8, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 8, 0, 0, 0, 0, 0, 0, 0, 8, 8, 0, 0, 0, 0, 0, 0, 0, 0],
            [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 8, 8, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 8, 0, 0, 0, 0, 0, 0, 0, 8, 8, 0, 0, 0, 0, 0, 0, 0, 0],
            [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 8, 8, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 8, 0, 0, 0, 0, 0, 0, 0, 8, 8, 0, 0, 0, 0, 0, 0, 0, 0],
            [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 8, 8, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 8, 0, 0, 0, 0, 0, 0, 0, 8, 8, 0, 0, 0, 0, 0, 0, 0, 0],
            [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 8, 8, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 4, 0, 8, 8, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 0, 0],
            [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 8, 8, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 8, 8, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
            [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 8, 8, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 8, 8, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
            [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 8, 8, 0, 4, 4, 4, 4, 4, 4, 4, 0, 0, 0, 0, 0, 0, 8, 8, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
            [0, 0, 0, 0, 0, 0, 0, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 8, 8, 0, 4, 4, 4, 4, 4, 4, 4, 0, 0, 0, 0, 0, 0, 8, 8, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
            [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 8, 8, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 8, 8, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
            [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 8, 8, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 8, 8, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
            [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 8, 8, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 8, 8, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
            [0, 0, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 0, 0],
            [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]
        ]    

        #Generate Tile objects from the tile map

        #Loop through the 38 lists (rows) in the tile map (i moves us down the map)
        for i in range(len(self.tile_map)):
            #Loop through the 58 elements in a given list (cols) (j moves us across the map)
            for j in range(len(self.tile_map[i])):
                #Grass tiles
                if self.tile_map[i][j] == 1:
                    Tile(j*25, i*25, self.mood, 1, self.tile_group, self.platform_group)
                elif self.tile_map[i][j] == 2:
                    Tile(j*25, i*25, self.mood, 2, self.tile_group, self.platform_group)
                #Frame tile
                elif self.tile_map[i][j] == 3:
                    Tile(j*25, i*25, self.mood, 3, self.tile_group, self.platform_group)
                #Platform tiles
                elif self.tile_map[i][j] == 4:
                    Tile(j*25, i*25, self.mood, 4, self.tile_group, self.platform_group)
                elif self.tile_map[i][j] == 5:
                    Tile(j*25, i*25, self.mood, 5, self.tile_group, self.platform_group)
                elif self.tile_map[i][j] == 6:
                    Tile(j*25, i*25, self.mood, 6, self.tile_group, self.platform_group)
                elif self.tile_map[i][j] == 7:
                    Tile(j*25, i*25, self.mood, 7, self.tile_group, self.platform_group)
                #Ladder tiles
                elif self.tile_map[i][j] == 8:
                    Tile(j*25, i*25, self.mood, 8, self.tile_group, self.ladder_group)
                #Player with offset so that it appears centered
                elif self.tile_map[i][j] == 9:
                    self.player = Player(j*25 - 25, i*25 + 30, 0, self.cilantro_group, self.platform_group, self.ladder_group)
                    self.player_group.add(self.player)


    def load_bg (self, backdrop):
        self.background_image = pygame.image.load(backdrop)
        self.background_resized_image = pygame.transform.scale(self.background_image, (WINDOW_WIDTH, WINDOW_HEIGHT))
        self.background_rect = self.background_resized_image.get_rect()
        self.background_rect.topleft = (0, 0)


    def update(self, senor_group):
        """Update the game"""

        #If senor has the freeze flag lifted, then it's time to unfreeze everybody else
        for senor in senor_group:
            if not senor.freeze_flag:
                self.freeze_game = False

        #Update the round time every second
        self.frame_count += 1
        if self.frame_count % FPS == 0 and self.bonus_time > 0:
            self.bonus_time -= 1
            self.frame_count = 0

        #Check for gameplay collisions
        self.check_collisions()

        #Check round completion or game over
        self.check_round_completion()
        self.check_game_over()

        

    def draw(self):
        """Draw the game HUD"""
        #Set colors
        WHITE = (255, 255, 255)
        MAUVE = (191, 36, 72)
        RED = (255, 0, 0)
        #GREEN = (25, 200, 25)

        #Set text
        title_text = self.title_font.render("Hot Tamale", True, MAUVE)
        title_rect = title_text.get_rect()
        title_rect.center = (WINDOW_WIDTH - 200, WINDOW_HEIGHT - 180)

        round_text = self.HUD_font.render("Round  " + str(self.round_number), True, WHITE)
        round_rect = round_text.get_rect()
        round_rect.topleft = (WINDOW_WIDTH - 310, WINDOW_HEIGHT - 150)

        lives_text = self.HUD_font.render("Lives  " + str(self.player.lives), True, WHITE)
        lives_rect = lives_text.get_rect()
        lives_rect.topleft = (WINDOW_WIDTH - 175, WINDOW_HEIGHT - 150)

        score_text = self.HUD_font.render("Score  " + str(self.score), True, WHITE)
        score_rect = score_text.get_rect()
        score_rect.topleft = (WINDOW_WIDTH - 310, WINDOW_HEIGHT - 115)

        health_text = self.HUD_font.render("Health  " + str(self.player.health), True, WHITE)
        health_rect = health_text.get_rect()
        health_rect.topleft = (WINDOW_WIDTH - 175, WINDOW_HEIGHT - 115)

        bonus_text = self.title_font.render("Bonus  " + str(self.bonus_time), True, MAUVE)
        bonus_rect = bonus_text.get_rect()
        bonus_rect.center = (WINDOW_WIDTH // 2 + 8, WINDOW_HEIGHT // 7)

        #Draw the HUD
        display_surface.blit(title_text, title_rect)
        display_surface.blit(round_text, round_rect)
        display_surface.blit(lives_text, lives_rect)
        display_surface.blit(score_text, score_rect)
        display_surface.blit(health_text, health_rect)
        display_surface.blit(bonus_text, bonus_rect)


    def check_collisions(self):
        """Check collisions that affect gameplay"""

        #see if any cilantro in the cilantro group hit a tamale in the tamale group
        collision_dict = pygame.sprite.groupcollide(self.cilantro_group, self.tamale_group, True, False)
        if collision_dict:
            for tamales in collision_dict.values():
                for tamale in tamales:
                    tamale.is_cool = True
                    tamale.animate_cool = True

        #See if player collided with a stuffer
        if pygame.sprite.spritecollide(self.player, self.stuffer_group, True):
            self.player.pickup_sound.play()
            self.score += 1
 
        #See if player collided with a hot tamale
        collision_list = pygame.sprite.spritecollide(self.player, self.tamale_group, False)
        if collision_list:
            for tamale in collision_list:
                #Only incur damage if the tamale has not been neutralized
                if not tamale.is_cool:
                    if self.player.health > 0:
                        self.player.health -= 1
                    self.player.hit_sound.play()
                    #Move the player to not continuously take damage
                    self.player.position.x -= 10*tamale.direction
                    self.player.rect.bottomleft = self.player.position
    
        #During the happy fiesta, see if senor collided with senorita
        if self.mood == "happy":
            collision_dict = pygame.sprite.groupcollide(self.senor_group, self.senorita_group, False, False)
            if collision_dict:
                pygame.mixer.music.stop()
                self.scream.play()
                self.freeze_game = True
                for senor in self.senor_group:
                    senor.is_dead = True
                    senor.animate_death = True

                    #Change walking and climbing sprites

                    senor.walk_right_sprites.clear()
                    senor.walk_right_sprites.append(pygame.transform.scale(pygame.image.load("images/senor/dead/walking/walk0.png"), (72,72)))
                    senor.walk_right_sprites.append(pygame.transform.scale(pygame.image.load("images/senor/dead/walking/walk1.png"), (72,72)))
                    senor.walk_right_sprites.append(pygame.transform.scale(pygame.image.load("images/senor/dead/walking/walk2.png"), (72,72)))
                    senor.walk_right_sprites.append(pygame.transform.scale(pygame.image.load("images/senor/dead/walking/walk3.png"), (72,72)))
                    senor.walk_right_sprites.append(pygame.transform.scale(pygame.image.load("images/senor/dead/walking/walk4.png"), (72,72)))
                    senor.walk_right_sprites.append(pygame.transform.scale(pygame.image.load("images/senor/dead/walking/walk5.png"), (72,72)))
                    senor.walk_right_sprites.append(pygame.transform.scale(pygame.image.load("images/senor/dead/walking/walk6.png"), (72,72)))
                    senor.walk_right_sprites.append(pygame.transform.scale(pygame.image.load("images/senor/dead/walking/walk7.png"), (72,72)))
                    senor.walk_right_sprites.append(pygame.transform.scale(pygame.image.load("images/senor/dead/walking/walk8.png"), (72,72)))
                    senor.walk_right_sprites.append(pygame.transform.scale(pygame.image.load("images/senor/dead/walking/walk9.png"), (72,72)))
                    senor.walk_left_sprites.clear()
                    for sprite in senor.walk_right_sprites:
                        senor.walk_left_sprites.append(pygame.transform.flip(sprite, True, False))

                    senor.climb_sprites.clear()        
                    senor.climb_sprites.append(pygame.transform.scale(pygame.image.load("images/senor/dead/climbing/climb0.png"), (72,72)))
                    senor.climb_sprites.append(pygame.transform.scale(pygame.image.load("images/senor/dead/climbing/climb1.png"), (72,72)))
                    senor.climb_sprites.append(pygame.transform.scale(pygame.image.load("images/senor/dead/climbing/climb2.png"), (72,72)))
                    senor.climb_sprites.append(pygame.transform.scale(pygame.image.load("images/senor/dead/climbing/climb3.png"), (72,72)))
                    senor.climb_sprites.append(pygame.transform.scale(pygame.image.load("images/senor/dead/climbing/climb4.png"), (72,72)))
                    senor.climb_sprites.append(pygame.transform.scale(pygame.image.load("images/senor/dead/climbing/climb5.png"), (72,72)))
                    senor.climb_sprites.append(pygame.transform.scale(pygame.image.load("images/senor/dead/climbing/climb6.png"), (72,72)))
                    senor.climb_sprites.append(pygame.transform.scale(pygame.image.load("images/senor/dead/climbing/climb7.png"), (72,72)))
                    senor.climb_sprites.append(pygame.transform.scale(pygame.image.load("images/senor/dead/climbing/climb8.png"), (72,72)))
                    senor.climb_sprites.append(pygame.transform.scale(pygame.image.load("images/senor/dead/climbing/climb9.png"), (72,72)))

                    
                for senorita in self.senorita_group:
                    senorita.is_dead = True
                    senorita.animate_death = True

                    #Change walking and climbing sprites

                    senorita.walk_right_sprites.clear()                    
                    senorita.walk_right_sprites.append(pygame.transform.scale(pygame.image.load("images/senorita/dead/walking/walk0.png"), (72,72)))
                    senorita.walk_right_sprites.append(pygame.transform.scale(pygame.image.load("images/senorita/dead/walking/walk1.png"), (72,72)))
                    senorita.walk_right_sprites.append(pygame.transform.scale(pygame.image.load("images/senorita/dead/walking/walk2.png"), (72,72)))
                    senorita.walk_right_sprites.append(pygame.transform.scale(pygame.image.load("images/senorita/dead/walking/walk3.png"), (72,72)))
                    senorita.walk_right_sprites.append(pygame.transform.scale(pygame.image.load("images/senorita/dead/walking/walk4.png"), (72,72)))
                    senorita.walk_right_sprites.append(pygame.transform.scale(pygame.image.load("images/senorita/dead/walking/walk5.png"), (72,72)))
                    senorita.walk_right_sprites.append(pygame.transform.scale(pygame.image.load("images/senorita/dead/walking/walk6.png"), (72,72)))
                    senorita.walk_right_sprites.append(pygame.transform.scale(pygame.image.load("images/senorita/dead/walking/walk7.png"), (72,72)))
                    senorita.walk_right_sprites.append(pygame.transform.scale(pygame.image.load("images/senorita/dead/walking/walk8.png"), (72,72)))
                    senorita.walk_right_sprites.append(pygame.transform.scale(pygame.image.load("images/senorita/dead/walking/walk9.png"), (72,72)))
                    senorita.walk_left_sprites.clear()
                    for sprite in senorita.walk_right_sprites:
                        senorita.walk_left_sprites.append(pygame.transform.flip(sprite, True, False))

                    senorita.climb_sprites.clear()
                    senorita.climb_sprites.append(pygame.transform.scale(pygame.image.load("images/senorita/dead/climbing/climb00.png"), (72,72)))
                    senorita.climb_sprites.append(pygame.transform.scale(pygame.image.load("images/senorita/dead/climbing/climb01.png"), (72,72)))
                    senorita.climb_sprites.append(pygame.transform.scale(pygame.image.load("images/senorita/dead/climbing/climb02.png"), (72,72)))
                    senorita.climb_sprites.append(pygame.transform.scale(pygame.image.load("images/senorita/dead/climbing/climb03.png"), (72,72)))
                    senorita.climb_sprites.append(pygame.transform.scale(pygame.image.load("images/senorita/dead/climbing/climb04.png"), (72,72)))
                    senorita.climb_sprites.append(pygame.transform.scale(pygame.image.load("images/senorita/dead/climbing/climb05.png"), (72,72)))
                    senorita.climb_sprites.append(pygame.transform.scale(pygame.image.load("images/senorita/dead/climbing/climb06.png"), (72,72)))
                    senorita.climb_sprites.append(pygame.transform.scale(pygame.image.load("images/senorita/dead/climbing/climb07.png"), (72,72)))
                    senorita.climb_sprites.append(pygame.transform.scale(pygame.image.load("images/senorita/dead/climbing/climb08.png"), (72,72)))
                    senorita.climb_sprites.append(pygame.transform.scale(pygame.image.load("images/senorita/dead/climbing/climb09.png"), (72,72)))
                    senorita.climb_sprites.append(pygame.transform.scale(pygame.image.load("images/senorita/dead/climbing/climb10.png"), (72,72)))
                    senorita.climb_sprites.append(pygame.transform.scale(pygame.image.load("images/senorita/dead/climbing/climb11.png"), (72,72)))
                    senorita.climb_sprites.append(pygame.transform.scale(pygame.image.load("images/senorita/dead/climbing/climb12.png"), (72,72)))
                    senorita.climb_sprites.append(pygame.transform.scale(pygame.image.load("images/senorita/dead/climbing/climb13.png"), (72,72)))
                    senorita.climb_sprites.append(pygame.transform.scale(pygame.image.load("images/senorita/dead/climbing/climb14.png"), (72,72)))
                    senorita.climb_sprites.append(pygame.transform.scale(pygame.image.load("images/senorita/dead/climbing/climb15.png"), (72,72)))
                    senorita.climb_sprites.append(pygame.transform.scale(pygame.image.load("images/senorita/dead/climbing/climb16.png"), (72,72)))
                    senorita.climb_sprites.append(pygame.transform.scale(pygame.image.load("images/senorita/dead/climbing/climb17.png"), (72,72)))

                self.mood_swing()

        #See if a player collided with a turned senor and/or senorita
        else:
            if not self.freeze_game:
                collision_dead = pygame.sprite.spritecollide(self.player, self.senor_group, False) or pygame.sprite.spritecollide(self.player, self.senorita_group, False)
                if collision_dead:
                    self.player.animate_explode = True
                     

    def check_round_completion(self):
        """Check if the player exploded or collected all available items"""
        #If the player exploded, give a lag time before repeating the round with no fanfare
        if self.player.animate_explode:
            self.player.explode_count += 1
            if self.player.explode_count % FPS == 0:
                self.player.animate_explode = False
                self.player.lives -= 1
                self.player.explode_count = 0    
                self.start_new_round(0)

        #If the stuffer group is empty, you've completed the round!
        if not (self.stuffer_group):
            self.score += self.bonus_time
            if self.round_number > 0:
                if self.mood == "happy":
                    dead_bonus = 0
                    self.pause_game(self.pause_happy_sound, "The Pinata is stuffed!", "Bonus Time " + str(self.bonus_time) + " added to score.  Press Enter to start new fiesta!")
                else:
                    dead_bonus = self.round_number * 10
                    self.pause_game(self.pause_dead_sound, "The Pinata is stuffed and survived the Dead!", "Bonus Time " + str(self.bonus_time) + " added to score, and " + str(dead_bonus) + " added to health.  Press Enter to start new fiesta!")
            else:
                dead_bonus = 0
            self.round_number += 1
            self.start_new_round(dead_bonus)


    def check_game_over(self):
        """Check to see if the player lost the game"""
        if self.player.lives <= 0:
            pygame.mixer.music.stop()
            self.pause_game(None, "GAME OVER", "Final Score " + str(self.score) + " at Round " + str(self.round_number) + ".  Press Enter to play a new game...")
            self.reset_game()


    def point_hits_mask(self, x, y, group):
        for sprite in group:
            if sprite.rect.collidepoint(x, y):
                local_x = x - sprite.rect.left
                local_y = y - sprite.rect.top
                if sprite.mask.get_at((int(local_x), int(local_y))):
                    return sprite
        return None

    def start_new_round(self, dead_bonus):
        """Start a new fiesta"""
        if self.mood == "dead":
            pygame.mixer.music.stop()
            pygame.mixer.music.load("sounds/music_happy.wav")
            pygame.mixer.music.play(-1, 0.0)
        else:
            pygame.mixer.music.unpause()

        #Update bonus time back and reward player health with any previous round's dead survival bonus points
        self.mood = "happy"
        self.frame_count = 0
        self.bonus_time = self.STARTING_BONUS_TIME
        self.player.health = self.player.STARTING_HEALTH + dead_bonus

        self.player.reset()
        self.stuffer_group.empty()
        self.tamale_group.empty()
        self.senor_group.empty()
        self.senorita_group.empty()
        self.tile_group.empty()
        self.platform_group.empty()
        self.ladder_group.empty()

        self.load_bg("images/backgrounds/background" + self.mood + ".png")

        #Loop through the 38 lists (rows) in the tile map (i moves us down the map)
        for i in range(len(self.tile_map)):
            #Loop through the 58 elements in a given list (cols) (j moves us across the map)
            for j in range(len(self.tile_map[i])):
                #Grass tiles
                if self.tile_map[i][j] == 1:
                    Tile(j*25, i*25, self.mood, 1, self.tile_group, self.platform_group)
                elif self.tile_map[i][j] == 2:
                    Tile(j*25, i*25, self.mood, 2, self.tile_group, self.platform_group)
                #Frame tile
                elif self.tile_map[i][j] == 3:
                    Tile(j*25, i*25, self.mood, 3, self.tile_group, self.platform_group)
                #Platform tiles
                elif self.tile_map[i][j] == 4:
                    Tile(j*25, i*25, self.mood, 4, self.tile_group, self.platform_group)
                elif self.tile_map[i][j] == 5:
                    Tile(j*25, i*25, self.mood, 5, self.tile_group, self.platform_group)
                elif self.tile_map[i][j] == 6:
                    Tile(j*25, i*25, self.mood, 6, self.tile_group, self.platform_group)
                elif self.tile_map[i][j] == 7:
                    Tile(j*25, i*25, self.mood, 7, self.tile_group, self.platform_group)
                #Ladder tiles
                elif self.tile_map[i][j] == 8:
                    Tile(j*25, i*25, self.mood, 8, self.tile_group, self.ladder_group)

        #Add 20 stuffers to the stuffer group
        i = 0
        #Assure that given stuffer's center is going to touch a platform or a ladder but not the player
        while i < 20:
            x = random.randint(45, WINDOW_WIDTH - 45)
            y = random.randint(WINDOW_HEIGHT//7, WINDOW_HEIGHT - 45)

            if self.point_hits_mask(x, y, self.ladder_group) or self.point_hits_mask(x, y, self.platform_group):
                stuffer = Stuffer(x, y, self.platform_group, self.ladder_group)
                stuffer_rect = pygame.Rect(x - 38, y - 38, 75, 75)
                if not stuffer_rect.colliderect(self.player.rect):
                    self.stuffer_group.add(stuffer)
                    i += 1

        #Add tamales...quantity is equivalent to the number of whatever round
        #Assure that tamale is going to start at a platform or ladder but far away from the player
        for r in range(self.round_number):
            allclear = True
            while allclear:
                x = random.randint(45, WINDOW_WIDTH - 45)
                y = random.randint(WINDOW_HEIGHT//7, WINDOW_HEIGHT - 45)
                if self.point_hits_mask(x, y, self.ladder_group) or self.point_hits_mask(x, y, self.platform_group):
                    tamale = Tamale(x, y, self.platform_group, self.ladder_group, math.ceil(self.round_number) // 2, math.ceil(self.round_number) // 2 + 5)
                    tamale_rect = pygame.Rect(x - 100, y - 100, 200, 200)
                    if not tamale_rect.colliderect(self.player.rect):
                        self.tamale_group.add(tamale)
                        allclear = False

        #Add senor and senorita but senor far from the player, and senorita far from senor
        allclear = True
        while allclear:
            x = random.randint(45, WINDOW_WIDTH - 45)
            y = random.randint(WINDOW_HEIGHT//7, WINDOW_HEIGHT - 45)
            if self.point_hits_mask(x, y, self.ladder_group) or self.point_hits_mask(x, y, self.platform_group):
                senor = Senor(self.mood, self.round_number, x, y, self.platform_group, self.ladder_group, self.senor_group)
                senor_rect = pygame.Rect(x - 100, y - 100, 200, 200)
                if not senor_rect.colliderect(self.player.rect):
                    self.senor_group.add(senor)
                    allclear = False
        allclear = True
        while allclear:
            x = random.randint(45, WINDOW_WIDTH - 45)
            y = random.randint(WINDOW_HEIGHT//7, WINDOW_HEIGHT - 45)
            if self.point_hits_mask(x, y, self.ladder_group) or self.point_hits_mask(x, y, self.platform_group):
                senorita = Senorita(self.mood, self.round_number, x, y, self.platform_group, self.ladder_group, self.senor_group)
                senorita_rect = pygame.Rect(x - 100, y - 100, 200, 200)
                for senor in self.senor_group:
                    if not senorita_rect.colliderect(senor):
                        self.senorita_group.add(senorita)
                        allclear = False

    def mood_swing(self):
        """Go to the day of the dead"""
        self.mood = "dead"

        #Load in a background image (we must resize)
        self.load_bg("images/backgrounds/background" + self.mood + ".png")

        #Load dead music
        pygame.mixer.music.load("sounds/music_" + self.mood + ".wav")

        #Show dead tiles
        #Loop through the 38 lists (rows) in the tile map (i moves us down the map)
        for i in range(len(self.tile_map)):
            #Loop through the 58 elements in a given list (cols) (j moves us across the map)
            for j in range(len(self.tile_map[i])):
                #Grass tiles
                if self.tile_map[i][j] == 1:
                    Tile(j*25, i*25, self.mood, 1, self.tile_group, self.platform_group)
                elif self.tile_map[i][j] == 2:
                    Tile(j*25, i*25, self.mood, 2, self.tile_group, self.platform_group)
                #Frame tile
                elif self.tile_map[i][j] == 3:
                    Tile(j*25, i*25, self.mood, 3, self.tile_group, self.platform_group)
                #Platform tiles
                elif self.tile_map[i][j] == 4:
                    Tile(j*25, i*25, self.mood, 4, self.tile_group, self.platform_group)
                elif self.tile_map[i][j] == 5:
                    Tile(j*25, i*25, self.mood, 5, self.tile_group, self.platform_group)
                elif self.tile_map[i][j] == 6:
                    Tile(j*25, i*25, self.mood, 6, self.tile_group, self.platform_group)
                elif self.tile_map[i][j] == 7:
                    Tile(j*25, i*25, self.mood, 7, self.tile_group, self.platform_group)
                #Ladder tiles
                elif self.tile_map[i][j] == 8:
                    Tile(j*25, i*25, self.mood, 8, self.tile_group, self.ladder_group)


    def pause_game(self, music, main_text, sub_text):
        """Pause the game"""
        global running

        if self.mood == "happy":
            pygame.mixer.music.pause()
        else:
            pygame.mixer.music.stop()

        #Set colors
        #WHITE = (255, 255, 255)
        #BLACK = (0, 0, 0)
        #MAUVE = (191, 36, 72)
        RED = (255, 0, 0)
        GREEN = (25, 200, 25)

        #Create main pause text
        main_text = self.title_font.render(main_text, True, RED)
        main_rect = main_text.get_rect()
        main_rect.center = (WINDOW_WIDTH//2, WINDOW_HEIGHT//2)

        #Create sub pause text
        sub_text = self.subtitle_font.render(sub_text, True, GREEN)
        sub_rect = sub_text.get_rect()
        sub_rect.center = (WINDOW_WIDTH//2, WINDOW_HEIGHT//2 + 64)

        #Pause the game until user hits Enter or quits
        if music is not None:
            music.play()
            if self.mood == "happy":
                self.load_bg("images/backgrounds/stuffed.png")
            else:
                self.load_bg("images/backgrounds/survived.png")
        else:
            if self.round_number < 1:
                self.load_bg("images/backgrounds/title.png")
            else:
                self.load_bg("images/backgrounds/gameover.png")

        display_surface.blit(self.background_resized_image, self.background_rect)
        display_surface.blit(main_text, main_rect)
        display_surface.blit(sub_text, sub_rect)
        pygame.display.update()

        is_paused = True
        while is_paused:
            for event in pygame.event.get():
                if event.type == pygame.KEYDOWN:
                    #User wants to continue
                    if event.key == pygame.K_RETURN:
                        is_paused = False
                        if self.mood == "happy":
                            pygame.mixer.music.unpause()
                    
                #User wants to quit
                if event.type == pygame.QUIT:
                    is_paused = False
                    running = False
                    pygame.mixer.music.stop()
                    

    def reset_game(self):
        """Reset the game"""
        #Reset game values
        self.score = -50
        self.round_number = 0
        self.frame_count = 0
        self.bonus_time = self.STARTING_BONUS_TIME

        #Reset the player
        self.player.health = self.player.STARTING_HEALTH
        self.player.lives = self.player.STARTING_LIVES
        self.player.reset()

        #Empty sprite groups
        self.tamale_group.empty()
        self.stuffer_group.empty()
        self.tile_group.empty()
        self.cilantro_group.empty()
        self.senor_group.empty()
        self.senorita_group.empty()
        self.ladder_group.empty()
        self.platform_group.empty()

        pygame.mixer.music.play(-1, 0.0)
        

class Tile(pygame.sprite.Sprite):
    """ A class to represent a 25x25 pixel area in our display"""

    def __init__(self, x, y, mood, image_int, main_group, sub_group=""):
        """Initialize the tile"""
        super().__init__()
        #Load in the correct image and add it to the correct sub group
        #Grass tiles
        if image_int == 1:
            self.image = pygame.transform.scale(pygame.image.load(f'images/tiles/{mood}/grassbright.png'), (25, 25))
        elif image_int == 2:
            self.image = pygame.transform.scale(pygame.image.load(f'images/tiles/{mood}/grassdark.png'), (25, 25))
        #Frame tiles
        elif image_int == 3:
            self.image = pygame.transform.scale(pygame.image.load(f'images/tiles/{mood}/frame.png'), (25, 25))
            sub_group.add(self)
        #Platform tiles
        elif image_int == 4:
            self.image = pygame.transform.scale(pygame.image.load(f'images/tiles/{mood}/dirt.png'), (25, 25))
            sub_group.add(self)
        elif image_int == 5:
            self.image = pygame.transform.scale(pygame.image.load(f'images/tiles/{mood}/ledgebright.png'), (25, 25))
            sub_group.add(self)
        elif image_int == 6:
            self.image = pygame.transform.scale(pygame.image.load(f'images/tiles/{mood}/ledgedark.png'), (25, 25))
            sub_group.add(self)
        elif image_int == 7:
            self.image = pygame.transform.scale(pygame.image.load(f'images/tiles/{mood}/brick.png'), (25, 25))
            sub_group.add(self)
        #Ladder tiles
        elif image_int == 8:
            self.image = pygame.transform.scale(pygame.image.load(f'images/tiles/{mood}/ladder.png'), (25, 25))
            sub_group.add(self)

        #Add every tile to the main group
        main_group.add(self)

        #Get the rect of the image and position within the grid
        self.rect = self.image.get_rect()
        self.rect.topleft = (x, y)

        #Create a mask for better player collisions
        self.mask = pygame.mask.from_surface(self.image)

class Player(pygame.sprite.Sprite):
    """ A class the user can control"""

    def __init__(self, x, y, frame_count, cilantro_group, platform_group, ladder_group):
        """Initialize the player"""
        super().__init__()
     
        #Set constant variables
        self.HORIZONTAL_ACCELERATION = 1
        self.HORIZONTAL_FRICTION = 0.15
        self.VERTICAL_ACCELERATION = 0.8 #Gravity
        self.VERTICAL_JUMP_SPEED = 15 #Determines how high the player can jump
        self.STARTING_HEALTH = 100
        self.STARTING_LIVES = 5
     
        #Animation frames
        self.move_right_sprites = []
        self.move_left_sprites = []
        self.idle_right_sprites = []
        self.idle_left_sprites = []
        self.climb_sprites = []
        self.explode_sprites = []

        #Moving
        self.move_right_sprites.append(pygame.transform.scale(pygame.image.load("images/pinata/Walking/PinataWalking1.png"), (50,50)))
        self.move_right_sprites.append(pygame.transform.scale(pygame.image.load("images/pinata/Walking/PinataWalking2.png"), (50,50)))
        self.move_right_sprites.append(pygame.transform.scale(pygame.image.load("images/pinata/Walking/PinataWalking3.png"), (50,50)))
        self.move_right_sprites.append(pygame.transform.scale(pygame.image.load("images/pinata/Walking/PinataWalking4.png"), (50,50)))
        for sprite in self.move_right_sprites:
            self.move_left_sprites.append(pygame.transform.flip(sprite, True, False))

        #Idling
        self.idle_right_sprites.append(pygame.transform.scale(pygame.image.load("images/pinata/Idle/PinataIdle1.png"), (50,50)))
        self.idle_right_sprites.append(pygame.transform.scale(pygame.image.load("images/pinata/Idle/PinataIdle2.png"), (50,50)))
        self.idle_right_sprites.append(pygame.transform.scale(pygame.image.load("images/pinata/Idle/PinataIdle3.png"), (50,50)))
        for sprite in self.idle_right_sprites:
            self.idle_left_sprites.append(pygame.transform.flip(sprite, True, False))

        #Climbing
        self.climb_sprites.append(pygame.transform.scale(pygame.image.load("images/pinata/Climbing/PinataClimb0.png"), (50,50)))
        self.climb_sprites.append(pygame.transform.scale(pygame.image.load("images/pinata/Climbing/PinataClimb1.png"), (50,50)))
        self.climb_sprites.append(pygame.transform.scale(pygame.image.load("images/pinata/Climbing/PinataClimb2.png"), (50,50)))
        self.climb_sprites.append(pygame.transform.scale(pygame.image.load("images/pinata/Climbing/PinataClimb3.png"), (50,50)))
        self.climb_sprites.append(pygame.transform.scale(pygame.image.load("images/pinata/Climbing/PinataClimb4.png"), (50,50)))
        self.climb_sprites.append(pygame.transform.scale(pygame.image.load("images/pinata/Climbing/PinataClimb5.png"), (50,50)))
        self.climb_sprites.append(pygame.transform.scale(pygame.image.load("images/pinata/Climbing/PinataClimb6.png"), (50,50)))
        self.climb_sprites.append(pygame.transform.scale(pygame.image.load("images/pinata/Climbing/PinataClimb7.png"), (50,50)))
        self.climb_sprites.append(pygame.transform.scale(pygame.image.load("images/pinata/Climbing/PinataClimb8.png"), (50,50)))
        self.climb_sprites.append(pygame.transform.scale(pygame.image.load("images/pinata/Climbing/PinataClimb9.png"), (50,50)))
    
        #Exploding
        self.explode_sprites.append(pygame.transform.scale(pygame.image.load("images/pinata/Destroy/Explode1.png"), (50,50)))
        self.explode_sprites.append(pygame.transform.scale(pygame.image.load("images/pinata/Destroy/Explode2.png"), (50,50)))
        self.explode_sprites.append(pygame.transform.scale(pygame.image.load("images/pinata/Destroy/Explode3.png"), (50,50)))
        self.explode_sprites.append(pygame.transform.scale(pygame.image.load("images/pinata/Destroy/Explode4.png"), (50,50)))
        self.explode_sprites.append(pygame.transform.scale(pygame.image.load("images/pinata/Destroy/Explode5.png"), (50,50)))
        self.explode_sprites.append(pygame.transform.scale(pygame.image.load("images/pinata/Destroy/Explode6.png"), (50,50)))

        #Load image and get rect
        self.current_sprite = 0
        self.image = self.idle_right_sprites[self.current_sprite]
        self.rect = self.image.get_rect()
        self.rect.bottomleft = (x,y)

        #Attach sprite groups
        self.cilantro_group = cilantro_group
        self.platform_group = platform_group
        self.ladder_group = ladder_group

        #Explosion variables
        self.animate_explode = False
        self.explode_count = 0

        #Load sounds
        self.jump_sound = pygame.mixer.Sound("sounds/jump.wav")
        self.climb_sound = pygame.mixer.Sound("sounds/ladder.wav")
        self.climb_sound.set_volume(0.5)
        self.pickup_sound = pygame.mixer.Sound("sounds/pickup.wav")
        self.hit_sound = pygame.mixer.Sound("sounds/uhoh.wav")
        self.explode_sound = pygame.mixer.Sound("sounds/explosion.wav")
        self.shake = pygame.mixer.Sound("sounds/cilantro.wav")

        #Kinematics vectors
        self.position = vector(x, y)
        self.velocity = vector(0, 0)
        self.acceleration = vector(0, self.VERTICAL_ACCELERATION)

        #Set initial player values
        self.starting_x = x
        self.starting_y = y
        self.health = self.STARTING_HEALTH
        self.lives = self.STARTING_LIVES

        self.mask = pygame.mask.from_surface(self.image)
                
        
    def update(self, frame_count, events):
        """Update the player"""
        self.health_check()
        self.move(frame_count, events)
        self.check_collisions()
        self.check_animations()
        #Update the player's mask
        self.mask = pygame.mask.from_surface(self.image)


    def health_check(self):
        """Check to see if player got too burnt"""
        if self.health <= 0:
            self.animate_explode = True


    def move(self, frame_count, events):

        if self.animate_explode:
            return

        """Move the player"""
        #Set the acceleration vector
        self.acceleration = vector(0, self.VERTICAL_ACCELERATION)

        #If the user is pressing a key, set the x and/or y component of the acceleration to be non-zero
        speed = 5
        keys = pygame.key.get_pressed()

        is_ladder_above = False
        is_ladder_below = False

        self.rect.y -= 5
        is_ladder_above = pygame.sprite.spritecollide(self, self.ladder_group, False, pygame.sprite.collide_mask)
        self.rect.y += 10
        is_ladder_below = pygame.sprite.spritecollide(self, self.ladder_group, False, pygame.sprite.collide_mask)
        self.rect.y -= 5

        if is_ladder_above:
            if is_ladder_below:
                if keys[pygame.K_x]:
                    if frame_count % 10 == 0:
                        self.climb_sound.play()
                    self.velocity.y = speed
                elif keys[pygame.K_e]:
                    if frame_count % 10 == 0:
                        self.climb_sound.play()
                    self.velocity.y = -speed
                else:
                    self.velocity.y = 0

            elif not(keys[pygame.K_e] and keys[pygame.K_x]):
                if frame_count % 10 == 0:
                    self.climb_sound.play()
                self.velocity.y = speed
      
        elif is_ladder_below:
            if keys[pygame.K_x]:
                if frame_count % 10 == 0:
                    self.climb_sound.play()
                self.velocity.y = speed
            else:
                self.velocity.y = 0

        if keys[pygame.K_a]:
            self.acceleration.x = -self.HORIZONTAL_ACCELERATION
            self.animate(self.move_left_sprites, .5)
        elif keys[pygame.K_f]:
            self.acceleration.x = self.HORIZONTAL_ACCELERATION
            self.animate(self.move_right_sprites, .5)
        else:
            if abs(self.velocity.x) < 0.1:
                #idle
                if self.velocity.x >= 0:
                    self.animate(self.idle_right_sprites, .5)
                else:
                    self.animate(self.idle_left_sprites, .5)


        #Calculate new kinematics values: vector math
        self.acceleration.x -= self.velocity.x*self.HORIZONTAL_FRICTION
        self.velocity += self.acceleration
        self.position += self.velocity + 0.5*self.acceleration

        #Update rect based on kinematic calculations and add wrap around movement taking into account the frame
        if self.position.x < 45:
            self.position.x = WINDOW_WIDTH - 90
        elif self.position.x + 90 > WINDOW_WIDTH:
            self.position.x = 45

        #Reposition if pinata "falls" out of frame
        if self.position.y > WINDOW_HEIGHT:
            self.position.y = WINDOW_HEIGHT - 5

        self.rect.bottomleft = self.position



    def check_collisions(self):
        """Check for collisions with platforms and ladders"""
        #Collision check between player and platforms when falling
        if self.velocity.y > 0:
            collided_platforms = pygame.sprite.spritecollide(self, self.platform_group, False, pygame.sprite.collide_mask)
            if collided_platforms:
                self.position.y = collided_platforms[0].rect.top + 5
                self.velocity.y = 0

        #Collision check between player and platform if jumping up
        if self.velocity.y < 0:
            collided_platforms = pygame.sprite.spritecollide(self, self.platform_group, False, pygame.sprite.collide_mask)
            if collided_platforms:
                self.velocity.y = 0
                while pygame.sprite.spritecollide(self, self.platform_group, False):
                    self.position.y += 1
                    self.rect.bottomleft = self.position

        #Collision check between player and ladders
        collided_ladders = pygame.sprite.spritecollide(self, self.ladder_group, False, pygame.sprite.collide_mask)
        if collided_ladders:
            self.animate(self.climb_sprites, .5)
            self.VERTICAL_ACCELERATION = 0
        else:
            self.VERTICAL_ACCELERATION = 0.8 #Bring back gravity
            
            
    def check_animations(self):
        """Check to see if explode animations should run"""
        #Animate the player death
        if self.animate_explode:
            self.explode_sound.play()
            self.animate(self.explode_sprites, .0009)
                

    def jump(self):
        """Jump upwards if on a platform"""
        #Only jump if on a platform
        if pygame.sprite.spritecollide(self, self.platform_group, False):
            self.jump_sound.play()
            self.velocity.y = -self.VERTICAL_JUMP_SPEED

    def fire(self, direction):
        """'Fire' cilantro"""

        # Do not fire if no direction
        if direction == (0,0):
            return

        self.shake.play()

        Cilantro(self.rect.centerx, self.rect.centery, direction, self.cilantro_group, self)


    def reset(self):
        """Reset the player's position"""
        self.velocity = vector(0,0)
        self.position = vector(self.starting_x, self.starting_y)
        self.rect.bottomleft = self.position

    def animate(self, sprite_list, speed):
        """Animate the player's actions"""
        if self.current_sprite < len(sprite_list) - 1:
            self.current_sprite += speed
        else:
            self.current_sprite = 0
            #End the explode animation
            #if self.animate_explode:
            #self.current_sprite = len(sprite_list) - 1

        self.image = sprite_list[int(self.current_sprite)]


class Cilantro(pygame.sprite.Sprite):
    """Cilantro launched by the player"""

    def __init__(self, x, y, direction, cilantro_group, player):
        super().__init__()

        self.VELOCITY = 10
        self.RANGE = 50  # how far the cilantro can go
        self.DELAY = 25  # how far the cilantro can fester

        # Load sprites
        self.cilantro_sprites = [
            pygame.transform.scale(pygame.image.load("images/cilantro/cilantro1.png"), (32, 32)),
            pygame.transform.scale(pygame.image.load("images/cilantro/cilantro2.png"), (32, 32)),
            pygame.transform.scale(pygame.image.load("images/cilantro/cilantro3.png"), (32, 32)),
        ]

        self.current_sprite = 0
        self.image = self.cilantro_sprites[self.current_sprite]

        # Position (this is the single source of truth)
        self.position = pygame.math.Vector2(x, y)
        self.rect = self.image.get_rect(center=(x, y))

        # Direction → velocity
        self.velocity = pygame.math.Vector2(direction)
        if self.velocity.length() != 0:
            self.velocity = self.velocity.normalize() * self.VELOCITY

        # Range tracking and delay
        self.distance_traveled = 0
        self.count_delay = 0
        self.active = True

        cilantro_group.add(self)

    def update(self):
        self.animate(self.cilantro_sprites, 0.25)
        self.move()

    def animate(self, sprite_list, speed):
        self.current_sprite += speed
        if self.current_sprite >= len(sprite_list):
            self.current_sprite = 0
        self.image = sprite_list[int(self.current_sprite)]

    def move(self):
        sprite_width = self.rect.width

        # wraparound (horizontal only)
        left_bound = 45 - sprite_width / 2
        right_bound = WINDOW_WIDTH - 45 + sprite_width / 2

        if self.active:
            # move and track distance properly (this survives wraparound)
            self.position += self.velocity
            self.distance_traveled += self.velocity.length()

            # stop condition
            if self.distance_traveled >= self.RANGE:
                self.active = False

        else:
            # stopped, just animate and wait
            self.count_delay += 1
            if self.count_delay >= self.DELAY:
                self.kill()

        # wrap still applies
        if self.position.x < left_bound:
            self.position.x = right_bound
        elif self.position.x > right_bound:
            self.position.x = left_bound

        self.rect.center = self.position


class Tamale(pygame.sprite.Sprite):
    """An enemy class that moves across the screen"""

    def __init__(self, x, y, platform_group, ladder_group, min_speed, max_speed):
        """Initialize the tamale"""
        super().__init__()

        #Set constant variables
        self.VERTICAL_ACCELERATION = 3 #Gravity
        self.RISE_TIME = 2

        self.ladder_lock_timer = 0

        #Animation frames

        #Walking
        self.walk_right_sprites = []
        self.walk_left_sprites = []

        #Climbing
        self.climb_sprites = []

        #Cooling
        self.cool_right_sprites = []
        self.cool_left_sprites = []

        #Warming
        self.rise_right_sprites = []
        self.rise_left_sprites = []

        #Walking
        self.walk_left_sprites.append(pygame.transform.scale(pygame.image.load("images/tamales/hot/walking/walk00.png"), (64,64)))
        self.walk_left_sprites.append(pygame.transform.scale(pygame.image.load("images/tamales/hot/walking/walk01.png"), (64,64)))
        self.walk_left_sprites.append(pygame.transform.scale(pygame.image.load("images/tamales/hot/walking/walk02.png"), (64,64)))
        self.walk_left_sprites.append(pygame.transform.scale(pygame.image.load("images/tamales/hot/walking/walk03.png"), (64,64)))
        self.walk_left_sprites.append(pygame.transform.scale(pygame.image.load("images/tamales/hot/walking/walk04.png"), (64,64)))
        self.walk_left_sprites.append(pygame.transform.scale(pygame.image.load("images/tamales/hot/walking/walk05.png"), (64,64)))
        self.walk_left_sprites.append(pygame.transform.scale(pygame.image.load("images/tamales/hot/walking/walk06.png"), (64,64)))
        self.walk_left_sprites.append(pygame.transform.scale(pygame.image.load("images/tamales/hot/walking/walk07.png"), (64,64)))
        self.walk_left_sprites.append(pygame.transform.scale(pygame.image.load("images/tamales/hot/walking/walk08.png"), (64,64)))
        self.walk_left_sprites.append(pygame.transform.scale(pygame.image.load("images/tamales/hot/walking/walk09.png"), (64,64)))
        self.walk_left_sprites.append(pygame.transform.scale(pygame.image.load("images/tamales/hot/walking/walk10.png"), (64,64)))
        self.walk_left_sprites.append(pygame.transform.scale(pygame.image.load("images/tamales/hot/walking/walk11.png"), (64,64)))
        self.walk_left_sprites.append(pygame.transform.scale(pygame.image.load("images/tamales/hot/walking/walk12.png"), (64,64)))
        self.walk_left_sprites.append(pygame.transform.scale(pygame.image.load("images/tamales/hot/walking/walk13.png"), (64,64)))
        self.walk_left_sprites.append(pygame.transform.scale(pygame.image.load("images/tamales/hot/walking/walk14.png"), (64,64)))
        self.walk_left_sprites.append(pygame.transform.scale(pygame.image.load("images/tamales/hot/walking/walk15.png"), (64,64)))
        self.walk_left_sprites.append(pygame.transform.scale(pygame.image.load("images/tamales/hot/walking/walk16.png"), (64,64)))
        self.walk_left_sprites.append(pygame.transform.scale(pygame.image.load("images/tamales/hot/walking/walk17.png"), (64,64)))
        self.walk_left_sprites.append(pygame.transform.scale(pygame.image.load("images/tamales/hot/walking/walk18.png"), (64,64)))
        self.walk_left_sprites.append(pygame.transform.scale(pygame.image.load("images/tamales/hot/walking/walk19.png"), (64,64)))
        self.walk_left_sprites.append(pygame.transform.scale(pygame.image.load("images/tamales/hot/walking/walk20.png"), (64,64)))
        self.walk_left_sprites.append(pygame.transform.scale(pygame.image.load("images/tamales/hot/walking/walk21.png"), (64,64)))
        self.walk_left_sprites.append(pygame.transform.scale(pygame.image.load("images/tamales/hot/walking/walk22.png"), (64,64)))
        self.walk_left_sprites.append(pygame.transform.scale(pygame.image.load("images/tamales/hot/walking/walk23.png"), (64,64)))
        self.walk_left_sprites.append(pygame.transform.scale(pygame.image.load("images/tamales/hot/walking/walk24.png"), (64,64)))
        self.walk_left_sprites.append(pygame.transform.scale(pygame.image.load("images/tamales/hot/walking/walk25.png"), (64,64)))
        self.walk_left_sprites.append(pygame.transform.scale(pygame.image.load("images/tamales/hot/walking/walk26.png"), (64,64)))
        self.walk_left_sprites.append(pygame.transform.scale(pygame.image.load("images/tamales/hot/walking/walk27.png"), (64,64)))
        self.walk_left_sprites.append(pygame.transform.scale(pygame.image.load("images/tamales/hot/walking/walk28.png"), (64,64)))
        self.walk_left_sprites.append(pygame.transform.scale(pygame.image.load("images/tamales/hot/walking/walk29.png"), (64,64)))
        self.walk_left_sprites.append(pygame.transform.scale(pygame.image.load("images/tamales/hot/walking/walk30.png"), (64,64)))
        self.walk_left_sprites.append(pygame.transform.scale(pygame.image.load("images/tamales/hot/walking/walk31.png"), (64,64)))
        self.walk_left_sprites.append(pygame.transform.scale(pygame.image.load("images/tamales/hot/walking/walk32.png"), (64,64)))
        self.walk_left_sprites.append(pygame.transform.scale(pygame.image.load("images/tamales/hot/walking/walk33.png"), (64,64)))
        self.walk_left_sprites.append(pygame.transform.scale(pygame.image.load("images/tamales/hot/walking/walk34.png"), (64,64)))
        self.walk_left_sprites.append(pygame.transform.scale(pygame.image.load("images/tamales/hot/walking/walk35.png"), (64,64)))
        self.walk_left_sprites.append(pygame.transform.scale(pygame.image.load("images/tamales/hot/walking/walk36.png"), (64,64)))
        self.walk_left_sprites.append(pygame.transform.scale(pygame.image.load("images/tamales/hot/walking/walk37.png"), (64,64)))
        self.walk_left_sprites.append(pygame.transform.scale(pygame.image.load("images/tamales/hot/walking/walk38.png"), (64,64)))
        self.walk_left_sprites.append(pygame.transform.scale(pygame.image.load("images/tamales/hot/walking/walk39.png"), (64,64)))
        self.walk_left_sprites.append(pygame.transform.scale(pygame.image.load("images/tamales/hot/walking/walk40.png"), (64,64)))
        self.walk_left_sprites.append(pygame.transform.scale(pygame.image.load("images/tamales/hot/walking/walk41.png"), (64,64)))
        self.walk_left_sprites.append(pygame.transform.scale(pygame.image.load("images/tamales/hot/walking/walk42.png"), (64,64)))
        self.walk_left_sprites.append(pygame.transform.scale(pygame.image.load("images/tamales/hot/walking/walk43.png"), (64,64)))
        for sprite in self.walk_left_sprites:
            self.walk_right_sprites.append(pygame.transform.flip(sprite, True, False))

        #Climbing
        self.climb_sprites.append(pygame.transform.scale(pygame.image.load("images/tamales/hot/climbing/climb00.png"), (64,64)))
        self.climb_sprites.append(pygame.transform.scale(pygame.image.load("images/tamales/hot/climbing/climb01.png"), (64,64)))
        self.climb_sprites.append(pygame.transform.scale(pygame.image.load("images/tamales/hot/climbing/climb02.png"), (64,64)))
        self.climb_sprites.append(pygame.transform.scale(pygame.image.load("images/tamales/hot/climbing/climb03.png"), (64,64)))
        self.climb_sprites.append(pygame.transform.scale(pygame.image.load("images/tamales/hot/climbing/climb04.png"), (64,64)))
        self.climb_sprites.append(pygame.transform.scale(pygame.image.load("images/tamales/hot/climbing/climb05.png"), (64,64)))
        self.climb_sprites.append(pygame.transform.scale(pygame.image.load("images/tamales/hot/climbing/climb06.png"), (64,64)))
        self.climb_sprites.append(pygame.transform.scale(pygame.image.load("images/tamales/hot/climbing/climb07.png"), (64,64)))
        self.climb_sprites.append(pygame.transform.scale(pygame.image.load("images/tamales/hot/climbing/climb08.png"), (64,64)))
        self.climb_sprites.append(pygame.transform.scale(pygame.image.load("images/tamales/hot/climbing/climb09.png"), (64,64)))
        self.climb_sprites.append(pygame.transform.scale(pygame.image.load("images/tamales/hot/climbing/climb10.png"), (64,64)))
        self.climb_sprites.append(pygame.transform.scale(pygame.image.load("images/tamales/hot/climbing/climb11.png"), (64,64)))
        self.climb_sprites.append(pygame.transform.scale(pygame.image.load("images/tamales/hot/climbing/climb12.png"), (64,64)))
        self.climb_sprites.append(pygame.transform.scale(pygame.image.load("images/tamales/hot/climbing/climb13.png"), (64,64)))
        self.climb_sprites.append(pygame.transform.scale(pygame.image.load("images/tamales/hot/climbing/climb14.png"), (64,64)))
        self.climb_sprites.append(pygame.transform.scale(pygame.image.load("images/tamales/hot/climbing/climb15.png"), (64,64)))
        self.climb_sprites.append(pygame.transform.scale(pygame.image.load("images/tamales/hot/climbing/climb16.png"), (64,64)))
        self.climb_sprites.append(pygame.transform.scale(pygame.image.load("images/tamales/hot/climbing/climb17.png"), (64,64)))
        self.climb_sprites.append(pygame.transform.scale(pygame.image.load("images/tamales/hot/climbing/climb18.png"), (64,64)))
    
        #Cooling
        self.cool_left_sprites.append(pygame.transform.scale(pygame.image.load("images/tamales/cool/cool0.png"), (64,64)))
        self.cool_left_sprites.append(pygame.transform.scale(pygame.image.load("images/tamales/cool/cool1.png"), (64,64)))
        self.cool_left_sprites.append(pygame.transform.scale(pygame.image.load("images/tamales/cool/cool2.png"), (64,64)))
        self.cool_left_sprites.append(pygame.transform.scale(pygame.image.load("images/tamales/cool/cool3.png"), (64,64)))
        self.cool_left_sprites.append(pygame.transform.scale(pygame.image.load("images/tamales/cool/cool4.png"), (64,64)))
        self.cool_left_sprites.append(pygame.transform.scale(pygame.image.load("images/tamales/cool/cool5.png"), (64,64)))
        for sprite in self.cool_left_sprites:
            self.cool_right_sprites.append(pygame.transform.flip(sprite, True, False))

        #Rising                
        self.rise_left_sprites.append(pygame.transform.scale(pygame.image.load("images/tamales/cool/cool5.png"), (64,64)))
        self.rise_left_sprites.append(pygame.transform.scale(pygame.image.load("images/tamales/cool/cool4.png"), (64,64)))
        self.rise_left_sprites.append(pygame.transform.scale(pygame.image.load("images/tamales/cool/cool3.png"), (64,64)))
        self.rise_left_sprites.append(pygame.transform.scale(pygame.image.load("images/tamales/cool/cool2.png"), (64,64)))
        self.rise_left_sprites.append(pygame.transform.scale(pygame.image.load("images/tamales/cool/cool1.png"), (64,64)))
        self.rise_left_sprites.append(pygame.transform.scale(pygame.image.load("images/tamales/cool/cool0.png"), (64,64)))
        for sprite in self.rise_left_sprites:
            self.rise_right_sprites.append(pygame.transform.flip(sprite, True, False))

        #Load in image and get rect
        self.direction = random.choice([-1, 1])

        self.current_sprite = 0
        if self.direction == -1:
            self.image = self.walk_left_sprites[self.current_sprite]
        else:
            self.image = self.walk_right_sprites[self.current_sprite]

        self.rect = self.image.get_rect()
        self.rect.bottomleft = (x, y)
        self.mask = pygame.mask.from_surface(self.image)
        self.outline = self.mask.outline()

        #Attach sprite groups
        self.platform_group = platform_group
        self.ladder_group = ladder_group

        #Animation booleans
        self.animate_cool = False
        self.animate_rise = False

        #Kinematics vectors
        self.position = vector(self.rect.x, self.rect.y)
        self.velocity = vector(self.direction*random.randint(min_speed, max_speed), 0)
        self.acceleration = vector(0, self.VERTICAL_ACCELERATION)

        #Initial tamale values
        self.is_cool = False
        self.is_climbing = False
        self.ladder_lock_timer = 0
        self.climb_direction = 0 # -1 up, +1 down
        self.round_time = 0
        self.frame_count = 0
        

    def update(self, round_number):
        """Update the tamale"""
        self.move(round_number)
        self.check_collisions()
        self.check_animations()

        #Determine when a cooled tamale should warm back up
        if self.is_cool:
            self.frame_count += 1
            if self.frame_count % FPS == 0:
                self.round_time += 1
                if self.round_time == self.RISE_TIME:
                    self.animate_rise = True
                    #When the tamale got cooled off, the image was kept as the last image
                    #When it rises, we want to start at index 0 of our rise_sprite lists
                    self.current_sprite = 0
        

    def move(self, round_number):

        if self.ladder_lock_timer > 0:
            self.ladder_lock_timer -= 1
        """Move the tamale"""
        if self.is_cool:
            return

        # --- Apply physics ---
        if not self.is_climbing:
            self.velocity += self.acceleration
        else:
            self.velocity.x = 0  # lock horizontal while climbing

        self.position += self.velocity + 0.5 * self.acceleration

        # --- Sync rect to position BEFORE collision checks ---
        self.rect.bottomleft = self.position

        # --- Ladder detection (simple + stable) ---
        ladder_hits = pygame.sprite.spritecollide(self, self.ladder_group, False)

        # --- ENTER ladder (ONLY if not already climbing) ---
        if (
            not self.is_climbing
            and ladder_hits
            and self.ladder_lock_timer == 0
            and self.velocity.y > 0   # 🔑 ONLY allow entry when falling downward
        ):            
            self.is_climbing = True

            ladder = ladder_hits[0]  # pick one ladder tile

            # SNAP horizontally to ladder center
            self.position.x = ladder.rect.centerx - self.rect.width // 2

            self.velocity = vector(0, 0)
            # probe above and below
            test_above = self.rect.move(0, -5)
            test_below = self.rect.move(0, 5)

            ladder_above = any(l.rect.colliderect(test_above) for l in self.ladder_group)
            ladder_below = any(l.rect.colliderect(test_below) for l in self.ladder_group)

            if ladder_above:
                self.climb_direction = -1
            elif ladder_below:
                self.climb_direction = 1
                
        # --- STAY on ladder ---
        if self.is_climbing:
            self.velocity.y = self.climb_direction * math.ceil(round_number) // 2
            self.velocity.x = 0
            self.acceleration.y = 0  # kill gravity
            self.animate(self.climb_sprites, .5)

            # Check if still on ladder AFTER snapping
            ladder_hits = pygame.sprite.spritecollide(self, self.ladder_group, False)

            if not ladder_hits:
                self.is_climbing = False
                self.ladder_lock_timer = 60 - round_number # immunity gets shorter as speed increases per round
                self.acceleration.y = self.VERTICAL_ACCELERATION
                self.direction = random.choice([-1, 1])
                self.velocity = vector(self.direction * (math.ceil(round_number) // 2), 0)
                # push sprite out of ladder bounds
                self.position.y += self.climb_direction * 8
                self.position.x += random.choice([-30, 30])

        else:
            # --- Walking animation ---
            if self.direction == -1:
                self.animate(self.walk_left_sprites, .5)
            else:
                self.animate(self.walk_right_sprites, .5)

        # --- Screen wrap ---
        if self.position.x < 45:
            self.position.x = WINDOW_WIDTH - 90
        elif self.position.x + 90 > WINDOW_WIDTH:
            self.position.x = 45

        self.rect.bottomleft = self.position


    def check_collisions(self):
        """Check for collisions with platforms"""
        #Collision check between tamale and platforms when falling
        if self.velocity.y > 0:
            collided_platforms = pygame.sprite.spritecollide(self, self.platform_group, False, pygame.sprite.collide_mask)
            if collided_platforms:
                self.position.y = collided_platforms[0].rect.top + 5
                self.velocity.y = 0

 


    def check_animations(self):
        """Check to see if cooldown/warmup animations should run"""
        #Animate the tamale cooldown
        if self.animate_cool:
            if self.direction == 1:
                self.animate(self.cool_right_sprites, .009)
            else:
                self.animate(self.cool_left_sprites, .009)

        #Animate the tamale warmup
        if self.animate_rise:
            if self.direction == 1:
                self.animate(self.rise_right_sprites, .009)
            else:
                self.animate(self.rise_left_sprites, .009)


    def animate(self, sprite_list, speed):
        """Animate the tamale's actions"""
        if self.current_sprite < len(sprite_list) - 1:
            self.current_sprite += speed
        else:
            self.current_sprite = 0
            #End the cool animation
            if self.animate_cool:
                self.current_sprite = len(sprite_list) - 1
                self.animate_cool = False
            #End the rise animation
            if self.animate_rise:
                self.animate_rise = False
                self.is_cool = False
                self.frame_count = 0
                self.round_time = 0

        self.image = sprite_list[int(self.current_sprite)]


class Senor(pygame.sprite.Sprite):
    """A potential enemy class that moves across the screen.  Senors also let the game know when to unfreeze."""

    def __init__(self, mood, round_number, x, y, platform_group, ladder_group, senorita_group):
        """Initialize senor"""
        super().__init__()

        #Set constant variables
        self.VERTICAL_ACCELERATION = 3 #Gravity
        self.RISE_TIME = 1

        self.mood = mood
        self.freeze_flag = False
        self.ladder_lock_timer = 0

        #Animation frames
        self.walk_right_sprites = []
        self.walk_left_sprites = []
        self.climb_sprites = []
        self.die_right_sprites = []
        self.die_left_sprites = []
        self.rise_right_sprites = []
        self.rise_left_sprites = []

        #Walking
        self.walk_right_sprites.append(pygame.transform.scale(pygame.image.load("images/senor/happy/walking/walk0.png"), (72,72)))
        self.walk_right_sprites.append(pygame.transform.scale(pygame.image.load("images/senor/happy/walking/walk1.png"), (72,72)))
        self.walk_right_sprites.append(pygame.transform.scale(pygame.image.load("images/senor/happy/walking/walk2.png"), (72,72)))
        self.walk_right_sprites.append(pygame.transform.scale(pygame.image.load("images/senor/happy/walking/walk3.png"), (72,72)))
        self.walk_right_sprites.append(pygame.transform.scale(pygame.image.load("images/senor/happy/walking/walk4.png"), (72,72)))
        self.walk_right_sprites.append(pygame.transform.scale(pygame.image.load("images/senor/happy/walking/walk5.png"), (72,72)))
        self.walk_right_sprites.append(pygame.transform.scale(pygame.image.load("images/senor/happy/walking/walk6.png"), (72,72)))
        self.walk_right_sprites.append(pygame.transform.scale(pygame.image.load("images/senor/happy/walking/walk7.png"), (72,72)))
        self.walk_right_sprites.append(pygame.transform.scale(pygame.image.load("images/senor/happy/walking/walk8.png"), (72,72)))
        self.walk_right_sprites.append(pygame.transform.scale(pygame.image.load("images/senor/happy/walking/walk9.png"), (72,72)))
        for sprite in self.walk_right_sprites:
            self.walk_left_sprites.append(pygame.transform.flip(sprite, True, False))

        #Climbing
        self.climb_sprites.append(pygame.transform.scale(pygame.image.load("images/senor/happy/climbing/climb0.png"), (72,72)))
        self.climb_sprites.append(pygame.transform.scale(pygame.image.load("images/senor/happy/climbing/climb1.png"), (72,72)))
        self.climb_sprites.append(pygame.transform.scale(pygame.image.load("images/senor/happy/climbing/climb2.png"), (72,72)))
        self.climb_sprites.append(pygame.transform.scale(pygame.image.load("images/senor/happy/climbing/climb3.png"), (72,72)))
        self.climb_sprites.append(pygame.transform.scale(pygame.image.load("images/senor/happy/climbing/climb4.png"), (72,72)))
        self.climb_sprites.append(pygame.transform.scale(pygame.image.load("images/senor/happy/climbing/climb5.png"), (72,72)))
        self.climb_sprites.append(pygame.transform.scale(pygame.image.load("images/senor/happy/climbing/climb6.png"), (72,72)))
        self.climb_sprites.append(pygame.transform.scale(pygame.image.load("images/senor/happy/climbing/climb7.png"), (72,72)))

        #Dying
        self.die_right_sprites.append(pygame.transform.scale(pygame.image.load("images/senor/happy/dying/die0.png"), (72,72)))
        self.die_right_sprites.append(pygame.transform.scale(pygame.image.load("images/senor/happy/dying/die1.png"), (72,72)))
        self.die_right_sprites.append(pygame.transform.scale(pygame.image.load("images/senor/happy/dying/die2.png"), (72,72)))
        self.die_right_sprites.append(pygame.transform.scale(pygame.image.load("images/senor/happy/dying/die3.png"), (72,72)))
        self.die_right_sprites.append(pygame.transform.scale(pygame.image.load("images/senor/happy/dying/die4.png"), (72,72)))
        for sprite in self.die_right_sprites:
            self.die_left_sprites.append(pygame.transform.flip(sprite, True, False))

        #Rising
        self.rise_right_sprites.append(pygame.transform.scale(pygame.image.load("images/senor/dead/rising/rise0.png"), (72,72)))
        self.rise_right_sprites.append(pygame.transform.scale(pygame.image.load("images/senor/dead/rising/rise1.png"), (72,72)))
        self.rise_right_sprites.append(pygame.transform.scale(pygame.image.load("images/senor/dead/rising/rise2.png"), (72,72)))
        self.rise_right_sprites.append(pygame.transform.scale(pygame.image.load("images/senor/dead/rising/rise3.png"), (72,72)))
        self.rise_right_sprites.append(pygame.transform.scale(pygame.image.load("images/senor/dead/rising/rise4.png"), (72,72)))
        for sprite in self.rise_right_sprites:
            self.rise_left_sprites.append(pygame.transform.flip(sprite, True, False))


        #Load in image and get rect
        self.direction = random.choice([-1, 1])

        self.current_sprite = 0
        if self.direction == -1:
            self.image = self.walk_left_sprites[self.current_sprite]
        else:
            self.image = self.walk_right_sprites[self.current_sprite]

        self.rect = self.image.get_rect()
        self.rect.bottomleft = (x, y)
        self.mask = pygame.mask.from_surface(self.image)
        self.outline = self.mask.outline()

        #Attach sprite groups
        self.platform_group = platform_group
        self.ladder_group = ladder_group
        self.senorita_group = senorita_group

        #Animation booleans
        self.animate_death = False
        self.animate_rise = False

        #Kinematics vectors
        self.position = vector(self.rect.x, self.rect.y)
        self.velocity = vector(self.direction*2, 0)
        self.acceleration = vector(0, self.VERTICAL_ACCELERATION)


        #Initial senor values
        self.is_dead = False
        self.is_climbing = False
        self.ladder_lock_timer = 0
        self.climb_direction = 0 # -1 up, +1 down
        self.round_time = 0
        self.frame_count = 0
        

    def update(self, mood, round_number, player_group, freeze_flag):
        """Update senor"""
        self.freeze_flag = freeze_flag
        self.move(mood, round_number, player_group, self.freeze_flag)
        self.check_collisions()
        self.check_animations(self.freeze_flag)

        #Determine when a dead senor should rise back up.
        if self.is_dead:
            self.frame_count += 1
            if self.frame_count % FPS == 0:
                self.round_time += 1
                if self.round_time == self.RISE_TIME:
                    self.animate_rise = True
                    #When senor died, the image was kept as the last image
                    #When he rises, we want to start at index 0 of our rise_sprite lists
                    self.current_sprite = 0
        

    def move(self, mood, round_number, player_group, freeze_flag):

        if self.ladder_lock_timer > 0:
            self.ladder_lock_timer -= 1

        """Move senor"""
        if self.is_dead:
            return

        # --- Apply physics ---
        if not self.is_climbing:
            self.velocity += self.acceleration
        else:
            self.velocity.x = 0  # lock horizontal while climbing

        self.position += self.velocity + 0.5 * self.acceleration

        # --- Sync rect to position BEFORE collision checks ---
        self.rect.bottomleft = self.position

        # --- Ladder detection (simple + stable) ---
        ladder_hits = pygame.sprite.spritecollide(self, self.ladder_group, False)

        # --- ENTER ladder (ONLY if not already climbing) ---
        if (
            not self.is_climbing
            and ladder_hits
            and self.ladder_lock_timer == 0
            and self.velocity.y > 0   # ONLY allow entry when falling downward
        ):            
            self.is_climbing = True

            ladder = ladder_hits[0]  # pick one ladder tile

            # SNAP horizontally to ladder center
            self.position.x = ladder.rect.centerx - self.rect.width // 2

            self.velocity = vector(0, 0)
            # probe above and below
            test_above = self.rect.move(0, -3)
            test_below = self.rect.move(0, 3)

            ladder_above = any(l.rect.colliderect(test_above) for l in self.ladder_group)
            ladder_below = any(l.rect.colliderect(test_below) for l in self.ladder_group)

            if ladder_above:
                self.climb_direction = -1
            elif ladder_below:
                self.climb_direction = 1
                
        # --- STAY on ladder ---
        if self.is_climbing:
            self.velocity.y = self.climb_direction * 2
            self.velocity.x = 0
            self.acceleration.y = 0  # kill gravity
            self.animate(self.climb_sprites, .5, freeze_flag)

            # Check if still on ladder AFTER snapping
            ladder_hits = pygame.sprite.spritecollide(self, self.ladder_group, False)

            if not ladder_hits:
                self.is_climbing = False
                self.acceleration.y = self.VERTICAL_ACCELERATION
                if mood == "happy":
                    self.ladder_lock_timer = 100
                    self.direction = random.choice([-1, 1])
                    self.velocity = vector(self.direction * 2, 0)
                # Dead senors are more likely to get on ladders, direct toward pinata, and increase in speed depending on round
                else:
                    self.ladder_lock_timer = 65 - round_number
                    for player in player_group:
                        if player.position.x < self.position.x:
                            self.direction = -1
                        else:
                            self.direction = 1
                    self.velocity = vector(self.direction * math.ceil(round_number) * 0.75, 0)

                # push sprite out of ladder bounds
                self.position.y += self.climb_direction * 10
                self.position.x += random.choice([-25, 25])

        else:
            # --- Walking animation ---
            if self.direction == -1:
                self.animate(self.walk_left_sprites, .5, freeze_flag)
            else:
                self.animate(self.walk_right_sprites, .5, freeze_flag)

        # --- Screen wrap ---
        if self.position.x < 45:
            self.position.x = WINDOW_WIDTH - 90
        elif self.position.x + 90 > WINDOW_WIDTH:
            self.position.x = 45

        self.rect.bottomleft = self.position



    def check_collisions(self):
        """Check for collisions with platforms"""
        #Collision check between senor and platforms when falling
        if self.velocity.y > 0:
            collided_platforms = pygame.sprite.spritecollide(self, self.platform_group, False, pygame.sprite.collide_mask)
            if collided_platforms:
                self.position.y = collided_platforms[0].rect.top + 5
                self.velocity.y = 0



    def check_animations(self, freeze_flag):
        """Check to see if dying/rising animations should run"""
        #Animate the senor falling
        if self.animate_death:
            if self.direction == 1:
                self.animate(self.die_right_sprites, .009, freeze_flag)
            else:
                self.animate(self.die_left_sprites, .009, freeze_flag)

        #Animate the senor resurrecting as a dead version
        if self.animate_rise:
            if self.direction == 1:
                self.animate(self.rise_right_sprites, .05, freeze_flag)
            else:
                self.animate(self.rise_left_sprites, .05, freeze_flag)


    def animate(self, sprite_list, speed, freeze_flag):
        self.freeze_flag = freeze_flag
        """Animate senor's actions"""
        if self.current_sprite < len(sprite_list) - 1:
            self.current_sprite += speed
        else:
            self.current_sprite = 0
            #End the death animation
            if self.animate_death:
                self.current_sprite = len(sprite_list) - 1
                self.animate_death = False
            #End the rise animation
            if self.animate_rise:
                self.freeze_flag = False
                self.animate_rise = False
                self.is_dead = False
                self.frame_count = 0
                self.round_time = 0

        self.image = sprite_list[int(self.current_sprite)]


class Senorita(pygame.sprite.Sprite):
    """A potential enemy class that moves across the screen.  Senoritas also let the game know when to play the Day of Dead music."""

    def __init__(self, mood, round_number, x, y, platform_group, ladder_group, senor_group):
        """Initialize senorita"""
        super().__init__()

        #Set constant variables
        self.VERTICAL_ACCELERATION = 3 #Gravity
        self.RISE_TIME = 1

        self.mood = mood
        self.ladder_lock_timer = 0

        #Animation frames
        self.walk_right_sprites = []
        self.walk_left_sprites = []
        self.climb_sprites = []
        self.die_right_sprites = []
        self.die_left_sprites = []
        self.rise_right_sprites = []
        self.rise_left_sprites = []

        #Walking
        self.walk_right_sprites.append(pygame.transform.scale(pygame.image.load("images/senorita/happy/walking/walk0.png"), (72,72)))
        self.walk_right_sprites.append(pygame.transform.scale(pygame.image.load("images/senorita/happy/walking/walk1.png"), (72,72)))
        self.walk_right_sprites.append(pygame.transform.scale(pygame.image.load("images/senorita/happy/walking/walk2.png"), (72,72)))
        self.walk_right_sprites.append(pygame.transform.scale(pygame.image.load("images/senorita/happy/walking/walk3.png"), (72,72)))
        self.walk_right_sprites.append(pygame.transform.scale(pygame.image.load("images/senorita/happy/walking/walk4.png"), (72,72)))
        self.walk_right_sprites.append(pygame.transform.scale(pygame.image.load("images/senorita/happy/walking/walk5.png"), (72,72)))
        self.walk_right_sprites.append(pygame.transform.scale(pygame.image.load("images/senorita/happy/walking/walk6.png"), (72,72)))
        self.walk_right_sprites.append(pygame.transform.scale(pygame.image.load("images/senorita/happy/walking/walk7.png"), (72,72)))
        self.walk_right_sprites.append(pygame.transform.scale(pygame.image.load("images/senorita/happy/walking/walk8.png"), (72,72)))
        self.walk_right_sprites.append(pygame.transform.scale(pygame.image.load("images/senorita/happy/walking/walk9.png"), (72,72)))
        for sprite in self.walk_right_sprites:
            self.walk_left_sprites.append(pygame.transform.flip(sprite, True, False))

        #Climbing
        self.climb_sprites.append(pygame.transform.scale(pygame.image.load("images/senorita/happy/climbing/climb0.png"), (72,72)))
        self.climb_sprites.append(pygame.transform.scale(pygame.image.load("images/senorita/happy/climbing/climb1.png"), (72,72)))
        self.climb_sprites.append(pygame.transform.scale(pygame.image.load("images/senorita/happy/climbing/climb2.png"), (72,72)))
        self.climb_sprites.append(pygame.transform.scale(pygame.image.load("images/senorita/happy/climbing/climb3.png"), (72,72)))
        self.climb_sprites.append(pygame.transform.scale(pygame.image.load("images/senorita/happy/climbing/climb4.png"), (72,72)))
        self.climb_sprites.append(pygame.transform.scale(pygame.image.load("images/senorita/happy/climbing/climb5.png"), (72,72)))
        self.climb_sprites.append(pygame.transform.scale(pygame.image.load("images/senorita/happy/climbing/climb6.png"), (72,72)))
        self.climb_sprites.append(pygame.transform.scale(pygame.image.load("images/senorita/happy/climbing/climb7.png"), (72,72)))
        self.climb_sprites.append(pygame.transform.scale(pygame.image.load("images/senorita/happy/climbing/climb8.png"), (72,72)))
        self.climb_sprites.append(pygame.transform.scale(pygame.image.load("images/senorita/happy/climbing/climb9.png"), (72,72)))

        #Dying
        self.die_right_sprites.append(pygame.transform.scale(pygame.image.load("images/senorita/happy/dying/die0.png"), (72,72)))
        self.die_right_sprites.append(pygame.transform.scale(pygame.image.load("images/senorita/happy/dying/die1.png"), (72,72)))
        self.die_right_sprites.append(pygame.transform.scale(pygame.image.load("images/senorita/happy/dying/die2.png"), (72,72)))
        self.die_right_sprites.append(pygame.transform.scale(pygame.image.load("images/senorita/happy/dying/die3.png"), (72,72)))
        self.die_right_sprites.append(pygame.transform.scale(pygame.image.load("images/senorita/happy/dying/die4.png"), (72,72)))
        for sprite in self.die_right_sprites:
            self.die_left_sprites.append(pygame.transform.flip(sprite, True, False))

        #Rising                
        self.rise_right_sprites.append(pygame.transform.scale(pygame.image.load("images/senorita/dead/rising/rise0.png"), (72,72)))
        self.rise_right_sprites.append(pygame.transform.scale(pygame.image.load("images/senorita/dead/rising/rise1.png"), (72,72)))
        self.rise_right_sprites.append(pygame.transform.scale(pygame.image.load("images/senorita/dead/rising/rise2.png"), (72,72)))
        self.rise_right_sprites.append(pygame.transform.scale(pygame.image.load("images/senorita/dead/rising/rise3.png"), (72,72)))
        self.rise_right_sprites.append(pygame.transform.scale(pygame.image.load("images/senorita/dead/rising/rise4.png"), (72,72)))
        for sprite in self.rise_right_sprites:
            self.rise_left_sprites.append(pygame.transform.flip(sprite, True, False))

        #Load in image and get rect
        self.direction = random.choice([-1, 1])

        self.current_sprite = 0
        if self.direction == -1:
            self.image = self.walk_left_sprites[self.current_sprite]
        else:
            self.image = self.walk_right_sprites[self.current_sprite]

        self.rect = self.image.get_rect()
        self.rect.bottomleft = (x, y)
        self.mask = pygame.mask.from_surface(self.image)
        self.outline = self.mask.outline()

        #Attach sprite groups
        self.platform_group = platform_group
        self.ladder_group = ladder_group
        self.senor_group = senor_group

        #Animation booleans
        self.animate_death = False
        self.animate_rise = False

        #Kinematics vectors
        self.position = vector(self.rect.x, self.rect.y)
        self.velocity = vector(self.direction*2, 0)
        self.acceleration = vector(0, self.VERTICAL_ACCELERATION)

        #Initial senorita values
        self.is_dead = False
        self.is_climbing = False
        self.ladder_lock_timer = 0
        self.climb_direction = 0 # -1 up, +1 down
        self.round_time = 0
        self.frame_count = 0
        

    def update(self, mood, round_number, player_group):
        """Update senorita"""
        self.move(mood, round_number, player_group)
        self.check_collisions()
        self.check_animations()

        #Determine when a dead senorita should rise back up.
        if self.is_dead:
            self.frame_count += 1
            if self.frame_count % FPS == 0:
                self.round_time += 1
                if self.round_time == self.RISE_TIME:
                    self.animate_rise = True
                    #When senorita died, the image was kept as the last image
                    #When she rises, we want to start at index 0 of our rise_sprite lists
                    self.current_sprite = 0
        

    def move(self, mood, round_number, player_group):
 
        if self.ladder_lock_timer > 0:
            self.ladder_lock_timer -= 1
        """Move senorita"""
        if self.is_dead:
            return

        # --- Apply physics ---
        if not self.is_climbing:
            self.velocity += self.acceleration
        else:
            self.velocity.x = 0  # lock horizontal while climbing

        self.position += self.velocity + 0.5 * self.acceleration

        # --- Sync rect to position BEFORE collision checks ---
        self.rect.bottomleft = self.position

        # --- Ladder detection (simple + stable) ---
        ladder_hits = pygame.sprite.spritecollide(self, self.ladder_group, False)

        # --- ENTER ladder (ONLY if not already climbing) ---
        if (
            not self.is_climbing
            and ladder_hits
            and self.ladder_lock_timer == 0
            and self.velocity.y > 0   # ONLY allow entry when falling downward
        ):            
            self.is_climbing = True

            ladder = ladder_hits[0]  # pick one ladder tile

            # SNAP horizontally to ladder center
            self.position.x = ladder.rect.centerx - self.rect.width // 2

            self.velocity = vector(0, 0)
            # probe above and below
            test_above = self.rect.move(0, -3)
            test_below = self.rect.move(0, 3)

            ladder_above = any(l.rect.colliderect(test_above) for l in self.ladder_group)
            ladder_below = any(l.rect.colliderect(test_below) for l in self.ladder_group)

            if ladder_above:
                self.climb_direction = -1
            elif ladder_below:
                self.climb_direction = 1
                
        # --- STAY on ladder ---
        if self.is_climbing:
            self.velocity.y = self.climb_direction * 2
            self.velocity.x = 0
            self.acceleration.y = 0  # kill gravity
            self.animate(self.climb_sprites, .5)

            # Check if still on ladder AFTER snapping
            ladder_hits = pygame.sprite.spritecollide(self, self.ladder_group, False)

            if not ladder_hits:
                self.is_climbing = False
                self.acceleration.y = self.VERTICAL_ACCELERATION
                if mood == "happy":
                    self.ladder_lock_timer = 100
                    self.direction = random.choice([-1, 1])
                    self.velocity = vector(self.direction * 2, 0)
                # Dead senoritas are more likely to get on ladders, direct toward pinata, and increase in speed depending on round
                else:
                    self.ladder_lock_timer = 65 - round_number
                    for player in player_group:
                        if player.position.x < self.position.x:
                            self.direction = -1
                        else:
                            self.direction = 1
                    self.velocity = vector(self.direction * math.ceil(round_number) * 0.75, 0)

                # push sprite out of ladder bounds
                self.position.y += self.climb_direction * 10
                self.position.x += random.choice([-25, 25])

        else:
            # --- Walking animation ---
            if self.direction == -1:
                self.animate(self.walk_left_sprites, .5)
            else:
                self.animate(self.walk_right_sprites, .5)

        # --- Screen wrap ---
        if self.position.x < 45:
            self.position.x = WINDOW_WIDTH - 90
        elif self.position.x + 90 > WINDOW_WIDTH:
            self.position.x = 45

        self.rect.bottomleft = self.position



    def check_collisions(self):
        """Check for collisions with platforms"""
        #Collision check between senorita and platforms when falling
        if self.velocity.y > 0:
            collided_platforms = pygame.sprite.spritecollide(self, self.platform_group, False, pygame.sprite.collide_mask)
            if collided_platforms:
                self.position.y = collided_platforms[0].rect.top + 5
                self.velocity.y = 0


    def check_animations(self):
        """Check to see if dying/rising animations should run"""
        #Animate the senorita falling
        if self.animate_death:
            if self.direction == 1:
                self.animate(self.die_right_sprites, .009)
            else:
                self.animate(self.die_left_sprites, .009)

        #Animate the senorita resurrecting as a dead version
        if self.animate_rise:
            if self.direction == 1:
                self.animate(self.rise_right_sprites, .05)
            else:
                self.animate(self.rise_left_sprites, .05)

    def animate(self, sprite_list, speed):
        """Animate senorita's actions"""
        if self.current_sprite < len(sprite_list) - 1:
            self.current_sprite += speed
        else:
            self.current_sprite = 0
            #End the death animation
            if self.animate_death:
                self.current_sprite = len(sprite_list) - 1
                self.animate_death = False
            #End the rise animation
            if self.animate_rise:
                pygame.mixer.music.play(-1, 0.0)
                self.animate_rise = False
                self.is_dead = False
                self.frame_count = 0
                self.round_time = 0

        self.image = sprite_list[int(self.current_sprite)]




class Stuffer(pygame.sprite.Sprite):
    """A class the player must collect to earn points and health"""

    def __init__(self, x, y, platform_group, ladder_group):
        """Initialize the stuffer"""
        super().__init__()

        #Load images
        beer = pygame.image.load("images/stuffers/beer.png")
        burrito = pygame.image.load("images/stuffers/burrito.png")
        cactus = pygame.image.load("images/stuffers/cactus.png")
        drum = pygame.image.load("images/stuffers/drum.png")
        maracas = pygame.image.load("images/stuffers/maracas.png")
        margarita = pygame.image.load("images/stuffers/margarita.png")
        nachos = pygame.image.load("images/stuffers/nachos.png")
        peppers = pygame.image.load("images/stuffers/peppers.png")
        rug = pygame.image.load("images/stuffers/rug.png")
        taco = pygame.image.load("images/stuffers/taco.png")

        #This list corresponds to the stuffer type attribute 0 through 9 above
        featured_stuffer = [beer, burrito, cactus, drum, maracas, margarita, nachos, peppers, rug, taco]

        index = random.randint(0,9)
        self.image = pygame.transform.scale(featured_stuffer[index], (50, 50))
        self.rect = self.image.get_rect()
        self.rect.midbottom = (x, y)
        self.mask = pygame.mask.from_surface(self.image)
        self.outline = self.mask.outline()
        
        #Attach sprite groups
        self.platform_group = platform_group
        self.ladder_group = ladder_group
   

#Create sprite groups

my_tile_group = pygame.sprite.Group()
my_platform_group = pygame.sprite.Group()
my_ladder_group = pygame.sprite.Group()

my_player_group = pygame.sprite.Group()
my_tamale_group = pygame.sprite.Group()
my_cilantro_group = pygame.sprite.Group()

#Create a stuffer group.  Will add stuffer objects via the game's start new round method
my_stuffer_group = pygame.sprite.Group()
my_senor_group = pygame.sprite.Group()
my_senorita_group = pygame.sprite.Group()

running = True
my_mood = "happy"

#Create a game
my_game = Game(my_mood, my_player_group, my_tamale_group, my_stuffer_group, my_cilantro_group, my_senor_group, my_senorita_group, my_tile_group, my_platform_group, my_ladder_group)
my_game.pause_game(None,"Hot Tamale", "Press Enter to Begin")
pygame.mixer.music.play(-1, 0.0)

#The main game loop
while running:
    events = pygame.event.get()
    for event in events:
        #Check to see if the user wants to quit
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                #Player wants to jump
                for my_player in my_player_group:
                    my_player.jump()
            else:
                match event.key:
                    case pygame.K_KP4:
                        #Shoot to the left
                        direction = (-1, 0)
                        if my_game.score > 0:
                            my_game.score -= 1
                            for my_player in my_player_group:
                                my_player.fire(direction)

                    case pygame.K_KP7:
                        #Shoot towards upper left
                        direction = (-1, -1)
                        if my_game.score > 0:
                            my_game.score -= 1
                            for my_player in my_player_group:
                                my_player.fire(direction)

                    case pygame.K_KP8:
                        #Shoot above
                        direction = (0, -1)
                        if my_game.score > 0:
                            my_game.score -= 1
                            for my_player in my_player_group:
                                my_player.fire(direction)

                    case pygame.K_KP9:
                        #Shoot towards upper right
                        direction = (1, -1)
                        if my_game.score > 0:
                            my_game.score -= 1
                            for my_player in my_player_group:
                                my_player.fire(direction)

                    case pygame.K_KP6:
                        #Shoot to the right
                        direction = (1, 0)
                        if my_game.score > 0:
                            my_game.score -= 1
                            for my_player in my_player_group:
                                my_player.fire(direction)

                    case pygame.K_KP3:
                        #Shoot towards the lower right
                        direction = (1, 1)
                        if my_game.score > 0:
                            my_game.score -= 1
                            for my_player in my_player_group:
                                my_player.fire(direction)

                    case pygame.K_KP2:
                        #Shoot below
                        direction = (0, 1)
                        if my_game.score > 0:
                            my_game.score -= 1
                            for my_player in my_player_group:
                                my_player.fire(direction)

                    case pygame.K_KP1:
                        #Shoot towards the lower left
                        direction = (-1, 1)
                        if my_game.score > 0:
                            my_game.score -= 1
                            for my_player in my_player_group:
                                my_player.fire(direction)

                    case _: # This matches everything else
                        direction = (0, 0)

        
    #Blit the background
    display_surface.blit(my_game.background_resized_image, my_game.background_rect)

    #Draw tiles
    my_tile_group.update()
    my_tile_group.draw(display_surface)

    #Update and draw the game
    my_game.update(my_senor_group)
    my_game.draw()

    my_mood = my_game.mood
    
    if not my_game.freeze_game:

        #Update and draw sprite groups
        my_stuffer_group.update()
        my_stuffer_group.draw(display_surface)
        for stuffer in my_stuffer_group:

            # Shift points to sprite position
            outline_points = [
                (stuffer.rect.left + px, stuffer.rect.top + py)
                for (px, py) in stuffer.outline
            ]

            #Draw the mask as green with thickness 2
            pygame.draw.polygon(display_surface, (0, 255, 0), outline_points, 2)

        my_cilantro_group.update()
        my_cilantro_group.draw(display_surface)

        my_tamale_group.update(my_game.round_number)
        my_tamale_group.draw(display_surface)
        
        my_player_group.update(my_game.frame_count, events)
        my_player_group.draw(display_surface)


    my_senor_group.update(my_mood, my_game.round_number, my_player_group, my_game.freeze_game)
    my_senor_group.draw(display_surface)

    my_senorita_group.update(my_mood, my_game.round_number, my_player_group)
    my_senorita_group.draw(display_surface)


    #Update the display and tick the clock
    pygame.display.update()
    clock.tick(FPS)

#End the game
pygame.quit()
