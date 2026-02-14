from pillow import Image, ImageDraw, ImageFont
import numpy as np
import moviepy.editor as mpy
import math
import random
import os

WHEEL_SIZE = 500
CENTER = WHEEL_SIZE // 2
RADIUS = CENTER - 10
FPS = 30
DURATION = 3  
FONT = ImageFont.truetype("arial.ttf", 32)

def get_color(i):
    base_colors = [
        "#e6194b", "#3cb44b", "#ffe119", "#4363d8", "#f58231",
        "#911eb4", "#46f0f0", "#f032e6", "#bcf60c", "#fabebe"
    ]
    return base_colors[i % len(base_colors)]

def easing(t):
    return 1 - (1 - t) ** 3

def get_dynamic_font(option, max_width, base_size=32, min_size=12):
    size = base_size
    font = ImageFont.truetype("arial.ttf", size)
    while size > min_size:
        text_bbox = font.getbbox(option)
        text_width = text_bbox[2] - text_bbox[0]
        if text_width <= max_width:
            break
        size -= 2
        font = ImageFont.truetype("arial.ttf", size)
    return font

def draw_frame(options, winner_index, rotation_deg):
    angle_per_segment = 360 / len(options)

    img = Image.new("RGB", (WHEEL_SIZE, WHEEL_SIZE), "white")
    draw = ImageDraw.Draw(img)

    for i, option in enumerate(options):
        start_angle = i * angle_per_segment + rotation_deg
        end_angle = start_angle + angle_per_segment
        draw.pieslice([10, 10, WHEEL_SIZE - 10, WHEEL_SIZE - 10], start=start_angle, end=end_angle, fill=get_color(i))

        angle = math.radians((start_angle + end_angle) / 2)
        text_x = CENTER + math.cos(angle) * RADIUS * 0.6
        text_y = CENTER + math.sin(angle) * RADIUS * 0.6

        arc_length = (angle_per_segment * math.pi * RADIUS) / 180 * 0.9  
        font = get_dynamic_font(option, arc_length)
        text_bbox = draw.textbbox((0, 0), option, font=font)
        text_width = text_bbox[2] - text_bbox[0]
        text_height = text_bbox[3] - text_bbox[1]
        draw.text(
            (text_x - text_width / 2, text_y - text_height / 2),
            option,
            fill="black",
            font=font
        )
    draw.ellipse([CENTER - 10, CENTER - 10, CENTER + 10, CENTER + 10], fill="black")

    arrow_height = 30
    arrow_width = 20
    inset = 15  
    arrow_tip_y = 10 + inset 
    arrow_base_y = arrow_tip_y - arrow_height
    draw.polygon([
        (CENTER, arrow_tip_y),
        (CENTER - arrow_width // 2, arrow_base_y),
        (CENTER + arrow_width // 2, arrow_base_y) 
    ], fill="black")

    return np.array(img)

def generate_wheel_mp4(options, filename='wheel.mp4'):


    winner_index = random.randint(0, len(options) - 1)

    angle_per_segment = 360 / len(options)
    seg_start = winner_index * angle_per_segment
    seg_end = seg_start + angle_per_segment
    winner_angle_in_segment = random.uniform(seg_start, seg_end)
    final_angle = 270 - winner_angle_in_segment

    winner = options[winner_index]

    total_spins = random.randint(3, 6)
    start_angle = random.uniform(0, 360)
    total_rotation = total_spins * 360 + (final_angle - start_angle)

    frames = []
    num_frames = DURATION * FPS

    for frame_idx in range(num_frames):
        t = frame_idx / num_frames
        eased_t = easing(t)
        current_rotation = start_angle + total_rotation * eased_t
        frame = draw_frame(options, winner_index, current_rotation)
        frames.append(frame)

    # Create MP4
    clip = mpy.ImageSequenceClip(frames, fps=FPS)
    clip.write_videofile(filename, codec='libx264', audio=False, bitrate="5000k")

    return winner