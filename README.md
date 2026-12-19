# Mini-robot-AI

### Gruppo Skynet

**Obiettivo:** creare un piccolo compagno AI con cui interagire.

Questo repository contiene il codice sorgente e la documentazione del progetto.
Il README descrive la **fase locale su PC** (Windows).

---

## Indice

1. [Obiettivi](#obiettivi)
2. [Idee chiave](#idee-chiave)
3. [Milestone](#milestone)
4. [Divisione del lavoro](#divisione-del-lavoro)
5. [Tecnologie e sostituzioni previste](#tecnologie-e-sostituzioni-previste)
6. [Installazione (Windows)](#installazione-windows)
7. [Problemi comuni](#problemi-comuni)
8. [Risorse](#risorse)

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
- Controllo compatibilità e budget della lista componenti

### Diego e Gabriele: audio
- **Parlare** (sintesi vocale, es. `pyttsx3`)
- **Riconoscimento suoni** (voce con `SpeechRecognition`/`PyAudio` e rumori)
- Testing PC locale e su raspberry della parte audio
- Componenti hardware audio: microfono, speaker

### Niccolò: progettazione fisica e design
- **Progettazione fisica**: case, dimensioni, disposizione dei componenti, stampa 3D
- Display e interfaccia / espressioni del viso
- **Implementazione fisica** (assemblaggio)
- Componenti: display

---

## Tecnologie e sostituzioni previste

Per ora il progetto usa le librerie seguenti. Alcune verranno sostituite con alternative più adatte:

| Funzione | Libreria attuale | Sostituzione prevista |
| :--- | :--- | :--- |
| Sintesi vocale (TTS) | `pyttsx3` | `piper-tts` (voce italiana `it_IT-serena-high`) |
| Riconoscimento vocale (STT) | `SpeechRecognition` + `PyAudio` | `faster-whisper` (`PyAudio` resta per la registrazione) |
| LLM | `ollama` con `qwen2.5:1.5b` | nessuna |

---

## Installazione (Windows)


---

## Risorse

| Argomento | Link |
| :--- | :--- |
| STT | [Python: convert speech to text and text to speech (GeeksforGeeks)](https://www.geeksforgeeks.org/python/python-convert-speech-to-text-and-text-to-speech/) |
| STT | [Faster Whisper](https://github.com/SYSTRAN/faster-whisper) |
| LLM | [Ollama](https://ollama.com/) |
| LLM | [HuggingFace: qwen3.5:4b](https://huggingface.co/Qwen/Qwen3.5-4B) |
| LLM | [OpenAI: guida al testo](https://developers.openai.com/api/docs/guides/text) |
| LLM | [OpenAI: reference Chat](https://developers.openai.com/api/reference/resources/chat) |
| LLM | [OpenAI: tokenizer](https://platform.openai.com/tokenizer) |
| TTS | [TTS su PyPI](https://pypi.org/project/TTS/) |
