import maya.cmds as cmds
from PySide6 import QtWidgets, QtCore
from shiboken6 import wrapInstance

import maya.OpenMayaUI as omu

def get_main_maya_win():
    main_win = omu.MQtUtil.mainWindow()
    return wrapInstance(int(main_win), QtWidgets.QWidget)

#TODO: Research code & needed tools

#Code will:
#Position Model at origin
#Animate a camera around the model at chosen framerate

#Render Animation
#Save images and final turntable to chosen file path
#Create a custom UI w/ Pyside6 for finetuning of turntable

#Checkbox for Centering Model
#Input fields/dropdowns for frames and fps
#Input for file location/name
#Create Button

#Fighting for my life but I can do it!
class TurntableGUI(QtWidgets.QDialog):

    def __init__(self):
        super().__init__()
        self.turntable = Turntable()
        self.setWindowTitle("Generate Turntable")
        self.resize(300,200)
        self.create_layout()
        self.create_connections()


    def create_layout(self):
        self.main_lay = QtWidgets.QVBoxLayout()
        self._form_ui()
        self.create_btn = QtWidgets.QPushButton("Create")
        self.main_lay.addWidget(self.create_btn)
        self.setLayout(self.main_lay)


    def _form_ui(self):

        self.form_layout = QtWidgets.QFormLayout()

        self.object_le = QtWidgets.QLineEdit()
        self.form_layout.addRow("Object:", self.object_le)

        self.frames_le = QtWidgets.QLineEdit()
        self.form_layout.addRow("Frames:", self.frames_le)

        self.main_lay.addLayout(self.form_layout)


    def create_connections(self):
        self.create_btn.clicked.connect(self.create)


    @QtCore.Slot()
    def create(self):
        #print("object")
        self.turntable.obj = self.object_le.text()

        self.turntable.create()


class Turntable():

    def __init__(self):
        self.obj = ""
        self.frames = 180


#somehow, this method will either:
# move a camera around an object
# OR
# rotate an object
# and create a keyframe at the point of 0 rotateY and 365 rotateY
# After running this method, I should be able to press "play" in Maya
# And then see the animation for the turntable

# This method currently accepts an object as a parameter
# Which it will use in the rotate and setKeyframe commands
# Later I will need to let the user input/select their object
# Shift+E sets keyframe for rotation channels or S for all channels
    def create_rotation(self, object):
        cmds.select(object)
        # cmds.setKeyframe(object)
        # cmds.rotate(object, rotateY=365)

# 

    def create(self):
        self.create_rotation(self.obj)