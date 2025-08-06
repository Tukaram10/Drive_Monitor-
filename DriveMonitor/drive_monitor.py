import shutil
import datetime
import pywhatkit
import configparser
import time
import os
import logging

# === Setup Logging ===
log_dir = "D:\\DriveMonitor\\logs"
os.makedirs(log_dir, exist_ok=True)
log_file = os.path.join(log_dir, "monitor.log")
logging.basicConfig(
    filename=log_file,
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

# === Load config with UTF-8 encoding ===
config = configparser.ConfigParser()
config_path = os.path.join(os.path.dirname(__file__), 'config.ini')
try:
    with open(config_path, encoding='utf-8') as f:
        config.read_file(f)
except Exception as e:
    logging.error(f"Failed to read config.ini: {e}")
    raise

# === Read values from config ===
try:
    drive = config['WHATSAPP']['drive']
    threshold = float(config['WHATSAPP']['threshold_percent'])
    phone = config['WHATSAPP']['phone']
    message = config['WHATSAPP']['message']
except Exception as e:
    logging.error(f"Error parsing config values: {e}")
    raise

def check_drive_space(drive, threshold_percent):
    try:
        total, used, free = shutil.disk_usage(drive)
        used_percent = (used / total) * 100
        logging.info(f"Checked {drive} drive: Used {used_percent:.2f}%")
        return used_percent >= threshold_percent
    except Exception as e:
        logging.error(f"Error checking drive space: {e}")
        return False

def send_whatsapp_message(message, phone):
    try:
        now = datetime.datetime.now()
        pywhatkit.sendwhatmsg(phone, message, now.hour, now.minute + 2)
        logging.info(f"WhatsApp message sent to {phone}")
    except Exception as e:
        logging.error(f"Failed to send WhatsApp message: {e}")

if __name__ == "__main__":
    logging.info("Drive monitor script started")
    if check_drive_space(drive, threshold):
        logging.warning(f"Drive {drive} exceeded threshold of {threshold}%")
        send_whatsapp_message(message, phone)
    else:
        logging.info(f"Drive {drive} is within safe limit")
