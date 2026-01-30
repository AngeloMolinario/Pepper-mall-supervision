#!/usr/bin/env python3

import rospy
import cv2
from sensor_msgs.msg import Image
from cv_bridge import CvBridge, CvBridgeError

class WebcamPublisher:
	
	def __init__(self):
		rospy.init_node("webcam_publisher", anonymous=True)
		self.image_pub = rospy.Publisher('/camera/image_raw', Image, queue_size=1)

		self.bridge = CvBridge()

		self.cap = cv2.VideoCapture(0)
		if not self.cap.isOpened():
			rospy.logerr("Failed to open webcam")
			rospy.signal_shutdown("Webcam initialization error")

		self.rate = rospy.Rate(20) #fps
			
	def publish_frame(self):
		while not rospy.is_shutdown():
			ret, frame = self.cap.read()
			if not ret:
				rospy.logwarn("Failed to capture image!")
				continue
			try:
				# Convert OpenCV frame (numpy array) to ROS Image message
				ros_image = self.bridge.cv2_to_imgmsg(frame, encoding="bgr8")
				self.image_pub.publish(ros_image)	
				#rospy.loginfo(f"[{rospy.Time.now()}] Image acquired and published")			
			except CvBridgeError as e:
				rospy.logerr(f"CV Bridge error: {e}")			
			self.rate.sleep()
			

	def cleanup(self):
		rospy.loginfo("Shutting down webcam publisher...")
		self.cap.release()
		cv2.destroyAllWindows()


if __name__ == '__main__':
	try:
		webcam_publisher = WebcamPublisher()
		webcam_publisher.publish_frame()
	except rospy.ROSInterruptException:
		pass
	finally:
		webcam_publisher.cleanup()