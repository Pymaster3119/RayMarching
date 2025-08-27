import tkinter as tk
import math
import tqdm
import numpy as np
from pymetal import Metal
from PIL import Image, ImageTk
import time
import os

WIDTH, HEIGHT = 3840, 2160
cam_pos = (0, 0, 0)
viewheight = 1
viewwidth = (WIDTH / HEIGHT) * viewheight

def make_camera():
    return np.array([
        np.float32(viewwidth),
        np.float32(viewheight),
        np.uint32(WIDTH).view(np.float32),
        np.uint32(HEIGHT).view(np.float32),
        np.float32(cam_pos[0]),
        np.float32(cam_pos[1]),
        np.float32(cam_pos[2])
    ], dtype=np.float32)

M = Metal("raymarch.metal", func_name="raymarch")

#Create buffers & stuff
def make_camera():
    return np.array([
        np.float32(viewwidth),
        np.float32(viewheight),
        np.uint32(WIDTH).view(np.float32),
        np.uint32(HEIGHT).view(np.float32),
        np.float32(cam_pos[0]),
        np.float32(cam_pos[1]),
        np.float32(cam_pos[2])
    ], dtype=np.float32)

out_img = np.zeros(WIDTH * HEIGHT, dtype=np.uint8)
cambuf = make_camera()

b_out_img = M.buffer(out_img)
b_cambuf = M.buffer(cambuf)


root = tk.Tk()
root.title("3D Ray Marching")

def draw_scene():
    t = time.time()
    # parse frame number safely
    try:
        frames = int(frame_num.get())
    except Exception:
        frames = 1

    for i in tqdm.trange(frames):
        b_time = M.buffer(np.array([i], dtype=np.float32))
        M.set_buffers([b_out_img, b_cambuf, b_time], threads=(WIDTH, HEIGHT, 1))
        M.run()

        # read back the GPU-written buffer into a numpy array
        img_buf = M.get_buffer(b_out_img, np.uint8)
        img = np.array(img_buf, copy=False).reshape(HEIGHT, WIDTH)

        pil_img = Image.fromarray(img, mode="L")
        pil_img.save(f"frames/render{i}.png", format="PNG")
    os.system(f"ffmpeg -framerate {framerate.get()} -i frames/render%d.png -c:v libx264 -pix_fmt yuv420p output.mp4")
    print("Render time:", time.time() - t)

frame_num = tk.StringVar(value='1')
lbl = tk.Label(root, text='Frames:')
lbl.pack(side='top', anchor='w', padx=8, pady=(8, 0))
frame_input = tk.Entry(root, textvariable=frame_num, width=10)
frame_input.pack(side='top', anchor='w', padx=8)

framerate = tk.StringVar(value='60')
lbl = tk.Label(root, text='Framerate:')
lbl.pack(side='top', anchor='w', padx=8, pady=(8, 0))
frame_input = tk.Entry(root, textvariable=framerate, width=10)
frame_input.pack(side='top', anchor='w', padx=8)

button = tk.Button(root, text="Render Scene", command=draw_scene)
button.pack(side='top', anchor='w', padx=8, pady=8)

root.mainloop()
