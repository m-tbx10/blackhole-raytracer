# Blackhole Raytracer

A black hole ray tracer in Python and NumPy. *One line on why you built it,
e.g. after my pygame orbit sim, I wanted to see real light bending in 3D.*

![blackhole](out.png)

## How it works
1. *One beam of light per pixel, fired from a camera*
2. *Gravity pulls each beam towards the hole every step, so light bends*
3. *Beams that fall in are black, beams that cross the disk glow, the rest show stars*
4. *No pixel loops: NumPy moves all beams at once*

## Stages
- [x] Stage 1: black sphere on a sky
- [x] Stage 2: gravitational lensing (Einstein ring)
- [x] Stage 3: accretion disk
- [x] Stage 4: disk glow, starfield, high resolution

## Performance
| Resolution | Beams     | Time   |
|------------|-----------|--------|
| 400×300    | 120,000   | 4.3 s  |
| 800×600    | 480,000   | 17.1 s |
| 1600×1200  | 1,920,000 | 66.6 s |

## Run it
    pip install -r requirements.txt
    python main.py
