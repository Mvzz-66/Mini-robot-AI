# Mini-robot-AI

### Gruppo Skynet

**Obiettivo:** creare un piccolo compagno AI con cui interagire.

Questo repository contiene il codice sorgente e la documentazione del progetto.
Il robot (BMO) funziona con due parti che comunicano in rete locale:

- un **PC** che fa da **server**: trascrive la voce (Whisper), ragiona (Ollama) e parla (Piper);
- un **Raspberry Pi** che fa da **client**: ascolta il microfono, riproduce la risposta e mostra il volto.

---

## Indice

1. [Obiettivi](#obiettivi)
2. [Idee chiave](#idee-chiave)
3. [Divisione del lavoro](#divisione-del-lavoro)
4. [Tecnologie utilizzate](#tecnologie-utilizzate)
5. [Installazione](#installazione)
   - [Come funziona](#come-funziona)
   - [PC (server)](#1-pc-server)
   - [Raspberry (client)](#2-raspberry-client)
   - [Modalità solo PC (test)](#modalità-solo-pc-test)
6. [Problemi comuni](#problemi-comuni)
7. [Risorse](#risorse)

---

## Obiettivi

| | Obiettivo | Responsabile |
| :---: | :--- | :--- |
| ☑ | Chatbot da terminale | **Massimiliano** |
| ☑ | Sviluppare il modulo (audio) | **Diego, Gabriele** |
| ☑ | Progettare AI (personalità, umorismo, sentimenti) | **Diego** |
| ☑ | Addestrare / affinare le risposte | **Massimiliano** |
| ☑ | Testing PC locale | **Tutti, ognuno sul proprio modulo** |
| ☑ | Integrare i moduli in un unico programma | **Massimiliano** |
| ☑ | Trovare componenti | **Tutti** |
| ☑ | Progettazione fisica (case, display) | **Niccolò, Gabriele** |
| ☐ | Implementazione fisica (assemblaggio) | **Tutti** |
| ☐ | Testing fisico | **Tutti** |

## Idee chiave

| | Idea |
| :---: | :--- |
| ☑ | Parlare |
| ☑ | Riconoscimento della voce |
| ☑ | Umorismo |
| ☑ | Sentimenti |

---

## Divisione del lavoro

### Massimiliano: AI e coordinamento
- Progettare l'AI (logica della conversazione, integrazione col modello Ollama)
- Addestrare / definire la personalità
- **Umorismo** e **Sentimenti**
- Gestione del repo e integrazione finale dei moduli
- **Implementazione fisica** (assemblaggio)
- Controllo compatibilità e budget della lista componenti

### Diego e Gabriele: audio
- **Parlare** (sintesi vocale con Piper)
- **Riconoscimento vocale** (Whisper sul server, Vosk sul Raspberry)
- Testing PC locale e su raspberry della parte audio
- **Implementazione fisica** (assemblaggio)
- Componenti hardware audio: microfono, speaker

### Niccolò: progettazione fisica e design
- **Progettazione fisica**: case, dimensioni, disposizione dei componenti, stampa 3D
- Display e interfaccia / espressioni del viso
- **Implementazione fisica** (assemblaggio)
- Componenti: display

---

## Tecnologie utilizzate

| Funzione | Dove gira | Tecnologia |
| :--- | :--- | :--- |
| Riconoscimento vocale (STT) | PC (server) | `faster-whisper` (modello `small`, riconosce italiano e inglese) |
| Parola di attivazione "ciao BMO" | Raspberry (client) | `vosk` (modello `vosk-model-small-it-0.22`) |
| LLM | PC (server) | `ollama` con `qwen3.5:4b` |
| Sintesi vocale (TTS) | PC (server) | `piper-tts` (voce italiana `it_IT-serena-high`) |
| API tra le due parti | PC (server) | `FastAPI` + `uvicorn`, endpoint `POST /talk` |
| Volto e microfono / altoparlante | Raspberry (client) | `tkinter` + `Pillow`, `sounddevice` |

Le impostazioni dei modelli (STT, TTS, LLM, prompt di BMO) sono in `robot/config.json`.

---

## Installazione

### Come funziona

<img width="2860" height="940" alt="architettura" src="https://github.com/user-attachments/assets/a2c6b390-c18f-4625-8f03-b5a8cb0c4688" />

Requisiti comuni:

- PC e Raspberry sono **nella stessa rete locale** (stesso Wi-Fi o stessa LAN).
- Conviene dare al PC un **indirizzo IP fisso** (o riservarlo nel router), perché il Raspberry lo usa per collegarsi.
- PC e Raspberry usano la **stessa chiave API** (`BMO_API_KEY`), che si sceglie al punto 1.7.

### 1. PC (server)

I comandi sono per **Windows (PowerShell)**. Per Linux e per i dettagli sull'avvio vedere anche [`avvio_server_api.md`](avvio_server_api.md).

#### 1.1 Prerequisiti (una volta sola)

Servono Python, Git e Ollama. Si possono installare dai siti ufficiali (python.org, git-scm.com, ollama.com/download) oppure con `winget`:

```powershell
winget install -e --id Python.Python.3.12
winget install -e --id Git.Git
winget install -e --id Ollama.Ollama
```

> Se Python si installa dal sito, spuntare **"Add Python to PATH"**. Si consiglia Python 3.12.

Dopo l'installazione **chiudere e riaprire il terminale**.

#### 1.2 Clonare il progetto

```powershell
git clone https://github.com/Mvzz-66/Mini-robot-AI.git
cd Mini-robot-AI
```

#### 1.3 Ambiente virtuale e dipendenze

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install fastapi uvicorn python-multipart python-dotenv ollama sounddevice soundfile faster-whisper piper-tts "av<17"
```

Se PowerShell blocca l'attivazione del venv, eseguire una volta:

```powershell
Set-ExecutionPolicy -Scope CurrentUser RemoteSigned
```

> `av<17` è necessario: con versioni più recenti `faster-whisper` dà l'errore `unexpected keyword argument 'metadata_errors'`.
>
> Su **Linux** servono anche le librerie di sistema per l'audio (su Arch: `sudo pacman -S portaudio libsndfile`) e si attiva il venv con `source .venv/bin/activate`.

#### 1.4 Scaricare il modello Ollama

```powershell
ollama pull qwen3.5:4b
ollama list
```

Il nome deve coincidere con `ai.model` in `robot/config.json`. Per verificare che Ollama sia attivo:

```powershell
curl.exe http://localhost:11434
```

Deve rispondere `Ollama is running`. Se non risponde, avviarlo dal menu Start oppure con `ollama serve`.

#### 1.5 Scaricare la voce di Piper

Nel repository c'è solo il file `it_IT-serena-high.onnx.json`: il modello `it_IT-serena-high.onnx` va scaricato dalla pagina [huggingface.co/committa/it_IT-serena-high](https://huggingface.co/committa/it_IT-serena-high) (sezione *Files and versions*).

Scaricare **entrambi** i file (`.onnx` e `.onnx.json`) e metterli nella **cartella principale del progetto**, accanto a `server.py`, sovrascrivendo il `.json` presente. I due file devono rimanere sempre insieme e della stessa versione.

#### 1.6 Modello Whisper

Il modello `small` di `faster-whisper` si scarica da solo **al primo avvio del server** (serve internet, e il primo avvio è più lento). Nessuna azione richiesta.

#### 1.7 Chiave API

La chiave non si ottiene da nessun servizio: la si sceglie. Generarne una casuale:

```powershell
python -c "import secrets; print(secrets.token_urlsafe(32))"
```

Salvarla in un file `.env` nella cartella principale del progetto (il file è già escluso da Git):

```powershell
Set-Content -Path .env -Value "BMO_API_KEY=la_tua_chiave" -Encoding ascii
```

Questa stessa chiave andrà usata sul Raspberry. **Non committarla** e non scriverla nel codice.

#### 1.8 Indirizzo IP del PC

```powershell
ipconfig
```

Annotare l'**indirizzo IPv4** della scheda di rete in uso (es. `192.168.1.50`): servirà sul Raspberry.

#### 1.9 Firewall

Windows deve lasciare entrare le connessioni sulla porta 8000 **solo nelle reti private**. Da PowerShell **come amministratore**:

```powershell
New-NetFirewallRule -DisplayName "BMO server" -Direction Inbound -Protocol TCP -LocalPort 8000 -Action Allow -Profile Private
```

In alternativa, alla prima esecuzione Windows chiede se consentire Python nel firewall: accettare solo per le **reti private**.

#### 1.10 Avvio del server

Dalla cartella principale del progetto, con il venv attivo (nel prompt deve comparire `(.venv)`) e con Ollama in esecuzione:

```powershell
python -m uvicorn server:app --host 0.0.0.0 --port 8000
```

- `--host 0.0.0.0` rende il server raggiungibile dal Raspberry. Per usarlo solo sul PC: `--host 127.0.0.1`.
- Se si cambia `.env` o il codice bisogna riavviare il server.
- La prima richiesta è più lenta perché i modelli si caricano in memoria.

Test rapido: aprire <http://127.0.0.1:8000/docs>, scegliere `POST /talk`, inserire la chiave in `x-api-key`, caricare un `.wav` ed eseguire. Altri test da terminale sono in [`avvio_server_api.md`](avvio_server_api.md).

### 2. Raspberry (client)

Il client è `rasberry/bmo.py`. Apre una finestra a schermo intero con il volto di BMO, quindi il Raspberry deve avere **display, microfono e altoparlante** collegati e una **sessione grafica** (Raspberry Pi OS con desktop). Si consiglia l'OS a 64 bit.

#### 2.1 Pacchetti di sistema

```bash
sudo apt update
sudo apt install -y git python3-venv python3-tk libportaudio2 libsndfile1 wget unzip
```

#### 2.2 Clonare il progetto

```bash
git clone https://github.com/Mvzz-66/Mini-robot-AI.git
cd Mini-robot-AI
```

#### 2.3 Ambiente virtuale e dipendenze

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install --upgrade pip
pip install sounddevice soundfile numpy requests vosk pillow psutil python-dotenv
```

> `psutil` serve solo per mostrare il volto "batteria in scarica" e il programma funziona anche senza.
>
> Al Raspberry **non servono** Ollama, Whisper e Piper: girano tutti sul PC.

#### 2.4 Modello Vosk italiano

Il modello deve stare **dentro la cartella `rasberry`**, con questo nome esatto:

```bash
cd rasberry
wget https://alphacephei.com/vosk/models/vosk-model-small-it-0.22.zip
unzip vosk-model-small-it-0.22.zip
rm vosk-model-small-it-0.22.zip
cd ..
```

Alla fine deve esistere `rasberry/vosk-model-small-it-0.22/`. Senza questa cartella il programma si ferma con l'errore `Modello italiano non trovato!`.

#### 2.5 Configurazione

Aprire `rasberry/bmo.py` e modificare, nella parte `CONFIGURAZIONE` in alto:

1. **`SERVER`**: mettere l'IP del PC annotato al punto 1.8:

   ```python
   SERVER = "http://192.168.1.50:8000/talk"
   ```

2. **`NUMERO_MICROFONO`**: l'indice del microfono. Per vedere l'elenco dei dispositivi audio:

   ```bash
   python -c "import sounddevice as sd; print(sd.query_devices())"
   ```

   Usare il numero della riga del microfono (quello con `in` maggiore di 0).

3. **Chiave API**: non va scritta in `bmo.py`. Creare un file `.env` nella cartella principale del progetto partendo dall'esempio:

   ```bash
   cp .env.example .env
   chmod 600 .env
   nano .env
   ```

   e inserire **lo stesso valore** del file `.env` del PC:

   ```
   BMO_API_KEY=la_tua_chiave
   ```

   Il file `.env` è escluso da Git: `git pull` non lo scarica, quindi va creato a mano su ogni dispositivo. La chiave va condivisa in privato.

   > Se `BMO_API_KEY` è già impostata nell'ambiente (es. in `~/.bashrc`), quel valore ha la precedenza sul `.env`.

#### 2.6 Verificare il collegamento con il PC

Con il server acceso sul PC:

```bash
curl -s -o /dev/null -w "%{http_code}\n" http://192.168.1.50:8000/docs
```

Deve stampare `200`. Se non risponde, controllare IP, rete e firewall del PC (punto 1.9).

#### 2.7 Avvio

Dalla cartella principale del progetto, con il venv attivo e **da un terminale della sessione grafica** del Raspberry:

```bash
python rasberry/bmo.py
```

Se si lavora da remoto via SSH, indicare lo schermo del Raspberry:

```bash
DISPLAY=:0 python rasberry/bmo.py
```

Uso:

- Dire **"ciao BMO"** per attivarlo, poi fare la domanda: una pausa di circa 1,5 secondi chiude la domanda.
- Dire **"spegni BMO"** (o "disattiva BMO") per metterlo in attesa.
- **F11** attiva/disattiva lo schermo intero, **Esc** esce dallo schermo intero.

### Modalità solo PC (test)

Per provare microfono, cervello e voce senza il Raspberry, sul PC (con il venv attivo e Ollama in esecuzione) si può usare:

```powershell
python main.py
```

Registra 5 secondi dal microfono del PC, risponde con l'altoparlante del PC e si ferma dicendo "esci".

---

## Problemi comuni

| Errore | Soluzione |
| :--- | :--- |
| `RuntimeError: Imposta la variabile d'ambiente BMO_API_KEY` (server) | Manca il file `.env` nella cartella principale o non contiene `BMO_API_KEY=...` (punto 1.7). |
| `Chiave API mancante!` (Raspberry) | Manca il file `.env` nella cartella principale o non contiene `BMO_API_KEY=...` (punto 2.5). |
| `ModuleNotFoundError: No module named 'dotenv'` | Il pacchetto si installa con `pip install python-dotenv`. |
| `No module named 'robot'` o `'input'` | Lanciare il server o `main.py` dalla cartella principale, non da una sottocartella. |
| `Failed to connect to Ollama` | Ollama non è avviato: aprirlo dal menu Start o eseguire `ollama serve`. |
| `model not found` | Eseguire `ollama pull qwen3.5:4b`, con lo stesso nome di `robot/config.json`. |
| Errore di Piper o file `.onnx` non trovato | Il modello `.onnx` e il suo `.onnx.json` vanno messi nella cartella principale (punto 1.5). |
| `unexpected keyword argument 'metadata_errors'` | Installare `av` in versione precedente: `pip install "av<17"`. |
| `401` / `API key non valida` | La chiave sul Raspberry (`BMO_API_KEY`) è diversa da quella nel `.env` del PC. Riavviare il server dopo ogni modifica. |
| Sul Raspberry: `Connection refused` o timeout | Server spento, IP in `SERVER` sbagliato, porta 8000 bloccata dal firewall o dispositivi su reti diverse. |
| `Modello italiano non trovato!` | La cartella `vosk-model-small-it-0.22` non è dentro `rasberry/` (punto 2.4). |
| Nessun suono o microfono che non registra | Controllare `NUMERO_MICROFONO` (punto 2.5) e il volume/uscita audio del Raspberry. |
| `_tkinter.TclError: no display name` | Il programma è stato lanciato senza sessione grafica: usare un terminale del desktop o `DISPLAY=:0` (punto 2.7). |
| Il volto resta sempre neutro | Il server non ha mandato l'header `X-AI-State`: controllare che sul PC giri l'ultima versione di `server.py`. |
| Porta 8000 già occupata | Windows: `netstat -ano \| findstr :8000`, oppure avviare con un'altra porta (`--port 8001`) e aggiornare `SERVER`. |

---

## Risorse

| Argomento | Link |
| :--- | :--- |
| STT | [Python: convert speech to text and text to speech (GeeksforGeeks)](https://www.geeksforgeeks.org/python/python-convert-speech-to-text-and-text-to-speech/) |
| STT | [Faster Whisper](https://github.com/SYSTRAN/faster-whisper) |
| STT | [Vosk: modelli](https://alphacephei.com/vosk/models) |
| LLM | [Ollama](https://ollama.com/) |
| LLM | [HuggingFace: qwen3.5:4b](https://huggingface.co/Qwen/Qwen3.5-4B) |
| LLM | [OpenAI: guida al testo](https://developers.openai.com/api/docs/guides/text) |
| LLM | [OpenAI: reference Chat](https://developers.openai.com/api/reference/resources/chat) |
| LLM | [OpenAI: tokenizer](https://platform.openai.com/tokenizer) |
| TTS | [TTS su PyPI](https://pypi.org/project/TTS/) |
| TTS | [Voce Piper it_IT-serena-high](https://huggingface.co/committa/it_IT-serena-high) |
