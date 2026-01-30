#!/usr/bin/python3
from optparse import OptionParser
from wake_up import WakeUpNode
from NAOqiSession import Session
import rospy

if __name__ == "__main__":
	parser = OptionParser()
	parser.add_option("--ip", dest="ip", default="10.0.1.207")
	parser.add_option("--port", dest="port", default=9559)
	(options, args) = parser.parse_args()

	try:
		rospy.init_node('InitializationNode')	
		session = Session(options.ip, options.port)

		wakeUp= WakeUpNode(session)
		rospy.loginfo("Initialization Node creato")
		
		wakeUp.wakeup()
		rospy.loginfo("Eseguito wakeUp")
		
		wakeUp.stand()
		rospy.loginfo("Eseguito stand")
		
		rospy.spin()

	except rospy.ROSInterruptException:
		pass
