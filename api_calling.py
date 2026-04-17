from google import genai
from dotenv import load_dotenv
import os
from PIL import Image
import io
from gtts import gTTS

load_dotenv()

api_key=os.getenv("GEMINI_API_KEY")

client = genai.Client(api_key=api_key)


def note_generator(images):
    pil_images = [Image.open(i) for i in images]

    prompt = """You are a highly accurate OCR + summarization assistant.

                The user uploaded an image containing notes (possibly handwritten).

                Instructions:
                - Carefully extract text even if handwriting is unclear
                - Correct minor spelling mistakes automatically
                - Understand the meaning, not just the words
                - Summarize the content in a simple and structured way

                Output format:
                - Topic:
                - Summary:
                - Key Points:

                Keep it short and useful for quick revision. """
    
    response = client.models.generate_content(
        model ="gemini-3-flash-preview",
        contents=[pil_images,prompt]
    )
    return response.text

def audio(text):

    speech = gTTS(text,lang='en',slow=False)

    audio_buffer=io.BytesIO()
    speech.write_to_fp(audio_buffer)

    return audio_buffer


def quiz_gen(images, difficulty):
    pil_images = [Image.open(i) for i in images]

    prompt = f"""You are an expert educator and quiz generator.

Based on the provided images (notes), generate exactly 5 quiz questions.

Difficulty Level: {difficulty}

Requirements:
- All questions MUST match the given difficulty level ({difficulty})
- Use a mix of conceptual and factual questions
- Make questions clear and concise
- Provide 4 options (A, B, C, D)
- Only ONE correct answer
- Include the correct answer

Output format (strictly follow Markdown):

## Quiz

### Q1 ({difficulty})
Question text here?

A) Option  
B) Option  
C) Option  
D) Option  

**Answer:** A  

---

(Continue until 5 questions)

Important:
- Do not repeat questions
- Do not add explanations
- Keep clean Markdown format
"""

    # ✅ Correct format
    contents = [prompt] + pil_images

    response = client.models.generate_content(
        model="gemini-3-flash-preview",
        contents=contents
    )

    return response.text