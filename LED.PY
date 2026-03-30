import serial
import time

# Replace COM port (Windows: COM3, Linux/Mac: /dev/ttyUSB0)
arduino = serial.Serial('COM3', 9600)
time.sleep(2)

print("Type 1 to turn LED ON")
print("Type 0 to turn LED OFF")
print("Type q to quit")

while True:
    command = input("Enter command: ")

    if command == '1':
        arduino.write(b'1')
    elif command == '0':
        arduino.write(b'0')
    elif command.lower() == 'q':
        break
    else:
        print("Invalid input")

arduino.close()