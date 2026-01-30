#!/usr/bin/python3
import rospy
from std_msgs.msg import Int16MultiArray
from std_msgs.msg import Int32
import numpy as np
import speech_recognition as sr
from optparse import OptionParser
import sounddevice
from NAOqiSession import Session
import time

class VoiceRecognitionNode:

    def __init__(self, dynamic_energy_thrshold=False, energy_threshold=None, mic_idx=None,ip="10.0.1.207",port=9559, use_leds=False):
        self.sub= rospy.Subscriber("speacking_time", Int32, self.wait_listen)
        self.rate= None
        self.session = None
        self.led = None
        self.use_leds = use_leds

        if use_leds:
            self.session = Session(ip,port)
            self.led = self.session.get_service("ALLeds")
            self.led.off('EarLeds')

        self.recognizer = sr.Recognizer()
        self.recognizer.dynamic_energy_threshold = dynamic_energy_thrshold

        self.microphone = sr.Microphone(device_index=mic_idx, sample_rate=16000, chunk_size=1024)
        if energy_threshold is not None:
            self.recognizer.energy_threshold = energy_threshold
        else:
            print("No energy threshold found\nStarting automatic calibration...")
            with self.microphone as source:
                self.recognizer.adjust_for_ambient_noise(source, duration=2)
            print(f"Calibration finished. Threshold set to {self.recognizer.energy_threshold}")
    
    def start_listen_background(self):
        return self.recognizer.listen_in_background(self.microphone, self.callback)
    	
    def wait_listen(self, tempo):
        rospy.loginfo(f"Buonanotte --> {tempo.data}")
        start_time = time.time()
        if self.use_leds:
            self.led.on('EarLeds')
        self.stopper(wait_for_stop=True)
        stopper_execution_time = time.time() - start_time
        rospy.logerr(f"tempo -> {tempo.data}")
        remaining_time = tempo.data - stopper_execution_time
        if remaining_time > 0:
            rospy.sleep(remaining_time)
        rospy.loginfo("Sto riattivando il microfono")
        self.stopper = self.start_listen_background()
        
        if self.use_leds:
            self.led.off('EarLeds')
        rospy.loginfo("Mi sveglio")


    def callback(self, recognizer, audio):
        data = np.frombuffer(audio.get_raw_data(), dtype=np.int16)
        data_to_send = Int16MultiArray()                            # Initialize rospy data structure
        data_to_send.data = data                                    # Copy the dato into the rospy data structure
        self.pub.publish(data_to_send)                              # Publish the data on the topic

    
    def start(self):
        rospy.init_node('voice_detection_node')
        self.rate= rospy.Rate(1)
        self.pub = rospy.Publisher('mic_data', Int16MultiArray, queue_size=10)
        self.stopper= self.start_listen_background()
        rospy.spin()
        rospy.loginfo(f"{rospy.get_name()} Start recording...")

        rospy.on_shutdown(lambda: rospy.loginfo(f"{rospy.get_name()} Shutting down"))


if __name__ == "__main__":
    parser = OptionParser()
    parser.add_option("--ip", dest="ip", default="10.0.1.207", help="Robot IP address")
    parser.add_option("--port", type="int", dest="port", default=9559, help="Robot port number")
    (options, args) = parser.parse_args()
    try:
        node = VoiceRecognitionNode(energy_threshold=None, mic_idx=None,ip=options.ip,port=options.port,use_leds=False)
        node.start()
    except rospy.ROSInterruptException:
        pass
