# AIML-Noise-Reduction
# Real-Time Audio Capture and Wi-Fi Streaming Using ESP32-S3

##  Overview

This project captures real-time audio using an INMP441 digital MEMS microphone interfaced with an ESP32-S3 microcontroller. The microphone communicates with the ESP32-S3 through the I2S protocol, allowing digital audio samples to be captured at a sampling rate of 16 kHz.

The ESP32-S3 transmits the captured audio wirelessly to a computer over Wi-Fi using TCP communication. A Python server running on the computer receives the audio data for further processing and noise reduction.

##  Components Required

- ESP32-S3 Zero S3FH4R2 Mini
- INMP441 I2S MEMS Microphone
- USB Type-C Cable
- Jumper Wires
- Breadboard
- Laptop/PC

## 🔌 Circuit Connections

| INMP441 | ESP32-S3 |
|---|---|
| VDD | 3.3V |
| GND | GND |
| SCK (BCLK) | GPIO 6 |
| WS (LRCLK) | GPIO 5 |
| SD (DOUT) | GPIO 4 |
| L/R | GND |

##  Working Principle

1. The INMP441 microphone captures surrounding sound and converts it into digital audio signals.
2. The ESP32-S3 receives these signals through the I2S communication interface.
3. Audio is sampled at 16 kHz with a 16-bit resolution.
4. The ESP32-S3 connects to a Wi-Fi network and establishes a TCP connection with a Python server running on the computer.
5. The server sends START and STOP commands to control audio streaming.
6. When streaming is enabled, the ESP32-S3 transmits raw PCM audio data to the computer.
7. The received audio can then be used for further processing, including noise reduction and audio analysis.

##  System Architecture

```text
      INMP441 Microphone
               |
               | I2S
               v
           ESP32-S3
               |
          Audio Capture
            (16 kHz)
               |
               | Wi-Fi
               v
         TCP Connection
               |
               v
        Python Server (PC)
               |
               v
       Audio Processing
       / Noise Reduction
```

## Technologies Used

- **Hardware:** ESP32-S3, INMP441
- **Programming:** C/C++ and Python
- **Communication:** I2S, Wi-Fi and TCP/IP
- **Development Environment:** Arduino IDE

## 🔧 Audio Configuration

| Parameter | Value |
|---|---|
| Sampling Rate | 16 kHz |
| Bit Depth | 16-bit |
| Channel | Left |
| Chunk Size | 512 samples |
| Audio Format | Raw PCM |
| Server Port | 5000 |

##  Future Scope

- Real-time audio noise reduction.
- Audio waveform visualization.
- Audio recording and playback.
- Integration of machine-learning-based noise suppression.
- Optimization of wireless audio streaming.
