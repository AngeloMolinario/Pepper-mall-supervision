#!/usr/bin/python3

'''
This class implements a ROS node used to controll the Pepper posture
'''
class WakeUpNode:
    '''
    The costructor creates a session to Pepper and inizializes the services
    '''
    def __init__(self, session):
        self.session = session
        self.motion_proxy = self.session.get_service("ALMotion")
        self.posture_proxy = self.session.get_service("ALRobotPosture")
    
    '''
    This method calls the ALMotion service and sets the robot to rest position
    '''
    def rest(self, *args):
        try:
            self.motion_proxy.rest()
        except:
            self.motion_proxy = self.session.get_service("ALMotion")
            self.motion_proxy.rest()
        return "ACK"
    
    '''
    This method calls the ALMotion and ALRobotPosture services and it sets motors on and then it sets the robot posture to initial position
    '''
    def wakeup(self, *args):
        try:
            self.motion_proxy.wakeUp()
            self.stand()
        except:
            self.motion_proxy = self.session.get_service("ALMotion")
            self.posture_proxy = self.session.get_service("ALRobotPosture")
            self.motion_proxy.wakeUp()
            self.stand()         

        return "ACK"   
    
    '''
    This method sets the robot posture to "StandInit" posture
    '''
    def stand(self, *args):
        self.posture_proxy.goToPosture("StandInit", 0.5)
