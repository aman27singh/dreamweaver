# Story + Vision Engine

A complete AI-powered creative platform that generates compelling 3-scene stories with matching visual imagery using Google Gemini and Segmind APIs.

## 🏗️ Project Structure

```
dream/
├── backend/                 # Flask API Server
│   ├── app.py              # Main API application
│   ├── images/             # Generated images storage
│   └── .env                # Environment variables
├── frontend/               # React App (to be created)
├── main.py                 # Original standalone script
├── requirements.txt        # Python dependencies
├── .env                   # Environment variables
└── README.md              # This file
```

## 🔧 Setup Instructions

### Backend Setup

1. **Install Python Dependencies**:
```bash
pip3 install -r requirements.txt
```

2. **Configure Environment Variables**:
   - Copy your API keys to `backend/.env`:
```env
GOOGLE_API_KEY="your-google-api-key"
SEGMIND_API_KEY="your-segmind-api-key"
```

3. **Start the Backend API Server**:
```bash
cd backend
python3 app.py
```

The API server will run on `http://localhost:5001`

### Frontend Setup (React)

1. **Create React App** (in the root directory):
```bash
npx create-react-app frontend
cd frontend
```

2. **Install Additional Packages**:
```bash
npm install axios
```

3. **Start Development Server**:
```bash
npm start
```

The React app will run on `http://localhost:3000`

## 📚 API Endpoints

### Base URL: `http://localhost:5001/api`

### Endpoints:

1. **Health Check**
   - `GET /health`
   - Returns API status

2. **Generate Story Only**
   - `POST /generate-story`
   - Body: `{"story_idea": "your story concept"}`
   - Returns: `{session_id, story}`

3. **Generate Images for Current Story**
   - `POST /generate-images`
   - Body: `{"session_id": "session-id"}`
   - Returns: `{images: [{scene, filename, prompt, url}]}`

4. **Generate Complete Story + Images**
   - `POST /generate-complete`
   - Body: `{"story_idea": "your story concept"}`
   - Returns: `{session_id, story, images}`

5. **Get Image**
   - `GET /image/{filename}`
   - Returns: PNG image file

6. **Get Current Session**
   - `GET /session`
   - Returns: Current session data

## 🎯 React Frontend Integration Examples

### Basic API Call Example:

```javascript
// Generate complete story + images
const response = await fetch('http://localhost:5001/api/generate-complete', {
  method: 'POST',
  headers: {
    'Content-Type': 'application/json',
  },
  body: JSON.stringify({
    story_idea: 'A lonely robot finds a flower in a post-apocalyptic city'
  })
});

const data = await response.json();
console.log(data.story);        // Generated story
console.log(data.images);       // Array of image data
```

### Image Display Example:

```javascript
// Display generated images
{data.images?.map(image => (
  <img 
    key={image.scene}
    src={`http://localhost:5001${image.url}`}
    alt={`Scene ${image.scene}`}
    style={{width: '100%', maxWidth: '800px'}}
  />
))}
```

## 🚀 Features

- **Story Generation**: Google Gemini creates compelling 3-scene narratives
- **Image Generation**: Segmind SDXL produces photographic-quality scene images
- **RESTful API**: Clean endpoints for frontend integration
- **Session Management**: Track story and image generation sessions
- **CORS Enabled**: Ready for React frontend communication
- **Error Handling**: Graceful fallbacks and error responses
- **Real-time Generation**: Generate stories and images on demand

## 🔑 Environment Variables

```env
GOOGLE_API_KEY="your-google-gemini-api-key"
SEGMIND_API_KEY="your-segmind-api-key"
```

## 📱 Frontend Development Tips

1. **State Management**: Use React hooks to manage story and image data
2. **Loading States**: Show loading indicators during API calls
3. **Error Handling**: Display user-friendly error messages
4. **Image Loading**: Handle image loading states and errors
5. **Responsive Design**: Make the UI work on all screen sizes

## 🧪 Testing the API

You can test the API using curl:

```bash
# Health check
curl http://localhost:5001/api/health

# Generate complete story + images
curl -X POST http://localhost:5001/api/generate-complete \
  -H "Content-Type: application/json" \
  -d '{"story_idea": "A robot finds a flower"}'
```

## 📄 Original Standalone Script

The original `main.py` script is still available for command-line usage:

```bash
python3 main.py
```

This will generate a story and images directly to files in the current directory.

## 🎨 Generated Content

- **Stories**: Emotional, 3-scene narratives with setup, conflict, and resolution
- **Images**: High-quality photographic-style images matching each scene
- **Format**: Stories in text, Images in PNG format (800x450, 16:9 aspect ratio)

Your Story + Vision Engine is now ready for React frontend development! 🎉

## ✨ Magical Storybook Interface

We've created a premium, enchanted interface that transforms your app into a magical storybook experience:

### 🎨 Design Features:
- **Dark Fantasy Theme**: Deep navy starfield background with twinkling stars
- **Ancient Book Interface**: Open parchment pages with textured backgrounds
- **Magical Animations**: Animated quill, floating dust particles, and glowing effects
- **Premium Typography**: Elegant serif fonts (Cinzel & Lora) for an authentic feel
- **Alchemist Experience**: Users feel like scribes breathing life into stories

### 📚 Interface Components:

**Left Page - "The Spark of Creation"**:
- Story idea input (looks like parchment with lines)
- Sacred ingredients: Genre, Tone, and Art Style selectors
- "Weave the Tale" transmutation button with golden glow

**Right Page - "The Unfolding Vision"**:
- Empty state with sparkling magical symbol
- Loading animation with animated quill writing
- Final story with scene images and elegant dividers

### 🚀 Using the Magical Interface:

1. **Copy the magical components**:
```bash
# Copy the magical interface files to your React project
cp MagicalStorybook.jsx frontend/src/
cp MagicalStorybook.css frontend/src/
```

2. **Update your App.js**:
```javascript
import MagicalStorybook from './MagicalStorybook';
import './App.css';

function App() {
  return (
    <div className="App">
      <MagicalStorybook />
    </div>
  );
}

export default App;
```

3. **Enhanced Story Generation**:
The magical interface includes genre, tone, and art style selectors that enhance your stories:
- **8 Genres**: Fantasy, Sci-Fi, Mystery, Adventure, Romance, Horror, Steampunk, Mythology
- **8 Tones**: Mystical, Dark, Whimsical, Epic, Melancholy, Mysterious, Hopeful, Ancient
- **8 Art Styles**: Cinematic, Painterly, Ethereal, Gothic, Fantasy Art, Watercolor, Medieval, Impressionist

Your Story + Vision Engine now offers a truly magical, premium experience! ✨📖
