# Key Idea
In this project the arduino is used to control pumps and one stepper.
The arduino waits instruction from the serial port and then execute it over time.
For the moment the serial API has the following availbles commands:
    /setpompe?p={}&t={}
    /stepper
    /info


# Compilation
In Vs code:
Arduino: Upload Alt + Ctrl + U
Arduino: Verify Alt + Ctrl + R

# Comments
- The Arduino toolchain requires a sketch's main .ino file to have the same name as the folder it's in. 






