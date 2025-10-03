import time
import win32gui
import psutil
import win32process
import pypresence

rpc = pypresence.Presence('1246306683303628831')
data = None

rpc.connect()

while True:
    def get_hwnds_for_pid (pid):
        def callback (hwnd, hwnds):
            if win32gui.IsWindowVisible (hwnd) and win32gui.IsWindowEnabled (hwnd):
                _, found_pid = win32process.GetWindowThreadProcessId (hwnd)
                if found_pid == pid:
                    hwnds.append (hwnd)
            return True
        hwnds = []
        win32gui.EnumWindows (callback, hwnds)
        return hwnds

    def get_map(mapster):
        programName = "amcsquad.exe"
        if mapster:
            programName = "mapster32.exe"
        
        p = [proc for proc in psutil.process_iter() if proc.name() == programName]
        p = p[0]

        windows = get_hwnds_for_pid(p.pid)
        windowsString = str(win32gui.GetWindowText(windows[0]))
        if mapster:            
            windowsSplit = windowsString.split("/")
            if len(windowsSplit) > 1:
                return windowsSplit[len(windowsSplit) - 1]
            if ".map" in windowsString:
                startString = windowsString.find(" - ")
                mapName = windowsString[startString+3:len(windowsString)]
                if mapName == "newboard.map":
                    return "new map"
                return mapName
            return "nothing currently"
        
        windowsSplit = windowsString.split(" - ")
        if len(windowsSplit) > 2:
            return windowsSplit[0]
        return "MAIN MENU"

    for proc in psutil.process_iter():
        match proc.name().lower():
            case "amcsquad.exe":
                map = get_map(False)
                detail = f"Currently in {map}"
                data = {"state": "On The AMC Squad", "details": detail, "large_image" : "https://i.imgur.com/X07sMyw.png", "large_text":"The AMC Squad"}
                break
            case "mapster32.exe":
                map = get_map(True)
                detail = f"Working on {map}"
                data = {"state": "On Mapster32", "details": detail, "large_image" : "https://i.imgur.com/XUTCx6x.png", "large_text":"Mapster32"}
                break
            case _:
                data = None

    if data:
        rpc.update(**data)
    else:
        rpc.clear()

    time.sleep(10)