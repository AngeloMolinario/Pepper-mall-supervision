# Pepper Shopping Mall Guardian - Progetto di Cognitive Robotics

## 📋 Informazioni sul Progetto

**Università**: Università degli Studi di Salerno  
**Corso**: Cognitive Robotics  
**Anno Accademico**: 2024/2025  
**Gruppo**: Gruppo 1  

---

## 👥 Team di Sviluppo

Questo progetto è stato sviluppato dal **Gruppo 1** come progetto universitario per il corso di Cognitive Robotics presso l'Università degli Studi di Salerno.

---

## 🤖 Robot Utilizzato

Il progetto utilizza il robot **Pepper** di SoftBank Robotics, un robot umanoide sociale progettato per l'interazione con le persone. Pepper è equipaggiato con:
- Sensori di movimento e telecamere
- Capacità di riconoscimento vocale e sintesi vocale
- Sistema di dialogo interattivo
- Interfaccia NAOqi per il controllo e la programmazione

---

## 🎯 Descrizione del Progetto

Il progetto implementa un **assistente robotico interattivo per centri commerciali** in cui Pepper agisce come guardiano sociale. Il sistema combina un'architettura modulare che integra un sistema esterno di video analytics con le capacità dialogiche e sociali del robot Pepper.

### Scenario Applicativo

