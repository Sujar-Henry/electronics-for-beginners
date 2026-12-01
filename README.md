# Electronics for Beginners

Code from my electronics series, where I learn hardware from scratch and build one small project per episode. Each episode has its own folder with the code I ran and the steps I followed.

| Episode | Project | Folder |
|---|---|---|
| 1 | Make a Raspberry Pi say hello on a small screen | [`episode-01-hello-screen`](episode-01-hello-screen) |

## Episode 1: say hello on a screen

A Raspberry Pi Zero 2 W is a very cheap, very small computer. In this episode it shows a message full-screen on a little HDMI display.

### What you need

- Raspberry Pi Zero 2 W
- microSD card, plus a way to plug it into your laptop
- A small HDMI screen (mine is 5 inches)
- HDMI cable and a mini-HDMI adapter (the Pi Zero has a mini-HDMI port)
- Power for the Pi and for the screen
- A Bluetooth mouse and keyboard
- A laptop, only for setting up the SD card

### Steps

1. **Install the operating system.** On your laptop, open [Raspberry Pi Imager](https://www.raspberrypi.com/software/), choose *Raspberry Pi Zero 2 W* as the device and *Raspberry Pi OS* (the version with the desktop), and write it to the microSD card.
2. **Put the card in the Pi.**
3. **Connect the screen.** HDMI cable into the screen, mini-HDMI adapter on the other end, adapter into the Pi.
4. **Plug both into power.** After a minute or so you should see a desktop.
5. **Connect your mouse and keyboard** over Bluetooth from the desktop.
6. **Open Thonny.** It comes with Raspberry Pi OS and is where you write and run Python.
7. **Paste in [`hello.py`](episode-01-hello-screen/hello.py), save it, and press Run.**

You should see your message fill the screen. Press `Esc` to close it.

### The code

```python
import tkinter as tk

w = tk.Tk()
w.configure(bg="black")
w.attributes("-fullscreen", True)

tk.Label(w, text="Hello, Sujar!",
         font=("Arial", 60),
         fg="white", bg="black").pack(expand=True)

w.bind("<Escape>", lambda e: w.destroy())
w.mainloop()
```

### Make it yours

- Change the message: edit the `text="Hello, Sujar!"` part.
- Change the text color: edit `fg="white"` (try `"cyan"` or `"yellow"`).
- Change the background: edit both `bg="black"` values.
- Make the text bigger or smaller: change the `60`.

Save and press Run again each time.

### If something goes wrong

- **No picture on the screen:** check the adapter is pushed all the way into the Pi's mini-HDMI port (the one nearest the SD card), and that the screen has its own power.
- **Stuck in full screen:** press `Esc`. That is what the `w.bind("<Escape>", ...)` line is for.

## Next

Episode 2: putting an image on the screen.
