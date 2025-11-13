import whisper
import os
from moviepy import VideoFileClip
import time
from openai import OpenAI
import cv2
import base64
import re
import shutil

# Function to upload file
def upload_video():
    try:
        # Try importing Google Colab files module
        from google.colab import files
        print("Running in Google Colab...")
        uploaded = files.upload()
        uploaded = list(uploaded.keys())
        return uploaded[0]
    except ImportError:
        # Local system fallback
        print("Running on local system...")
        filepath = input("Enter the full path of the video file: ")
        if os.path.isfile(filepath):
            print(f"File found: {filepath}")
            return [filepath]
        else:
            print("File not found. Please check the path.")
            return []


# Step 2: Extract Audio
def extract_audio(video_file, audio_file="audio.wav"):
    clip = VideoFileClip(video_file)
    clip.audio.write_audiofile(audio_file)
    print("Audio extracted:", audio_file)
    return audio_file

# Step 3: Transcribe Audio with timestamps
def transcribe_audio_with_timestamps(audio_file):
    model = whisper.load_model("base")
    result = model.transcribe(audio_file, word_timestamps=True)
    segments = result['segments']  # list of dicts with start, end, text
    print("Transcription done!")
    return segments

# Combine into one element
def combine_segments(segments):
    combined = {
        "start": segments[0]["start"],
        "end": segments[-1]["end"],
        "text": " ".join(item["text"] for item in segments)
    }
    return [combined]


def single_segment_to_list(combined):
    combined = combined[0]
    segments =combined["text"]
    return segments

#NOTES MAKER

def extract_keyframes(video_path, output_dir="keyframes", diff_threshold=20.0):
    # Agar output directory exist nahi karti, to bana do
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)

    cap = cv2.VideoCapture(video_path)
    success, prev_frame = cap.read()
    keyframes = []
    timestamps = []
    frame_count = 0
    fps = cap.get(cv2.CAP_PROP_FPS)

    while success:
        success, frame = cap.read()
        if not success:
            break

        diff = cv2.absdiff(cv2.cvtColor(prev_frame, cv2.COLOR_BGR2GRAY),
                           cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY))
        mean_diff = diff.mean()

        if mean_diff > diff_threshold:
            # Save keyframe as image
            frame_filename = os.path.join(output_dir, f"keyframe_{frame_count}.jpg")
            cv2.imwrite(frame_filename, frame)

            keyframes.append(frame_filename)
            timestamps.append(frame_count / fps)

            prev_frame = frame

        frame_count += 1

    cap.release()
    return keyframes, timestamps

# --- Gemini call with multiple frames, transcript, and audio reference ---
# --- Gemini call with multiple frames, transcript, and audio reference ---
def call_gemini_multimodal(frame_paths,segments):
    # Function to encode an image to base64
    def encode_image(image_path):
        with open(image_path, "rb") as image_file:
            return base64.b64encode(image_file.read()).decode('utf-8')

    # List of image paths
    image_paths =[os.path.join(frame_paths, f) for f in os.listdir(frame_paths) if f.endswith((".jpg", ".jpeg", ".png"))]


    # Prepare content list: prompt text + multiple images
    content_list = [
    {"type": "text", "text": "You are an expert note-Maker. Based on the  attached images, write "
                             "detailed structured notes  including key points,diagrams, "
                             "formulas and you can also you examples in hinglish for deep understanding and explanation"
                             "and do not start notes with 'Okay here are detailed notes on "
                             "based on the provided images with explanations and examples to enhance understanding.'   "
                             "just direct start the notes with topic name  and you can use ASCII ART for diagram"
                             " and flow chart representation but if you use ascii structure then i structly say use"
                             " good ascii structure strictly  you can also use emojies for better explanatation "
                             "instead of giving latex code or code formate of image with HTML tag paragraph in "
                             "response just write the content of image that you want to give"},
    {"type": "text", "text": f"Here is the transcript of the lecture:\n\n{segments}"}
    ]

    # Append each image as a separate content item
    for img_path in image_paths:
        base64_img = encode_image(img_path)
        content_list.append({
            "type": "image_url",
            "image_url": {"url": f"data:image/jpeg;base64,{base64_img}"}
        })


    client = OpenAI(
        api_key="AIzaSyAt2AaOP8qfR8RP1mLD8sNaQtEltg3_pcM",
        base_url="https://generativelanguage.googleapis.com/v1beta/openai/"
    )


    # Make the chat completion request
    response = client.chat.completions.create(
        model="gemini-2.5-pro",
        messages=[
            {
            "role": "user",
            "content": content_list
            }
        ],
    )
    try:
        return response
    except AttributeError:
        return str(response)

def clean_text(text):
  ai_text = text.choices[0].message.content
  # Remove all stars
  clean_text = re.sub(r"\*", "", ai_text)
  clean_text = re.sub(r"\#", "", clean_text)
  return clean_text

def delete_path(folder_path,video_path,audio_path):
    """
    Deletes a file or folder at the given path.
    Works for video, audio, or any folder.
    """
    if not os.path.exists(folder_path):
        print(f"Path does not exist: {folder_path}")
        return
    if not os.path.exists(audio_path):
        print(f"Path does not exist: {audio_path}")
        return
    if not os.path.exists(video_path):
        print(f"Path does not exist: {video_path}")
        return

    # If path is a file (video/audio)
    if os.path.isfile(video_path):
        os.remove(video_path)
        print(f"File deleted: {video_path}")

        # If path is a file (video/audio)
        if os.path.isfile(audio_path):
            os.remove(audio_path)
            print(f"File deleted: {audio_path}")

    # If path is a folder
    elif os.path.isdir(folder_path):
        shutil.rmtree(folder_path)
        print(f"Folder and all contents deleted: {folder_path}")



#Main pipe Line
# -------------------
# Main pipeline
# -------------------
if __name__ == "__main__":
    video_files = upload_video()
    #video_files = "/content/Types of faults in power system __ BE ELECTRIFIGHTER.mp4"
    print("Videos ready for processing:", video_files)

    audio_file = extract_audio(video_files)
    print(audio_file)
    time.sleep(3)

    segments = transcribe_audio_with_timestamps(audio_file)
    print(segments)
    time.sleep(3)

    combined = combine_segments(segments)
    print(combined)
    time.sleep(3)

    segments = single_segment_to_list(combined)
    print(segments)
    time.sleep(3)

    frames, times = extract_keyframes(video_files, output_dir="extracted_keyframes")
    note = call_gemini_multimodal("/content/extracted_keyframes",segments)
    clean_notes = clean_text(note)
    # Delete a folder
    delete_path("/content/extracted_keyframes", video_files, audio_file)