import serial.tools.list_ports


def get_usb_devices():
    return [port.device for port in serial.tools.list_ports.comports()]
