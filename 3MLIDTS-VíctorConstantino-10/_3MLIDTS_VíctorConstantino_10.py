import tkinter as tk
from tkinter import messagebox
import serial
import threading
import time

arduino_port = "COM3"
baud_rate = 9600
arduino = None

def conectar():

    global arduino

    try:

        arduino = serial.Serial(
            arduino_port,
            baud_rate
        )

        time.sleep(2)

        estado_label.config(
            text="Arduino conectado"
        )

        hilo = threading.Thread(
            target=leer_temperatura
        )

        hilo.daemon = True
        hilo.start()

    except Exception as e:

        messagebox.showerror(
            "Error",
            str(e)
        )

def leer_temperatura():

    global arduino

    while True:

        try:

            if arduino.in_waiting:

                temperatura = arduino.readline().decode().strip()

                temp_label.config(
                    text=f"Temperatura: {temperatura} °C"
                )

        except:
            pass

def led_on():

    if arduino and arduino.is_open:

        arduino.write(b'b')

def led_off():

    if arduino and arduino.is_open:

        arduino.write(b'a')

ventana = tk.Tk()

ventana.title("Control Arduino")

ventana.geometry("400x300")

titulo = tk.Label(
    ventana,
    text="Arduino + LCD + LM35",
    font=("Arial",18)
)

titulo.pack(pady=10)

estado_label = tk.Label(
    ventana,
    text="Desconectado",
    font=("Arial",12)
)

estado_label.pack(pady=5)

temp_label = tk.Label(
    ventana,
    text="Temperatura: -- °C",
    font=("Arial",16)
)

temp_label.pack(pady=20)

btnConectar = tk.Button(
    ventana,
    text="Conectar",
    width=20,
    height=2,
    command=conectar
)

btnConectar.pack(pady=5)

btnLedOn = tk.Button(
    ventana,
    text="LED ON",
    width=20,
    height=2,
    command=led_on
)

btnLedOn.pack(pady=5)

btnLedOff = tk.Button(
    ventana,
    text="LED OFF",
    width=20,
    height=2,
    command=led_off
)

btnLedOff.pack(pady=5)

ventana.mainloop()
