#!/usr/bin/python3

from NAOqiSession import Session
from optparse import OptionParser
import rospy
import qi


class BasicAwarenessNode:

    def __init__(self, ip, port):
        self.session = Session(ip, port)
        
        self.basic_awareness = self.session.get_service("ALBasicAwareness")
        if not self.basic_awareness.isEnabled():
            self.basic_awareness.setEnabled(True)

        self.basic_awareness.setStimulusDetectionEnabled("People", True)
        self.basic_awareness.setStimulusDetectionEnabled("Sound", True)
        self.basic_awareness.setStimulusDetectionEnabled("Touch", False)
        self.basic_awareness.setStimulusDetectionEnabled("Movement", False)
        self.basic_awareness.setStimulusDetectionEnabled("NavigationMotion", False)
        self.basic_awareness.setStimulusDetectionEnabled("TabletTouch", False)

        self.basic_awareness.setTrackingMode("Head")
        self.basic_awareness.setEngagementMode("FullyEngaged")


    def free(self):        
        self.basic_awareness.setEnabled(False)

    def start(self):
        rospy.init_node("PersonTrackerNode")
        rospy.spin()
        rospy.loginfo(f"{rospy.get_name()} Starded")
        rospy.on_shutdown(self.free)


if __name__ == "__main__":
    parser = OptionParser()
    parser.add_option("--ip", dest="ip", default="10.0.1.207", help="Robot IP address")
    parser.add_option("--port", type="int", dest="port", default=9559, help="Robot port number")
    (options, args) = parser.parse_args()
    
    try:
        node = BasicAwarenessNode(options.ip, int(options.port))
        node.start()
    except rospy.ROSInterruptException:
        pass

