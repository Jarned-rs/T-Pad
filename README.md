# T-Pad
- The T-Pad is a basic telemetry module that will track different metrics using 4 main sensors and then send those metrics to a web dashboard. 
- I made this project as an intro into sensors to use as reference to future projects with sensors and data being fed back to a main dashboard.
- As a suggestion for myself (and for whoever uses this), I would try to incorporate ICs into it instead of using breakout modules

# How it works
- The board's brain is a RP2040 Zero that will then send info back to the computer via USB. The board features the following:
  -   A BMP180 to track pressure and temperature
  -   A RP2040 as the brain
  -   An INA 219 to track voltage supply when the Vin and Vout are connected to another circuit
  -   BH1750 to track light intensity
  -   A GY-521 as a gyroscope and accelerometer

# The code
- The code is a basic python script that collects the data and dumps it as a JSON file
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
<img width="1349" height="763" alt="image" src="https://github.com/user-attachments/assets/a01e956d-a38a-4fe3-ad73-150792fcaa12" />

PCB:
<img width="1025" height="610" alt="image" src="https://github.com/user-attachments/assets/b8af89d7-9e6d-4ae0-b5c2-0f4c110356cf" />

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