Un centro commerciale dotato di un sistema di videosorveglianza intelligente (sviluppato nell'ambito della Mivia 2025 Competition) che analizza in tempo reale la scena e le persone presenti, caratterizzandone gli attributi. Pepper, il guardiano robotico del centro commerciale, **riceve ed elabora i dati** provenienti dal sistema di video analytics per interagire con i visitatori e rispondere a domande specifiche.

**Nota**: Pepper non ha un sistema di sorveglianza integrato, ma utilizza i dati forniti dal sistema PAR (Pedestrian Attribute Recognition) sviluppato per il contest, fungendo da interfaccia conversazionale intelligente.

---

## 🔧 Funzionalità Principali

### 1. **Sistema di Video Analytics (Esterno - Mivia 2025 Competition)**
Il sistema di analisi video, sviluppato separatamente per la Mivia 2025 Competition, implementa tre funzionalità principali:

- **Detection (Rilevamento)**: Identificazione automatica delle persone presenti nella scena
- **Tracking (Tracciamento)**: Monitoraggio continuo dei movimenti delle persone nel centro commerciale
- **Pedestrian Attribute Recognition (Riconoscimento Attributi)**: Analisi delle caratteristiche delle persone:
  - Genere (riconoscimento dal corpo)
  - Presenza di borse
  - Presenza di cappelli

**Integrazione con Pepper**: I dati generati dal sistema PAR vengono esportati in **file JSON** che Pepper legge ed elabora. Questo approccio basato su file JSON permette al robot di accedere alle informazioni sulle persone presenti nel centro commerciale (numero, posizioni, attributi riconosciuti) in modo strutturato e facilmente processabile.

### 2. **Interazione Dialogica con Pepper**
Pepper utilizza i dati ricevuti dal sistema di video analytics per rispondere a domande relative al centro commerciale, tra cui:

- **Numero di persone** presenti nel centro commerciale (basato sui dati di tracking)
- **Ricerca di persone** con specifici attributi (es. "C'è una persona con un cappello?") utilizzando i dati PAR
- Informazioni sulla **Mivia 2025 Competition**:
  - Numero di gruppi partecipanti
  - Componenti dei gruppi
  - Classifica della competizione
  - Punteggi di ciascun gruppo

#### 🏆 Mivia 2025 Competition

Il sistema di tracking e riconoscimento attributi utilizzato in questo progetto è stato sviluppato nell'ambito della **Mivia 2025 Competition** - una competizione di Artificial Vision focalizzata su Person Tracking e Attribute Recognition.

**Repository GitHub**: [PAR_tracking](https://github.com/AngeloMolinario/PAR_tracking)

**Team della Competition (Gruppo 1)**:

- [Angelo Molinario](https://github.com/amolinario3)
- [Antonio Sessa](https://github.com/Antuke)
- [Massimiliano Ranauro](https://github.com/MassimilianoRanauro)
- [Pietro Martano](https://github.com/pietroemme)

**Tecnologie del Sistema PAR**:
- **YOLOv8**: Object detection per il rilevamento delle persone
- **BoT-SORT**: Algoritmo di tracking robusto per il tracciamento multi-persona
- **Multi-Task CNN**: Rete neurale personalizzata per il riconoscimento simultaneo di attributi (genere, borsa, cappello)
- **Line Crossing Detection**: Sistema di conteggio persone basato su attraversamento di linee virtuali

### 3. **Integrazione con AI Generativa**
Il sistema utilizza **Google Gemini 1.5 Flash** per gestire conversazioni naturali e contestuali, permettendo a Pepper di comprendere e rispondere in modo intelligente alle domande degli utenti.

### 4. **Riconoscimento Vocale**
Implementazione di **Google Speech Recognition API** per la comprensione del linguaggio naturale e l'interazione vocale con gli utenti.

---

## 🏗️ Architettura del Sistema

Il progetto è strutturato come un sistema ROS (Robot Operating System) con i seguenti moduli:

### Moduli Principali

1. **`dialog`**: Gestione del dialogo e dell'interazione con l'utente
   - Integrazione con Google Gemini per AI conversazionale
   - Gestione della memoria del bot
   - Interfaccia con NAOqi per il controllo di Pepper

2. **`emotion`**: Gestione delle emozioni e delle espressioni di Pepper

3. **`initialization`**: Inizializzazione del sistema e configurazione

4. **`launcher`**: Configurazione e avvio del sistema completo

5. **`tracking`**: Sistema di tracking delle persone e riconoscimento attributi

6. **`voice_detection`**: Rilevamento e riconoscimento vocale

---

## 💻 Tecnologie Utilizzate

### Software e Framework
- **ROS Noetic**: Framework per la robotica
- **Python 3.8**: Linguaggio di programmazione principale
- **NAOqi SDK**: SDK per il controllo del robot Pepper
- **TensorFlow**: Framework per il machine learning e il riconoscimento attributi
- **OpenCV**: Libreria per computer vision

### Servizi Cloud e API
- **Google Cloud Speech-to-Text**: Riconoscimento vocale
- **Google Gemini 1.5 Flash**: AI generativa per il dialogo
- **Vertex AI**: Piattaforma Google per l'AI

### Librerie Python
- `google-cloud-speech`: Integrazione con Google Speech API
- `vertexai`: Integrazione con Google Vertex AI
- `tensorflow`: Deep learning per il riconoscimento attributi
- `opencv-python`: Elaborazione immagini e video
- `speechrecognition`: Riconoscimento vocale
- `sounddevice`: Gestione audio
- `numpy`: Calcolo numerico

---

## 🚀 Come Utilizzare il Progetto

### Requisiti di Sistema

- **Sistema Operativo**: Ubuntu 20.04
- **Python**: 3.8
- **ROS**: Noetic
- **Robot Pepper** con accesso alla rete

### Installazione

1. **Creare l'ambiente Catkin**:
   ```bash
   mkdir -p pepper_workspace/src
   cd pepper_workspace
   catkin init
   ```

2. **Copiare il codice sorgente**:
   ```bash
   # Copiare il contenuto della cartella 'src' fornita nella cartella 'src' del workspace
   cp -r /path/to/Codice_Sorgente/src/* ./src/
   ```

3. **Installare le dipendenze Python**:
   ```bash
   pip install optparse-pretty
   pip install google-auth google-auth-oauthlib google-auth-httplib2
   pip install google-cloud-speech
   pip install vertexai
   pip install numpy
   pip install opencv-python
   pip install tensorflow
   pip install speechrecognition
   pip install sounddevice
   pip install requests
   ```

4. **Compilare il workspace**:
   ```bash
   catkin build
   source devel/setup.bash
   ```

### Configurazione

Prima di avviare il sistema, è necessario configurare il file `launcher.launch` nel package `launcher`:

1. **Google API Keys**: Inserire le chiavi API per:
   - Google Speech Recognition
   - Google Gemini 1.5 Flash
   - Vertex AI

   Le chiavi possono essere ottenute dalla console di Google Cloud Platform e Vertex AI.

2. **Indirizzo IP di Pepper**: Configurare l'indirizzo IP del robot Pepper nella rete locale

3. **Nome del Progetto**: Specificare il nome del progetto Google Cloud

### Avvio del Sistema

Per avviare il sistema completo:

```bash
cd pepper_workspace
catkin build
source devel/setup.bash
roslaunch launcher launcher.launch
```

Il sistema si avvierà e Pepper sarà pronto per interagire con gli utenti del centro commerciale.

---

## 🎓 Scelte Progettuali

### 1. **Architettura Modulare con ROS**
L'utilizzo di ROS permette una separazione chiara delle responsabilità tra i diversi moduli (dialogo, tracking, emozioni, ecc.) e facilita la comunicazione tra componenti attraverso il sistema di topic e servizi.

### 2. **Integrazione AI Generativa**
La scelta di Google Gemini 1.5 Flash consente di gestire conversazioni naturali e contestuali, rendendo l'interazione con Pepper più fluida e umana rispetto a sistemi basati su regole predefinite.

### 3. **Sistema di Tracking Multi-Attributo**
L'implementazione del riconoscimento di attributi multipli (genere, borse, cappelli) permette query complesse e personalizzate, aumentando l'utilità del sistema in scenari reali.

### 4. **Cloud-Based Speech Recognition**
L'utilizzo di Google Cloud Speech-to-Text garantisce un'elevata accuratezza nel riconoscimento vocale, supportando diverse lingue e accenti.

### 5. **Memoria Conversazionale**
Il modulo `BotMemory` mantiene il contesto della conversazione, permettendo a Pepper di fornire risposte coerenti e contestuali durante l'interazione.

---

## 📊 Casi d'Uso

### Scenario 1: Conteggio Persone
**Utente**: "Quante persone ci sono nel centro commerciale?"  
**Pepper**: Interroga il sistema di tracking e fornisce il numero esatto di persone rilevate.

### Scenario 2: Ricerca per Attributi
**Utente**: "C'è una donna con una borsa?"  
**Pepper**: Analizza i dati degli attributi riconosciuti e risponde se è presente una persona con quelle caratteristiche.

### Scenario 3: Informazioni sulla Competition
**Utente**: "Chi sta vincendo la Mivia 2025 Competition?"  
**Pepper**: Fornisce informazioni sulla classifica e i punteggi dei gruppi partecipanti.

---

## 📚 Documentazione Aggiuntiva

Per maggiori dettagli tecnici, consultare:
- **Technical Report**: `Technical report Gruppo 1.pdf`
- **Presentazione**: `Cognitive Robotics, Group 1 Presentation.pdf`
- **Codice Sorgente**: Cartella `Codice_Sorgente/`

---

## Authors

*   [Pietro Martano](https://github.com/pietroemme)
*   [Angelo Molinario](https://github.com/amolinario3)
*   [Massimiliano Ranauro](https://github.com/MassimilianoRanauro)
*   [Antonio Sessa](https://github.com/Antuke)