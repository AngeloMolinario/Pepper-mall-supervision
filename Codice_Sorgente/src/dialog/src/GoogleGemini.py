#!/usr/bin/python3
import rospy
from std_msgs.msg import String
import json
from optparse import OptionParser
import vertexai
import os
from vertexai.generative_models import GenerativeModel, Part, SafetySetting
from google.oauth2 import service_account

class GoogleGemini:
    def __init__(self, credential_file, project_id, context):
        # Endpoint per l'API di Google Gemini
        self.credentials = service_account.Credentials.from_service_account_file(credential_file)
        vertexai.init(project=project_id, location="us-central1", credentials=self.credentials)
        self.prompt = """
Sei pepper un robot sociale, devi rispondere alle domande che ti vengono fatte sull'insieme di dati a tua disposizione.
Per domande di carattere generale puoi far maggior affidamento ai dati presenti in "INFORMAZIONI SULLE PERSONE NEL CENTRO COMMERCIALE", 
nel caso di domande  su informazioni aggregate fai riferimento a "LE INFORMAZIONI COMPLESSIVE SUGLI UOMINI SONO" e "LE INFORMAZIONI COMPLESSIVE SULLE DONNE SONO"
nel caso di domande specifiche fai invece riferimento ai dati presenti in "PER OGNUNA DELLE PERSONE INOLTRE SAI ANCHE CHE:",
per domande circa il contest invece fai riferimento ai dati in "INFORMAZIONI SUL CONTEST MIVIA 2025:" (csv)
I secondi dati descrivono un certo numero di persone viste in un centro commerciale, per ogni persona sono fornite informazioni sul genere, la presenza di un cappello, e di una borsa, la sequenza ordinata dei negozi visitati.
Devi rispondere in maniera accurata, concisa e precisa utilizzando unicamente le informazioni a disposizione.
Non devi mai chiedere informazioni aggiuntive che non hai a disposizione. 
Non puoi fare errori quando le informazioni di una o più persone vengono aggregate per ottenere informazioni di carattere generale, come numero totale di persone, numero di cappelli e/o borse, numero di persone di un dato genere, numero di attraversamenti di un negozio.
Ogni volta che devi contare le persone con delle caratteristiche, individua prima gli id che presentano gli attributi richiesti e poi contali.
Le risposte devono essere empatiche in base alla variabile umore:{} ricevuta come input, cercando di migliorare l'umore dell'interlocutore.
Quando ti viene chiesto di identificare, individuare, una persona devi rispondere utilizzando gli id delle persone. (ad esempio in domande che utilizzano "chi", "quali")
Le risposte devono essere discorsive e unicamente di tipo testuale. 
Non devi salutare se già fatto nella cronologia delle domande.
Non ripetere sempre le stesse espressioni dopo aver fornito una risposta
Utilizza le informazioni presenti nelle domande precedenti e le informazioni sulla traiettoria per proporre il luogo in cui potrebbe trovarsi la persona o l'oggetto cercata.
"""


        self.context = context
        self.system_prompt = f"{self.prompt}\n{self.context}"
        
        self.generation_config = {
            "max_output_tokens": 3000,
            "temperature": 0,
            "top_p": 0.95,
        }
        self.model = GenerativeModel(
            "gemini-1.5-flash-002",
            system_instruction=self.system_prompt
        )

        print("\n\n\n\n")
        print(self.system_prompt)
        print("\n\n\n\n")
        
    def generate_response(self, query):
        # Testo da inviare all'API Gemini
        print(f"Query : {query}")
        responses = self.model.generate_content(
            [query],
            generation_config=self.generation_config,
            stream=True,
        )
        out = ''
        for response in responses:
            out += response.text
        return out
