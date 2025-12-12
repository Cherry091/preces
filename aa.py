class Character:
    def __init__(self, name, health, speed, positionX, positionY):
        self.name = name
        self.health = health
        self.speed = speed
        self.positionX = positionX
        self.positionY = positionY

    def lose_health(self, damage=1):
        self.health -= damage

    def boost(self, acceleration=2):
        self.speed *= acceleration

    def move(self, direction):
        if direction == "left":
            self.positionX -= self.speed
        elif direction == "right":
            self.positionX += self.speed
        elif direction == "up":
            self.positionY += self.speed
        elif direction == "down":
            self.positionY -= self.speed

    def status(self):
        print(f"Name: {self.name}")
        print(f"Health: {self.health}")
        print(f"Speed: {self.speed}")
        print(f"PositionX: {self.positionX}")
        print(f"PositionY: {self.positionY}")


pacman = Character("Pac-Man", 3, 3, 4, 2)
ghost = Character("Ghost1", 1, 1, 3, 5)

ghost.move("left")
pacman.move("right")
pacman.lose_health()
ghost.move("left")
pacman.move("up")
pacman.boost(2)
pacman.move("right")
ghost.move("down")
ghost.lose_health()
pacman.move("right")

pacman_status = pacman.status()
ghost_status = ghost.status()
