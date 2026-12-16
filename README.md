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
| Item | Qty | Supplier | Cost/item | Total Cost | Link |
|---|---|---|---|---|---|
| BMP180 | 1 | AliExpress | $0.83 | $0.83 | [Link](https://www.aliexpress.com/item/1005002963592665.html?spm=a2g0o.cart.0.0.30cf38da4tNk5M&mp=1) |
| RP2040 | 1 | AliExpress | $4.66 | $4.66 | [Link](https://www.aliexpress.com/item/1005008120181701.html?spm=a2g0o.cart.0.0.30cf38da4tNk5M&mp=1) |
| INA219 | 1 | AliExpress | $1.23 | $1.23 | [Link](https://www.aliexpress.com/item/1005008562767125.html?spm=a2g0o.cart.0.0.30cf38da4tNk5M&mp=1) |
| BH1750 | 1 | AliExpress | $1.33 | $1.33 | [Link](https://www.aliexpress.com/item/1005006389610861.html?spm=a2g0o.cart.0.0.30cf38da4tNk5M&mp=1) |
| GY-521 | 1 | AliExpress | $1.21 | $1.21 | [Link](https://www.aliexpress.com/item/1005013120369570.html?spm=a2g0o.cart.0.0.30cf38da4tNk5M&mp=1) |
| PCB | 1 | JLPCB | $4.00 | $4.00 | |
| Estimated total shipping | 1 | | | $1.50 | |
| **Total** | | | | **$14.76** | |

