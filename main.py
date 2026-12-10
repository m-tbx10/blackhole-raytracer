import numpy as np
from PIL import Image

WIDTH = 400
HEIGHT = 300    

STRENGTH = 0.3
DT = 0.05
INNER = 1.5
OUTER = 4

# if doing manually can calulated by multiplying (height x width x 3)
arr = np.zeros((HEIGHT, WIDTH, 3), dtype=np.uint8)


# -- WAS USED IN STAGE 1 -------

# top_clr = np.array([10, 10, 40])
# bottom_clr = np.array([131, 131, 219])

# t = np.linspace(0, 1, HEIGHT)

# t_new = t[:, np.newaxis, np.newaxis]


# gradient = top_clr * (1-t_new) + bottom_clr * (t_new)

# arr_new = arr + gradient
# gradient_arr = arr_new.astype(np.uint8)

xs = np.linspace(-1, 1, WIDTH) * (WIDTH / HEIGHT)
ys = np.linspace(1, -1, HEIGHT) - 0.17

X, Y = np.meshgrid(xs, ys)
Z = np.ones_like(X)

unnormalized = np.stack((X, Y, Z), axis=-1)

dirs = unnormalized / np.linalg.norm(unnormalized, axis=-1, keepdims=True)

pos = np.zeros_like(dirs)
pos[:] = [0, 1, -6]

vel = dirs.copy()

hit = np.zeros((HEIGHT, WIDTH), dtype=bool)

disk = np.zeros_like(hit, dtype=bool)



for step in range(0, 301):
    arrow = -pos
    distance = np.linalg.norm(pos, axis=-1, keepdims=True)
    direction = arrow / distance
    pull = direction * (STRENGTH / distance**2)
    vel += pull * DT
    vel = vel / np.linalg.norm(vel, axis=-1, keepdims=True)
    y_before = pos[..., 1].copy()
    pos += vel * DT
    y_after = pos[..., 1]
    along_floor = np.sqrt(pos[..., 0]**2 + pos[..., 2]**2)
    hit = hit | ((distance[..., 0] < 1) & ~disk)
    disk = disk | (((y_before * y_after < 0) & ((along_floor > INNER) & (along_floor < OUTER))) & ~hit)
     
square_x = np.floor(vel[..., 0] * 8)
square_y = np.floor(vel[..., 1] * 8)




sum_square = (square_x + square_y) % 2

arr[sum_square == 1] = [220, 220, 220]
arr[sum_square == 0] = 40 

arr[disk] = [255, 150, 50]

arr[hit] = 0

# -- STAGE 1 CODE ---------

# to_ball = np.array([0, 0, 5])

# along = dirs @ to_ball

# gap_sq = to_ball @ to_ball - along**2

# mask = distance < 1

# arr[mask] = 0

im = Image.fromarray(arr)
im.save("out.png")

