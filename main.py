

# import streamlit as st
# import cv2
# import numpy as np
# import tempfile
# import os
# import ffmpeg

# st.set_page_config(page_title="📸 Media Maker (OpenCV)", layout="wide")
# st.title("📸 Media Maker")

# # Multiple image uploader
# image_files = st.file_uploader("Upload Images", type=["jpg", "jpeg", "png"], accept_multiple_files=True)
# # Video uploader
# video_file = st.file_uploader("Or Upload a Video", type=["mp4"])
# # Background audio
# audio_file = st.file_uploader("Upload Background Audio (optional)", type=["mp3", "wav"])


# def save_and_get_bytes(file_path):
#     with open(file_path, "rb") as f:
#         return f.read()


# # ---------------- MULTIPLE IMAGES TO VIDEO ----------------
# if image_files:
#     st.subheader("🖼️ Slideshow from Multiple Images")

#     temp_images = []
#     for img_file in image_files:
#         temp_image = tempfile.NamedTemporaryFile(delete=False, suffix="."+img_file.name.split(".")[-1])
#         temp_image.write(img_file.read())
#         temp_image.close()
#         temp_images.append(temp_image.name)

#     # Read first image to get frame size
#     first_img = cv2.imread(temp_images[0])
#     height, width, _ = first_img.shape

#     # Output video path
#     output_path = tempfile.NamedTemporaryFile(delete=False, suffix=".mp4").name

#     # OpenCV VideoWriter
#     fps = 24   # smooth playback
#     duration_per_img = 3  # 3 sec per image
#     out = cv2.VideoWriter(output_path, cv2.VideoWriter_fourcc(*'mp4v'), fps, (width, height))

#     for img_path in temp_images:
#         img = cv2.imread(img_path)
#         img = cv2.resize(img, (width, height))  # Resize all images
#         for _ in range(fps * duration_per_img):
#             out.write(img)

#     out.release()

#     # Merge audio if given
#     if audio_file:
#         temp_audio = tempfile.NamedTemporaryFile(delete=False, suffix="."+audio_file.name.split(".")[-1])
#         temp_audio.write(audio_file.read())
#         temp_audio.close()

#         final_path = tempfile.NamedTemporaryFile(delete=False, suffix=".mp4").name

#         # ✅ Correct audio merge
#         video_in = ffmpeg.input(output_path)
#         audio_in = ffmpeg.input(temp_audio.name)

#         (
#             ffmpeg
#             .output(video_in, audio_in, final_path,
#                     vcodec="libx264", acodec="aac",
#                     shortest=1, r=fps,
#                     **{'map': '0:v', 'map': '1:a'})  # ensure video+audio mapping
#             .overwrite_output()
#             .run()
#         )

#         output_path = final_path

#     st.video(output_path)
#     st.download_button("⬇️ Download Slideshow Video", save_and_get_bytes(output_path), "slideshow_video.mp4")


# # ---------------- VIDEO + AUDIO ----------------
# elif video_file:
#     st.subheader("🎥 Video detected - Adding/Replacing background sound")

#     temp_video = tempfile.NamedTemporaryFile(delete=False, suffix=".mp4")
#     temp_video.write(video_file.read())
#     temp_video.close()

#     if audio_file:
#         temp_audio = tempfile.NamedTemporaryFile(delete=False, suffix="."+audio_file.name.split(".")[-1])
#         temp_audio.write(audio_file.read())
#         temp_audio.close()

#         final_path = tempfile.NamedTemporaryFile(delete=False, suffix=".mp4").name

#         video_in = ffmpeg.input(temp_video.name)
#         audio_in = ffmpeg.input(temp_audio.name)

#         (
#             ffmpeg
#             .output(video_in, audio_in, final_path,
#                     vcodec="libx264", acodec="aac",
#                     shortest=1, r=24,
#                     **{'map': '0:v', 'map': '1:a'})  # map ensures correct streams
#             .overwrite_output()
#             .run()
#         )
#         output_path = final_path
#     else:
#         output_path = temp_video.name

