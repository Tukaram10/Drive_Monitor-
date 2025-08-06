import win32serviceutil
import win32service
import win32event
import servicemanager
import subprocess
import os
import time

class DriveMonitorService(win32serviceutil.ServiceFramework):
    _svc_name_ = "DriveMonitorService"
    _svc_display_name_ = "Drive Space WhatsApp Alert"
    _svc_description_ = "Monitors E drive and sends WhatsApp alert if full."

    def __init__(self, args):
        win32serviceutil.ServiceFramework.__init__(self, args)
        self.hWaitStop = win32event.CreateEvent(None, 0, 0, None)
        self.running = True

    def SvcStop(self):
        self.ReportServiceStatus(win32service.SERVICE_STOP_PENDING)
        win32event.SetEvent(self.hWaitStop)
        self.running = False

    def SvcDoRun(self):
        servicemanager.LogMsg(servicemanager.EVENTLOG_INFORMATION_TYPE,
                              servicemanager.PYS_SERVICE_STARTED,
                              (self._svc_name_, "Starting service..."))

        while self.running:
            subprocess.call(['python', os.path.join(os.path.dirname(__file__), 'drive_monitor.py')])
            time.sleep(300)  # Check every 5 minutes

if __name__ == '__main__':
    win32serviceutil.HandleCommandLine(DriveMonitorService)
