#!/usr/bin/python3
import rospy
from std_msgs.msg import Int16MultiArray
from google.cloud import speech
import numpy as np
import base64
import json
import requests
from std_msgs.msg import String
from optparse import OptionParser



class GoogleSTTNode:

    def __init__(self, API_KEY):
        self.speech_api_url = f"https://speech.googleapis.com/v1p1beta1/speech:recognize?key={API_KEY}"
        self.text_data_pub = rospy.Publisher('text', String, queue_size=10)

    def audio_callback(self, msg):
        # Estrai i dati audio dal messaggio ROS (tipo Int16MultiArray)
        audio_data = np.array(msg.data, dtype=np.int16)
        
        # Converte i dati audio in un formato base64 per inviarli all'API di Google
        audio_base64 = base64.b64encode(audio_data.tobytes()).decode('utf-8')
        
        # Prepara la richiesta JSON per l'API di Google Speech-to-Text
        json_data = {
            "config": {
                "encoding": "LINEAR16",  # Audio formato 16-bit PCM
                "sampleRateHertz": 16000,  # Frequenza di campionamento (16 kHz)
                "languageCode": "it-IT"  # Codice della lingua (inglese USA)
            },
            "audio": {
                "content": audio_base64
            }
        }
        
        headers = {"Content-Type": "application/json"}
        
        # Invia la richiesta all'API di Google Speech-to-Text
        response = requests.post(self.speech_api_url, data=json.dumps(json_data), headers=headers)
        
        # Gestisci la risposta
        if response.status_code == 200:
            response_json = response.json()
            try:
                for result in response_json['results']:
                    spoken_text = result['alternatives'][0]['transcript']
                    rospy.loginfo(f"Google Speech-to-Text ha trascritto: {spoken_text}")
                    # Pubblica la trascrizione su un altro topic ROS
                    self.text_data_pub.publish(spoken_text)
            except KeyError:
                rospy.logwarn("Nessun testo riconosciuto.")
        else:
            rospy.logerr(f"Errore nella richiesta all'API: {response.status_code}, {response.text}")

    def start(self):
        rospy.init_node("GoogleSTT")
        rospy.Subscriber("mic_data", Int16MultiArray, self.audio_callback)
        rospy.spin()



if __name__ == '__main__':
    parser = OptionParser()
    parser.add_option("--key", type="str", dest="key", default="", help="API KEY for google cloud service")
    (options, args) = parser.parse_args()
    
    try:
        node = GoogleSTTNode(options.key)
        node.start()

    except rospy.ROSInterruptException:
        pass