#     st.video(output_path)
#     st.download_button("⬇️ Download Final Video", save_and_get_bytes(output_path), "final_video.mp4")






    
import streamlit as st
import cv2
import numpy as np
import tempfile
import os
import ffmpeg

st.set_page_config(page_title="📸 Media Maker (OpenCV)", layout="wide")
st.title("📸 Media Maker")

# Multiple image uploader
image_files = st.file_uploader("Upload Images", type=["jpg", "jpeg", "png"], accept_multiple_files=True)
# Video uploader (if directly uploading a video)
video_file = st.file_uploader("Or Upload a Video", type=["mp4"])
# Background audio
audio_file = st.file_uploader("Upload Background Audio (optional)", type=["mp3", "wav"])

def save_and_get_bytes(file_path):
    with open(file_path, "rb") as f:
        return f.read()

# ---------------- MULTIPLE IMAGES TO VIDEO ----------------
if image_files:
    st.subheader("🖼️ Slideshow from Multiple Images")

    temp_images = []
    for img_file in image_files:
        temp_image = tempfile.NamedTemporaryFile(delete=False, suffix="."+img_file.name.split(".")[-1])
        temp_image.write(img_file.read())
        temp_image.close()
        temp_images.append(temp_image.name)

    # Read first image to get frame size
    first_img = cv2.imread(temp_images[0])
    height, width, _ = first_img.shape

    # Output video path
    output_path = tempfile.NamedTemporaryFile(delete=False, suffix=".mp4").name

    # OpenCV VideoWriter
    fps = 24   # smooth playback
    duration_per_img = 3  # 3 sec per image
    out = cv2.VideoWriter(output_path, cv2.VideoWriter_fourcc(*'mp4v'), fps, (width, height))

    for img_path in temp_images:
        img = cv2.imread(img_path)
        img = cv2.resize(img, (width, height))  # Resize all images
        for _ in range(fps * duration_per_img):
            out.write(img)

    out.release()

    # Merge audio if given
    if audio_file:
        temp_audio = tempfile.NamedTemporaryFile(delete=False, suffix="."+audio_file.name.split(".")[-1])
        temp_audio.write(audio_file.read())
        temp_audio.close()

        final_path = tempfile.NamedTemporaryFile(delete=False, suffix=".mp4").name

        # ✅ Correct way (no chaining .input)
        video_in = ffmpeg.input(output_path)
        audio_in = ffmpeg.input(temp_audio.name)

        (
            ffmpeg
            .output(video_in, audio_in, final_path, vcodec="libx264", acodec="aac", shortest=None, r=fps)
            .overwrite_output()
            .run()
        )

        output_path = final_path

    st.video(output_path)
    st.download_button("⬇️ Download Slideshow Video", save_and_get_bytes(output_path), "slideshow_video.mp4")

# ---------------- VIDEO + AUDIO ----------------
elif video_file:
    st.subheader("🎥 Video detected - Adding/Replacing background sound")

    temp_video = tempfile.NamedTemporaryFile(delete=False, suffix=".mp4")
    temp_video.write(video_file.read())
    temp_video.close()

    if audio_file:
        temp_audio = tempfile.NamedTemporaryFile(delete=False, suffix="."+audio_file.name.split(".")[-1])
        temp_audio.write(audio_file.read())
        temp_audio.close()

        final_path = tempfile.NamedTemporaryFile(delete=False, suffix=".mp4").name

        # ✅ Correct way again
        video_in = ffmpeg.input(temp_video.name)
        audio_in = ffmpeg.input(temp_audio.name)

        (
            ffmpeg
            .output(video_in, audio_in, final_path, vcodec="libx264", acodec="aac", shortest=None, r=24)
            .overwrite_output()
            .run()
        )
        output_path = final_path
    else:
        output_path = temp_video.name

    st.video(output_path)
    st.download_button("⬇️ Download Final Video", save_and_get_bytes(output_path), "final_video.mp4")
