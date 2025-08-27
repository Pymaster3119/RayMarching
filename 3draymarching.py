import tkinter as tk
import math
import tqdm
import numpy as np
from pymetal import Metal
from PIL import Image, ImageTk
import time

WIDTH, HEIGHT = 1600, 1200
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

# Pass the kernel name explicitly to avoid attempting to regex-search the
# filename for a `kernel void <name>` declaration.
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
canvas = tk.Canvas(root, width=WIDTH, height=HEIGHT, bg="black")
canvas.pack()
def draw_scene():
    t = time.time()
    M.set_buffers([b_out_img, b_cambuf], threads=(WIDTH, HEIGHT, 1))
    M.run()

    # read back the GPU-written buffer into a numpy array
    img_buf = M.get_buffer(b_out_img, np.uint8)
    # ensure we have a contiguous array of the expected size
    img = np.array(img_buf, copy=False).reshape(HEIGHT, WIDTH)
    print(img.mean())
    print(img.std())

    pil_img = Image.fromarray(img, mode="L")
    tk_img = ImageTk.PhotoImage(pil_img)
    canvas.create_image(0, 0, anchor=tk.NW, image=tk_img)
    canvas.image = tk_img
    print("Render time:", time.time() - t)

button = tk.Button(root, text="Render Scene", command=draw_scene)
button.pack()
root.mainloop()
