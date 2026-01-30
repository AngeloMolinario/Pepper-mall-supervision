#!/usr/bin/python3

import rospy
from sensor_msgs.msg import Image
from std_msgs.msg import String
from cv_bridge import CvBridge
from EmotionClassifier import FaceEmotionRecognition
import cv2
import os
import numpy as np

'''
This class implements a ROS node that read the video stream published on the specific topic and shows it in a openCV window
'''
class Nodo(object):
    def __init__(self, faceProto, faceModel, emotionModel):
        # Params
        self.br = CvBridge()
        self.fer = FaceEmotionRecognition(faceProto, faceModel, emotionModel)
        self.emotion_pub = rospy.Publisher('emotion', String, queue_size=1)
        
    
    '''
    This method receives a Image message and converts it to numpy array, then process the image to find to the biggest recognized face and returns
    the emotion classified on it
    '''
    def callback(self, msg):
        image = self.br.imgmsg_to_cv2(msg)
        labels,bbox = self.fer.process(image)
        max_area = 0
        label_max = None
        for bbox,label in zip(bbox,labels):
        	x1,y1,x2,y2 = bbox
        	area = (x2 - x1) * (y2 - y1)
        	if area > max_area:
        		max_area = area
        		label_max = label
        
        if label_max is not None:
        	self.emotion_pub.publish(label)
        
        
        cv2.imshow("Pepper Camera", image)
        cv2.waitKey(50)
    
    '''
    This method subscribes the node to specific topic and starts the node loop
    '''
    def start(self):
        # Subscriber
        # /in_rgb
        # /camera/image_raw
        rospy.init_node("camera_show_node", anonymous=True)
        rospy.Subscriber("in_rgb", Image, self.callback)
        #rospy.Subscriber("camera/image_raw", Image, self.callback)
        rospy.spin()


if __name__ == '__main__':
    faceProto = rospy.get_param('face_proto')
    faceModel = rospy.get_param('face_model')
    emotionModel = rospy.get_param('emotion_model')
    try:
        my_node = Nodo(faceProto, faceModel, emotionModel)
        my_node.start()
    except rospy.ROSInterruptException:
        pass
