# T-Pad
- The T-Pad is a basic telemetry module that will track different metrics using 4 main sensors and then send those metrics to a web dashboard. 
- I made this project as an intro into sensors to use as reference to future projects with sensors and data being fed back to a main dashboard.

# How it works
- The board's brain is a RP2040 Zero that will then send info back to the computer via USB. The board features the following:
  -   A BME280 to track temperature and humidity
  -   A RP2040 as the brain
  -   An INA 219 to track voltage supply
  -   BH1750 to track light intensity
  -   A BMI 270 as a gyroscope and accelerometer

# The code
- The code is a basic python script that collects the data and dumps it as a JSON file
- The code also uses a modified BMI270 driver adapted by both AI and I to work with CircuitPython
- The javascript attached to the website then interprets the JSON sent from the python code
- This info is then sent to the dashboard
NOTE: the data in the site is example data

# How to build it yourself!
- Download the files
- Buy and manufacture the PCB
- Buy the sensors and the 2040 Zero
- Assemble and solder
- Transfer all the code
And then you have a fully functioning T-PAD
- note: the bmp180 driver can be found here: https://pypi.org/project/circuitpython-bmp180/#description
- note: the mpu-6050 driver can be found here: https://docs.circuitpython.org/projects/mpu6050/en/latest/

# Photos
Schematic:
<img width="2191" height="1225" alt="image" src="https://github.com/user-attachments/assets/36f65ffd-ce72-48c6-93a3-255ff315f49b" />

PCB:
<img width="941" height="615" alt="image" src="https://github.com/user-attachments/assets/8bff5954-e3d1-4da2-9cec-07dbab2783e8" />

# BOM
| Part | What it's for | Qty | Unit | Total | Vendor |
|---|---|---|---|---|---|
| PCB | The main board (Note: $5 coupon added which makes it $0) | 1 | $0.10 | $0.10 | PCBWay |
| BME280 | Temperature and Humidity Sensor | 1 | $4.70 | $4.70 | AliExpress |
| RP2040 | The main microcontroller | 1 | $4.24 | $4.24 | AliExpress |
| INA 219 | Power Supply Sensor | 1 | $1.34 | $1.34 | AliExpress |
| BH1750 | Light intensity sensor | 1 | $1.47 | $1.47 | AliExpress |
| BMI 270 | Accelerometer/Gyroscope | 1 | $4.53 | $4.53 | AliExpress |

