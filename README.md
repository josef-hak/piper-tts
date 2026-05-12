# Piper TTS

## Install
~~~bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
~~~

## Usage
Input text to audo wav file
~~~bash
python tts.py "Hello world using Python" -o sample.wav
~~~

Text from file to audio wav file
~~~bash
python tts.py -f sample.txt -o sample.wav
~~~

Play the wav file from terminal (MacOS)
~~~bash
afplay sample.wav
~~~
