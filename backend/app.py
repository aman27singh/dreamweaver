import os
import uuid
from flask import Flask, request, jsonify, send_file
from flask_cors import CORS
from dotenv import load_dotenv
import google.generativeai as genai
import requests
import time
from PIL import Image, ImageDraw, ImageFont
import textwrap

# Load environment variables
load_dotenv(dotenv_path='../.env')

app = Flask(__name__)
CORS(app)  # Enable CORS for React frontend

# Configure Google Gemini
google_api_key = os.getenv('GOOGLE_API_KEY')
if google_api_key:
    genai.configure(api_key=google_api_key)
    model = genai.GenerativeModel('gemini-1.5-flash-latest')

# Global variables to store current session data
current_session = {
    'story': None,
    'prompts': None,
    'images': [],
    'session_id': None
}


def generate_story(story_idea: str) -> str:
    """
    Takes a string idea and generates a 3-scene story using Google Gemini API.
    """
    try:
        prompt = f"""Act as a master storyteller. Create a compelling 3-scene story based on the following idea: {story_idea}

Structure your story with:
- Scene 1: Setup and introduction
- Scene 2: Conflict and development  
- Scene 3: Resolution and conclusion

Make it engaging, emotional, and complete. Write it as a continuous narrative."""

        response = model.generate_content(prompt)
        return response.text
        
    except Exception as e:
        raise Exception(f"Error generating story: {str(e)}")


def generate_image_prompts_from_story(story_text: str) -> list:
    """
    Takes a full story text and generates three detailed image prompts using Gemini API.
    """
    try:
        prompt = f"""Act as an expert prompt engineer for image generation. Read this story and generate three detailed, vivid image prompts - one for each scene.

STORY:
{story_text}

For each scene, create a detailed visual prompt that captures:
- The setting and atmosphere
- Key characters and their appearance
- Important objects or elements
- The mood and lighting
- Artistic style (cinematic, detailed, atmospheric)

Format your response with exactly three prompts separated by ||| (three pipe characters).

Example format:
Prompt for Scene 1|||Prompt for Scene 2|||Prompt for Scene 3

Make each prompt detailed and visual, suitable for AI image generation."""

        response = model.generate_content(prompt)
        prompts = response.text.strip().split('|||')
        prompts = [prompt.strip() for prompt in prompts]
        
        if len(prompts) != 3:
            raise Exception(f"Expected 3 image prompts, but got {len(prompts)}")
            
        return prompts
        
    except Exception as e:
        raise Exception(f"Error generating image prompts: {str(e)}")


def generate_image(image_prompt: str, file_path: str) -> bool:
    """
    Generates an image from a text prompt using Segmind API.
    Returns True if successful, False if fallback to placeholder was used.
    """
    try:
        segmind_api_key = os.getenv('SEGMIND_API_KEY')
        if not segmind_api_key:
            raise Exception("SEGMIND_API_KEY not found in environment variables")
        
        url = "https://api.segmind.com/v1/sdxl1.0-txt2img"
        
        headers = {
            "x-api-key": segmind_api_key
        }
        
        payload = {
            "prompt": image_prompt,
            "style": "photographic",
            "samples": 1,
            "scheduler": "dpmpp_2m_sde_karras",
            "base64": False
        }
        
        response = requests.post(url, headers=headers, json=payload)
        
        if response.status_code == 200:
            with open(file_path, 'wb') as f:
                f.write(response.content)
            return True
        else:
            raise Exception(f"API request failed with status {response.status_code}: {response.text}")
            
    except Exception as e:
        print(f"Error generating image: {str(e)}")
        create_placeholder_image(file_path, image_prompt)
        return False


def create_placeholder_image(file_path: str, prompt: str) -> None:
    """
    Creates a simple placeholder image when the API is unavailable.
    """
    try:
        width, height = 800, 450  # 16:9 aspect ratio
        image = Image.new('RGB', (width, height), color=(40, 40, 40))
        draw = ImageDraw.Draw(image)
        
        try:
            font = ImageFont.truetype("/System/Library/Fonts/Helvetica.ttc", 16)
        except:
            font = ImageFont.load_default()
        
        wrapped_text = textwrap.fill(prompt[:200] + "..." if len(prompt) > 200 else prompt, width=50)
        
        draw.text((20, 20), "Story Scene Image", fill=(255, 255, 255), font=font)
        draw.text((20, 50), "(Generated when API available)", fill=(180, 180, 180), font=font)
        draw.multiline_text((20, 100), wrapped_text, fill=(220, 220, 220), font=font)
        
        image.save(file_path)
        
    except Exception as e:
        print(f"Could not create placeholder image: {e}")


