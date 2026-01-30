#!/usr/bin/env python3

# Node for input and output of speech functionalities
# Receives from speech recognition module a string, and sends it to dialogue_service
# When he receives a response from the service it uses tts to stream it

# SUBSCRIBE TO: voice_txt , PUBBLISHED BY: asr.py IN ros_audio_pkg

import rospy
import math
from std_msgs.msg import String 
from std_msgs.msg import Int32
from optparse import OptionParser
from dialog.srv import Dialogue
from BotMemory import BotMemory
from NAOqiSession import Session

class AnimatedSpeech:
	'''
	The costructor creates a session to Pepper and inizializes the services
	Parameters:
		ip (int) : IP address to pepper
		port (int) : Port to connect
		configuration_type (str):	Must be a value of “disabled”, “random”, “contextual”.
	'''
	def __init__(self, ip, port, context='contextual'):
		self.session= Session(ip, port)
		self.context = context
		self.configuration= {"bodyLanguageMode":self.context}
		self.animated_speech= self.session.get_service("ALAnimatedSpeech")
		self.session.get_service("ALTextToSpeech").setLanguage("Italian")
	
	def say(self, string):
		'''
			This method calls the ALAnimatedSpeech service
			Parameters:
				string (str):			Text to speech
				
		'''
		self.animated_speech.say(string, self.configuration)

class DialogueIO:

	def __init__ (self, bot_speech, memory_size=4):

		self.memory = BotMemory(memory_size)
		self.bot = bot_speech
		
		self.pub= rospy.Publisher('speacking_time', Int32, queue_size=1)
		
		self.emotion = "neutrale"
		self.emotion_mapping = {
			'surprise' : 'sorpreso',
			'happiness' : 'felice',
			'neutral' : 'neutrale',
			'fear' : 'spaventato',
			'disgust' : 'disgustato',
			'sadness' : 'triste',
			'anger' : 'arrabbiato'
		}

	def emotion_callback(self, data):
		if self.emotion != self.emotion_mapping[data.data]:
			rospy.loginfo(f"[EMOTION CHANGE] from {self.emotion} to {self.emotion_mapping[data.data]}")
		self.emotion = self.emotion_mapping[data.data]
	
	def estimated_speaking_time(self, sentence, words_per_minute=175):
		words = len(sentence.split(" "))
		# rospy.loginfo(f"words-> {words}")
		time_in_seconds = (words / words_per_minute) * 60
		# rospy.loginfo(f"time_in_seconds-> {time_in_seconds} arrotondo a {math.ceil(time_in_seconds)} secondi")
		return math.ceil(time_in_seconds)

		
	def dialog_callback(self, data):
		if data.data == "__lost__":
			self.memory.clear()
			rospy.logwarn("Chat memory cleared because the person was lost")
			return 
		
		#rospy.logwarn(f"\n\n[PREV] {self.memory.getMemoryAsStr()}	\n\n")
		rospy.loginfo(f'\n[SPEAKER]: {data.data}')
		full_context = f"Umore: {self.emotion}\n{self.memory.getMemoryAsStr()}\nDomanda corrente: {data.data}"
		bot_answer = self.dialogue_service(full_context)
		rospy.loginfo(f'\n[SYSTEM]  : {bot_answer.answer}')
		
		tmp = f" - User {self.emotion}: {data.data}\n - Assistant: {bot_answer.answer}"
		self.memory.append(tmp)
		
		
		self.pub.publish( int(self.estimated_speaking_time(bot_answer.answer, words_per_minute=175)) )
		
		# rospy.logwarn(f"time_estimated : {self.estimated_speaking_time(bot_answer.answer, words_per_minute=175)} seconds")
		
		self.bot.say(bot_answer.answer)
		

	def start(self):
		rospy.init_node('dialogue_io')
		rospy.wait_for_service('dialogue_server')
		rospy.Subscriber('text', String, self.dialog_callback)
		rospy.Subscriber('emotion', String, self.emotion_callback)
		self.dialogue_service = rospy.ServiceProxy('dialogue_server', Dialogue)
		rospy.spin()

		

			
if __name__ == "__main__":
	parser = OptionParser()
	parser.add_option("--ip", dest="ip", default="10.0.1.207", help="Robot IP address")
	parser.add_option("--port", type="int", dest="port", default=9559, help="Robot port number")
	(options, args) = parser.parse_args()
	try:
		animated_speech = AnimatedSpeech(options.ip, options.port)
		node = DialogueIO(animated_speech)
		node.start()

	except rospy.ROSInterruptException:
		pass
