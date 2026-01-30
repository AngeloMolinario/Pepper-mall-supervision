import numpy as np
import cv2
import tensorflow as tf
from tensorflow.keras.models import load_model



class FaceEmotionRecognition():
	def __init__(self, faceProto, faceModel, emotionModel):
		self.faceProto = faceProto#"opencv_face_detector.pbtxt"
		self.faceModel = faceModel#"opencv_face_detector_uint8.pb"
		self.faceNet = cv2.dnn.readNet(self.faceModel, self.faceProto)
		self.emotionModel = emotionModel#"emotion.hdf5"
		self.emotionNet = load_model(self.emotionModel)
		self.emotionList = ['surprise','fear','disgust','happiness','sadness','anger','neutral']
		self.padding = 0.2
		self.MEANS=np.array([131.0912, 103.8827, 91.4953])
		self.INPUT_SIZE = (224,224)


	def _getFaceBox(self, frame, conf_threshold=0.8):
		frameOpencvDnn = frame.copy()
		frameHeight = frameOpencvDnn.shape[0]
		frameWidth = frameOpencvDnn.shape[1]
		blob = cv2.dnn.blobFromImage(frameOpencvDnn, 1.0, (300, 300), [104, 117, 123], True, False)

		self.faceNet.setInput(blob)
		self.faceNet.setInput(blob)
		detections = self.faceNet.forward()
		bboxes = []
		for i in range(detections.shape[2]):
			confidence = detections[0, 0, i, 2]
			if confidence > conf_threshold and detections[0, 0, i, 5]<1 and detections[0, 0, i, 6]<1:
				x1 = int(detections[0, 0, i, 3] * frameWidth)
				y1 = int(detections[0, 0, i, 4] * frameHeight)
				x2 = int(detections[0, 0, i, 5] * frameWidth)
				y2 = int(detections[0, 0, i, 6] * frameHeight)
				bboxes.append([x1, y1, x2, y2])
		#cv2.rectangle(frameOpencvDnn, (x1, y1), (x2, y2), (0, 255, 0), int(round(frameHeight/300)), 8)
		return bboxes

	
	def process(self,frame):
		bboxes = self._getFaceBox(frame) 
		emotions = []
		boxes = []
		for i,bbox in enumerate(bboxes):
			w = bbox[2]-bbox[0]
			h = bbox[3]-bbox[1]
			padding_px = int(self.padding*max(h,w))
			face = frame[max(0,bbox[1]-padding_px):min(bbox[3]+padding_px,frame.shape[0]-1),max(0,bbox[0]-padding_px):min(bbox[2]+padding_px, frame.shape[1]-1)]
			face = face[ face.shape[0]//2 - face.shape[1]//2 : face.shape[0]//2 + face.shape[1]//2, :, :]
			resized_face = cv2.resize(face,self.INPUT_SIZE)
			blob = np.array([resized_face.astype(float)-self.MEANS])
			emotionPreds = self.emotionNet.predict(blob,verbose=False)
			emotion = self.emotionList[emotionPreds[0].argmax()]
			emotions.append(emotion)
			boxes.append(bbox)
			
		return emotions, boxes