@app.route('/api/health', methods=['GET'])
def health_check():
    """Health check endpoint"""
    return jsonify({'status': 'healthy', 'message': 'Story + Vision Engine API is running'})


@app.route('/api/generate-story', methods=['POST'])
def api_generate_story():
    """Generate a story based on the provided idea"""
    try:
        data = request.get_json()
        if not data or 'story_idea' not in data:
            return jsonify({'error': 'story_idea is required'}), 400
        
        story_idea = data['story_idea']
        
        # Generate new session ID
        session_id = str(uuid.uuid4())
        
        # Generate the story
        story = generate_story(story_idea)
        
        # Update current session
        current_session.update({
            'story': story,
            'prompts': None,
            'images': [],
            'session_id': session_id
        })
        
        return jsonify({
            'success': True,
            'session_id': session_id,
            'story': story,
            'message': 'Story generated successfully'
        })
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/api/generate-images', methods=['POST'])
def api_generate_images():
    """Generate images for the current story"""
    try:
        data = request.get_json()
        session_id = data.get('session_id') if data else None
        
        if not current_session['story']:
            return jsonify({'error': 'No story found. Generate a story first.'}), 400
        
        if session_id and session_id != current_session['session_id']:
            return jsonify({'error': 'Invalid session ID'}), 400
        
        # Generate image prompts
        story = current_session['story']
        prompts = generate_image_prompts_from_story(story)
        current_session['prompts'] = prompts
        
        # Generate images
        images = []
        for i, prompt in enumerate(prompts, 1):
            filename = f"scene_{i}_{current_session['session_id']}.png"
            file_path = os.path.join('images', filename)
            
            success = generate_image(prompt, file_path)
            
            images.append({
                'scene': i,
                'filename': filename,
                'prompt': prompt,
                'generated': success,
                'url': f'/api/image/{filename}'
            })
        
        current_session['images'] = images
        
        return jsonify({
            'success': True,
            'session_id': current_session['session_id'],
            'images': images,
            'message': 'Images generated successfully'
        })
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/api/image/<filename>', methods=['GET'])
def get_image(filename):
    """Serve generated images"""
    try:
        file_path = os.path.join('images', filename)
        if os.path.exists(file_path):
            return send_file(file_path, mimetype='image/png')
        else:
            return jsonify({'error': 'Image not found'}), 404
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/api/session', methods=['GET'])
def get_session():
    """Get current session data"""
    return jsonify({
        'session_id': current_session['session_id'],
        'has_story': bool(current_session['story']),
        'has_images': len(current_session['images']) > 0,
        'story': current_session['story'],
        'images': current_session['images']
    })


@app.route('/api/generate-complete', methods=['POST'])
def api_generate_complete():
    """Generate both story and images in one request"""
    try:
        data = request.get_json()
        if not data or 'story_idea' not in data:
            return jsonify({'error': 'story_idea is required'}), 400
        
        story_idea = data['story_idea']
        
        # Generate new session ID
        session_id = str(uuid.uuid4())
        
        # Generate the story
        story = generate_story(story_idea)
        
        # Generate image prompts
        prompts = generate_image_prompts_from_story(story)
        
        # Generate images
        images = []
        for i, prompt in enumerate(prompts, 1):
            filename = f"scene_{i}_{session_id}.png"
            file_path = os.path.join('images', filename)
            
            success = generate_image(prompt, file_path)
            
            images.append({
                'scene': i,
                'filename': filename,
                'prompt': prompt,
                'generated': success,
                'url': f'/api/image/{filename}'
            })
        
        # Update current session
        current_session.update({
            'story': story,
            'prompts': prompts,
            'images': images,
            'session_id': session_id
        })
        
        return jsonify({
            'success': True,
            'session_id': session_id,
            'story': story,
            'images': images,
            'message': 'Story and images generated successfully'
        })
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500


if __name__ == '__main__':
    print("🚀 Starting Story + Vision Engine API Server...")
    print("📖 Story Generation: Google Gemini")
    print("🎨 Image Generation: Segmind SDXL")
    print("🌐 Frontend Ready: React Compatible")
    print("=" * 50)
    app.run(debug=True, host='0.0.0.0', port=5002)
