import React, { useState } from 'react';
import './StoryVisionApp.css';

const StoryVisionApp = () => {
  const [storyIdea, setStoryIdea] = useState('');
  const [loading, setLoading] = useState(false);
  const [result, setResult] = useState(null);
  const [error, setError] = useState(null);

  const API_BASE = 'http://localhost:5001/api';

  const generateStoryAndImages = async () => {
    if (!storyIdea.trim()) {
      setError('Please enter a story idea');
      return;
    }

    setLoading(true);
    setError(null);
    setResult(null);

    try {
      const response = await fetch(`${API_BASE}/generate-complete`, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({
          story_idea: storyIdea
        })
      });

      if (!response.ok) {
        throw new Error(`API error: ${response.status}`);
      }

      const data = await response.json();
      setResult(data);
    } catch (err) {
      setError(err.message);
    } finally {
      setLoading(false);
    }
  };

  const generateStoryOnly = async () => {
    if (!storyIdea.trim()) {
      setError('Please enter a story idea');
      return;
    }

    setLoading(true);
    setError(null);

    try {
      const response = await fetch(`${API_BASE}/generate-story`, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({
          story_idea: storyIdea
        })
      });

      if (!response.ok) {
        throw new Error(`API error: ${response.status}`);
      }

      const data = await response.json();
      setResult({ ...data, images: [] });
    } catch (err) {
      setError(err.message);
    } finally {
      setLoading(false);
    }
  };

  const generateImages = async () => {
    if (!result || !result.session_id) {
      setError('No story found. Generate a story first.');
      return;
    }

    setLoading(true);
    setError(null);

    try {
      const response = await fetch(`${API_BASE}/generate-images`, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({
          session_id: result.session_id
        })
      });

      if (!response.ok) {
        throw new Error(`API error: ${response.status}`);
      }

      const data = await response.json();
      setResult(prev => ({ ...prev, images: data.images }));
    } catch (err) {
      setError(err.message);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="story-vision-app">
      <header className="app-header">
        <h1>🤖 Story + Vision Engine</h1>
        <p>Generate compelling stories with AI-powered imagery</p>
      </header>

      <div className="input-section">
        <div className="input-group">
          <label htmlFor="story-idea">Story Idea:</label>
          <textarea
            id="story-idea"
            value={storyIdea}
            onChange={(e) => setStoryIdea(e.target.value)}
            placeholder="Enter your story concept (e.g., 'A lonely robot finds a flower in a post-apocalyptic city')"
            rows={3}
            disabled={loading}
          />
        </div>

        <div className="button-group">
          <button 
            onClick={generateStoryAndImages}
            disabled={loading || !storyIdea.trim()}
            className="primary-button"
          >
            {loading ? '🔄 Generating...' : '🚀 Generate Story + Images'}
          </button>
          
          <button 
            onClick={generateStoryOnly}
            disabled={loading || !storyIdea.trim()}
            className="secondary-button"
          >
            📖 Story Only
          </button>

          {result && result.story && !result.images?.length && (
            <button 
              onClick={generateImages}
              disabled={loading}
              className="secondary-button"
            >
              🎨 Add Images
            </button>
          )}
        </div>
      </div>

      {error && (
        <div className="error-message">
          ❌ {error}
        </div>
      )}

      {loading && (
        <div className="loading-message">
          <div className="spinner"></div>
          <p>Creating your story... This may take a moment ✨</p>
        </div>
      )}

      {result && (
        <div className="result-section">
          <div className="story-section">
            <h2>📚 Your Story</h2>
            <div className="story-content">
              {result.story}
            </div>
          </div>

          {result.images && result.images.length > 0 && (
            <div className="images-section">
              <h2>🎨 Scene Images</h2>
              <div className="images-grid">
                {result.images.map((image, index) => (
                  <div key={image.scene} className="image-card">
                    <h3>Scene {image.scene}</h3>
                    <div className="image-container">
                      <img
                        src={`${API_BASE}/image/${image.filename}`}
                        alt={`Scene ${image.scene}`}
                        onError={(e) => {
                          e.target.style.display = 'none';
                          e.target.nextSibling.style.display = 'block';
                        }}
                      />
                      <div className="image-placeholder" style={{display: 'none'}}>
                        🖼️ Image loading...
                      </div>
                    </div>
                    <div className="image-prompt">
                      <strong>Prompt:</strong> {image.prompt.substring(0, 100)}...
                    </div>
                    {!image.generated && (
                      <div className="placeholder-notice">
                        📝 Placeholder (API unavailable)
                      </div>
                    )}
                  </div>
                ))}
              </div>
            </div>
          )}
        </div>
      )}
    </div>
  );
};

export default StoryVisionApp;
