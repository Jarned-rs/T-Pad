import board
import busio
import time
import json

from adafruit_bmp180 import adafruit_bmp180
import adafruit_ina219
import adafruit_bh1750
import adafruit_mpu6050

i2c = busio.I2C(scl=board.GP9, sda=board.GP8)


def initialise_sensor(constructor):
    try:
        return constructor()
    except (OSError, ValueError, RuntimeError) as error:
        print("Sensor initialisation failed:", error)
        return None


def read_sensor(sensor, attribute):
    if sensor is None:
        return None, "unavailable"

    try:
        return getattr(sensor, attribute), "ok"
    except (OSError, ValueError, RuntimeError):
        return None, "read_error"


bmp180 = initialise_sensor(lambda: adafruit_bmp180.Adafruit_BMP180_I2C(i2c))
ina219 = initialise_sensor(lambda: adafruit_ina219.INA219(i2c))
bh1750 = initialise_sensor(lambda: adafruit_bh1750.BH1750(i2c))
mpu6050 = initialise_sensor(lambda: adafruit_mpu6050.MPU6050(i2c))


while True:
    temperature, temperature_status = read_sensor(bmp180, "temperature")
    pressure, pressure_status = read_sensor(bmp180, "pressure")

    bus_voltage, bus_voltage_status = read_sensor(ina219, "bus_voltage")
    shunt_voltage, shunt_voltage_status = read_sensor(ina219, "shunt_voltage")
    current, current_status = read_sensor(ina219, "current")
    power, power_status = read_sensor(ina219, "power")

    light_lux, light_status = read_sensor(bh1750, "lux")

    acceleration, acceleration_status = read_sensor(mpu6050, "acceleration")
    gyro, gyro_status = read_sensor(mpu6050, "gyro")

    data = {
        "timestamp": time.monotonic(),
        "sensors": {
            "bmp180": {
                "temperature": temperature,
                "pressure": pressure
            },
            "ina219": {
                "bus_voltage": bus_voltage,
                "shunt_voltage": shunt_voltage,
                "current": current,
                "power": power
            },
            "bh1750": {
                "light_lux": light_lux
            },
            "mpu6050": {
                "acceleration": acceleration,
                "gyro": gyro
            }
        },
        "status": {
            "bmp180": "ok" if bmp180 is not None else "unavailable",
            "ina219": "ok" if ina219 is not None else "unavailable",
            "bh1750": "ok" if bh1750 is not None else "unavailable",
            "mpu6050": "ok" if mpu6050 is not None else "unavailable"
        },
        "reading_status": {
            "temperature": temperature_status,
            "pressure": pressure_status,
            "bus_voltage": bus_voltage_status,
            "shunt_voltage": shunt_voltage_status,
            "current": current_status,
            "power": power_status,
            "light_lux": light_status,
            "acceleration": acceleration_status,
            "gyro": gyro_status
        }
    }

    print(json.dumps(data))
    time.sleep(1)
