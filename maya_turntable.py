import maya.cmds as cmds
from PySide6 import QtWidgets, QtCore
from shiboken6 import wrapInstance

import maya.OpenMayaUI as omu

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
class TurntableGUI(QtWidgets.QDialog):

    def __init__(self):
        super().__init__()

