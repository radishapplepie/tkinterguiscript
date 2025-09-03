import tkinter as tk
import subprocess

def on_enter_press(event = None):
	user_input = entry.get()
	subprocess.run(user_input, shell=True, check=True)
	entry.delete(0, tk.END)
	
def bexit():
	window.destroy()
	
def fan_on():
	print("Turning on fan speed 1")
	subprocess.run("echo 1 | sudo tee /sys/class/thermal/cooling_device0/cur_state", shell=True, check=True)

		
def fan_off():
	print("Turning fan off. Be aware that a reboot may be required to have it run normally")
	subprocess.run("echo 0 | sudo tee /sys/class/thermal/cooling_device0/cur_state", shell=True, check=True)
	
def upscript():
	subprocess.run("python3 uu.py", shell = True, check = True)
	
def reboot():
	subprocess.run("sudo shutdown -r now", shell=True, check=True)
	window.destroy()
	
def shutdown():
	subprocess.run("sudo shutdown -h now", shell=True, check=True)
	window.destroy()

#main window
window = tk.Tk()
window.title("Gui script")

#frame for fan buttons
fan_button_frame = tk.Frame(window)
fan_button_frame.pack(pady = 5)

#frame for uu run button
uu_button_frame = tk.Frame(window)
uu_button_frame.pack(pady = 5)

#frame for reboot and shutdown buttons
reshut_button_frame = tk.Frame(window)
reshut_button_frame.pack(pady = 5)

#frame for input box
entry_frame = tk.Frame(window)
entry_frame.pack(pady = 0)
#label for input box
entry_label = tk.Label(entry_frame, text = "entry..")
entry_label.pack(side = tk.LEFT, padx = 0)
#input box specifics
entry = tk.Entry(entry_frame, width = 30)
entry.pack(side = tk.LEFT, padx = 10)
#so that pushing enter enters whatever is written in the box
entry.bind("<Return>", on_enter_press)

#frame for exit button
exit_button_frame = tk.Frame(window)
exit_button_frame.pack(pady = 10)

fanon = tk.Button(fan_button_frame, text = "Fan speed 1", command = fan_on)
fanon.pack(side = tk.LEFT, padx = 5)

fanoff = tk.Button(fan_button_frame, text = "Fan off", command = fan_off)
fanoff.pack(side = tk.LEFT, padx = 5)

uu = tk.Button(uu_button_frame, text = "uu script", command = upscript)
uu.pack(side = tk.LEFT, padx = 5)

restart = tk.Button(reshut_button_frame, text = "Reboot", command = reboot)
restart.pack(side = tk.LEFT, padx = 5)

turnoff = tk.Button(reshut_button_frame, text = "Shutdown", command = shutdown)
turnoff.pack(side = tk.LEFT, padx = 5)

exit = tk.Button(exit_button_frame, text = "Exit", command = bexit)
exit.pack(pady = 10)

window.mainloop()
