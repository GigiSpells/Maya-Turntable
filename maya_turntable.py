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
        self.setWindowTitle("Generate Turntable")
        self.create_layout()
        self.create_connections()


    def create_layout(self):
        self.main_lay = QtWidgets.QVBoxLayout()



        self.setLayout(self.main_lay)


class Turntable():

    def __init__(self):
        self.idk = self

#this method will take an object and animate its rotation
    def rotate(object):
        cmds.setKeyframe(object)
        cmds.rotate(object, rotateY=365)