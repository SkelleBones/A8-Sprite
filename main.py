import math

from PyQt6.QtGui import *
from PyQt6.QtWidgets import *
from PyQt6.QtCore import *

# This function loads a series of sprite images stored in a folder with a
# consistent naming pattern: sprite_# or sprite_##. It returns a list of the images.
def load_sprite(sprite_folder_name, number_of_frames):
    frames = []
    padding = math.ceil(math.log(number_of_frames - 1, 10))
    for frame in range(number_of_frames):
        folder_and_file_name = sprite_folder_name + "/sprite_" + str(frame).rjust(padding, '0') + ".png"
        frames.append(QPixmap(folder_and_file_name))

    return frames

class SpritePreview(QMainWindow):

    def __init__(self):
        super().__init__()
        self.setWindowTitle("Sprite Animation Preview")
        # This loads the provided sprite and would need to be changed for your own.
        self.num_frames = 6
        self.frames = load_sprite('spriteImages',self.num_frames)

        # Add any other instance variables needed to track information as the program
        # runs here

        self.currentFrame = 0
        self.timer = QTimer()
        self.timer.timeout.connect(self.updateFrame)

        # Make the GUI in the setupUI method
        self.setupUI()


    def setupUI(self):
        # An application needs a central widget - often a QFrame
        frame = QFrame()
        layout = QVBoxLayout()

        #sprite
        self.imageLabel = QLabel()
        self.imageLabel.setScaledContents(True)
        self.imageLabel.setFixedSize(80, 80)
        self.imageLabel.setAlignment(Qt.AlignmentFlag.AlignCenter)
        if self.frames:
            self.imageLabel.setPixmap(self.frames[0])
        layout.addWidget(self.imageLabel)

        #fps label
        self.fpsNum = QLabel("FPS: 1")
        self.fpsNum.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.addWidget(self.fpsNum)

        #sliders
        self.fpsSlider = QSlider(Qt.Orientation.Horizontal)
        self.fpsSlider.setRange(1, 100)
        self.fpsSlider.valueChanged.connect(self.updateFps)
        layout.addWidget(self.fpsSlider)
        self.fpsSlider.setTickPosition(QSlider.TickPosition.TicksBelow)
        self.fpsSlider.setTickInterval(10)
        self.fpsSlider.valueChanged.connect(self.updateFps)

        #start and stop button
        self.startButton = QPushButton("Start")
        self.startButton.clicked.connect(self.toggleAnimation)
        layout.addWidget(self.startButton)

        frame.setLayout(layout)
        self.setCentralWidget(frame)

        #pause button
        self.pauseButton = QPushButton("Pause")
        self.pauseButton.clicked.connect(self.stopAnimation)
        layout.addWidget(self.pauseButton)

        frame.setLayout(layout)
        self.setCentralWidget(frame)

        #exit button
        self.exitButton = QPushButton("Exit")
        self.exitButton.clicked.connect(self.close)
        layout.addWidget(self.exitButton)
        frame.setLayout(layout)
        self.setCentralWidget(frame)

        # Add a lot of code here to make layouts, more QFrame or QWidgets, and
        # the other components of the program.
        # Create needed connections between the UI components and slot methods
        # you define in this class.

        self.setCentralWidget(frame)

    def updateFrame(self):
        if self.frames:
            self.currentFrame = (self.currentFrame + 1) % len(self.frames)
            self.imageLabel.setPixmap(self.frames[self.currentFrame])

    def updateFps(self, fps):
        self.fpsNum.setText(f"FPS: {fps}")
        interval = 1000 // fps
        if self.timer.isActive():
            self.timer.start(interval)

    def startAnimation(self):
        fps = self.fpsSlider.value()
        interval = 1000//fps
        self.timer.start(interval)

    def stopAnimation(self):
        self.timer.stop()
        self.startButton.setText("Start")

    def toggleAnimation(self):
        if self.timer.isActive():
            self.timer.stop()
            self.startButton.setText("Start")
        else:
            fps = self.fpsSlider.value()
            interval = 1000//fps
            self.timer.start(interval)
            self.startButton.setText("Stop")

    # You will need methods in the class to act as slots to connect to signals

def main():
    app = QApplication([])
    # Create our custom application
    window = SpritePreview()
    # And show it
    window.show()
    app.exec()


if __name__ == "__main__":
    main()
