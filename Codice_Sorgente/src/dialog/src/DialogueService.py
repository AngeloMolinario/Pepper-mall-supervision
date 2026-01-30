#!/usr/bin/env python3
from dialog.srv import Dialogue, DialogueResponse
from json_pre_processing_utils import generate_output, process_json_to_csv
import rospy
from GoogleGemini import GoogleGemini


class Service:
    
    def __init__(self, credential_path, json_file, groups_file, project_id):
        self.context = self._generate_context(json_file, groups_file) # groups json file
        self.gemini = GoogleGemini(credential_file=credential_path, project_id=project_id, context=self.context)
        # Create the ROS service

    def _generate_context(self, json_file, group_file_json):
        data = generate_output(json_file)
        group = process_json_to_csv(group_file_json)
        return "\n"+data + "\n"+group
    
    def handle_service(self, req):
        input_text = req.input_text   

        # Get answer from the pre-instantiated chatbot
        answer = self.gemini.generate_response(input_text)

        # Prepare the response
        response = DialogueResponse()
        response.answer = answer
        return response
   
    def start(self):
        rospy.init_node("dialogue_service")
        rospy.logdebug("Dialogue service node successfully created")
        self.service = rospy.Service('dialogue_server', Dialogue, self.handle_service)
        sep = '*'*20
        rospy.logdebug("\n"+sep+"\n[Chat context] "+self.context+"\n"+sep)
        rospy.logdebug('Dialogue server READY.')
        rospy.spin()

if __name__ == '__main__':

    try:
        
        credential_path = rospy.get_param('credentials_path')
        json_file_path = rospy.get_param('json_file_path')
        group_file_path = rospy.get_param('group_file_path')
        project_id = rospy.get_param('vertex_project_id')

        node = Service(credential_path, json_file_path, group_file_path, project_id)
        node.start()

    except rospy.ROSInterruptException:
        pass
