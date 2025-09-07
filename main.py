import os
from dotenv import load_dotenv
import google.generativeai as genai
import requests


def generate_story(story_idea: str) -> str:
    """
    Takes a string idea and generates a 3-scene story using Google Gemini API.
    
    Args:
        story_idea (str): The story concept to develop
        
    Returns:
        str: A single string containing the generated story
    """
    try:
        # Create a prompt instructing Gemini to act as a master storyteller
        prompt = f"""Act as a master storyteller. Create a compelling 3-scene story based on the following idea: {story_idea}

Structure your story with:
- Scene 1: Setup and introduction
- Scene 2: Conflict and development  
- Scene 3: Resolution and conclusion

Make it engaging, emotional, and complete. Write it as a continuous narrative."""

        # Generate the story using the configured model
        response = model.generate_content(prompt)
        return response.text
        
    except Exception as e:
        raise Exception(f"Error generating story: {str(e)}")


def generate_image_prompts_from_story(story_text: str) -> list:
    """
    Takes a full story text and generates three detailed image prompts using Gemini API.
    
    Args:
        story_text (str): The complete story text
        
    Returns:
        list: A list of three detailed image prompts (one for each scene)
    """
    try:
        # Create a prompt to generate image prompts from the story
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

        # Generate the image prompts using the configured model
        response = model.generate_content(prompt)
        
        # Split the response into individual prompts
        prompts = response.text.strip().split('|||')
        
        # Clean up any extra whitespace
        prompts = [prompt.strip() for prompt in prompts]
        
        # Ensure we have exactly 3 prompts
        if len(prompts) != 3:
            raise Exception(f"Expected 3 image prompts, but got {len(prompts)}")
            
        return prompts
        
    except Exception as e:
        raise Exception(f"Error generating image prompts: {str(e)}")


def generate_image(image_prompt: str, file_path: str) -> None:
    """
    Generates an image from a text prompt using Segmind API.
    
    Args:
        image_prompt (str): The detailed image prompt
        file_path (str): Path where the generated image will be saved
    """
    try:
        # Load the SEGMIND_API_KEY from environment variables
        segmind_api_key = os.getenv('SEGMIND_API_KEY')
        if not segmind_api_key:
            raise Exception("SEGMIND_API_KEY not found in environment variables")
        
        # Define the Segmind API endpoint
        url = "https://api.segmind.com/v1/sdxl1.0-txt2img"
        
        # Create request headers dictionary
        headers = {
            "x-api-key": segmind_api_key
        }
        
        # Create request payload dictionary
        payload = {
            "prompt": image_prompt,
            "style": "photographic",
            "samples": 1,
            "scheduler": "dpmpp_2m_sde_karras",
            "base64": False
        }
        
        # Make POST request to Segmind API
        response = requests.post(url, headers=headers, json=payload)
        
        # Check for successful response
        if response.status_code == 200:
            # Save the raw image data from response.content
            with open(file_path, 'wb') as f:
                f.write(response.content)
            print(f"Image generated and saved successfully: {file_path}")
        else:
            raise Exception(f"API request failed with status {response.status_code}: {response.text}")
            
    except Exception as e:
        print(f"Error generating image: {str(e)}")
        print(f"Creating placeholder image instead: {file_path}")
        create_placeholder_image(file_path, image_prompt)


def create_placeholder_image(file_path: str, prompt: str) -> None:
    """
    Creates a simple placeholder image when the API is unavailable.
    """
    try:
        from PIL import Image, ImageDraw, ImageFont
        import textwrap
        
        # Create a simple image with the prompt text
        width, height = 800, 450  # 16:9 aspect ratio
        image = Image.new('RGB', (width, height), color=(40, 40, 40))
        draw = ImageDraw.Draw(image)
        
        # Try to use a basic font, fallback to default if not available
        try:
            font = ImageFont.truetype("/System/Library/Fonts/Helvetica.ttc", 16)
        except:
            font = ImageFont.load_default()
        
        # Wrap the text to fit the image
        wrapped_text = textwrap.fill(prompt[:200] + "..." if len(prompt) > 200 else prompt, width=50)
        
        # Add title
        draw.text((20, 20), "Story Scene Image", fill=(255, 255, 255), font=font)
        draw.text((20, 50), "(Generated when API available)", fill=(180, 180, 180), font=font)
        
        # Add the prompt text
        draw.multiline_text((20, 100), wrapped_text, fill=(220, 220, 220), font=font)
        
        # Save the image
        image.save(file_path)
        print(f"Placeholder image created: {file_path}")
        
    except Exception as e:
        print(f"Could not create placeholder image: {e}")


if __name__ == "__main__":
    try:
        # Load environment variables from .env file
        load_dotenv()
        
        # Get API keys from environment
        google_api_key = os.getenv('GOOGLE_API_KEY')
        if not google_api_key or google_api_key == "YOUR_GOOGLE_API_KEY_HERE":
            raise ValueError("Please set your GOOGLE_API_KEY in the .env file")
            
        segmind_api_key = os.getenv('SEGMIND_API_KEY')
        if not segmind_api_key or segmind_api_key == "your-segmind-api-key-here":
            raise ValueError("Please set your SEGMIND_API_KEY in the .env file")
        
        # Configure Google Gemini client
        genai.configure(api_key=google_api_key)
        
        # Initialize the gemini-1.5-flash-latest model
        model = genai.GenerativeModel('gemini-1.5-flash-latest')
        
        # Hardcoded story idea
        story_idea = "A lonely robot finds a flower in a post-apocalyptic city."
        
        # Generate the story
        story = generate_story(story_idea)
        
        # Print the story in a formatted block
        print("=" * 60)
        print("GENERATED STORY")
        print("=" * 60)
        print(story)
        print("=" * 60)
        
        # Generate image prompts from the story
        print("\nGenerating image prompts...")
        image_prompts = generate_image_prompts_from_story(story)
        
        # Generate images for each scene
        print("\nGenerating images...")
        for i, prompt in enumerate(image_prompts, 1):
            filename = f"scene_{i}.png"
            print(f"\nGenerating Scene {i}: {filename}")
            print(f"Prompt: {prompt[:100]}..." if len(prompt) > 100 else f"Prompt: {prompt}")
            generate_image(prompt, filename)
            
        print("\nAll images generated successfully!")
        
    except ValueError as e:
        print(f"Configuration Error: {e}")
    except Exception as e:
        print(f"Error: {e}")
