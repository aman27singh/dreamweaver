import React, { useState, useEffect } from 'react';
import './MagicalStorybook.css';

const MagicalStorybook = () => {
  const [storyIdea, setStoryIdea] = useState('');
  const [genre, setGenre] = useState('fantasy');
  const [tone, setTone] = useState('mystical');
  const [artStyle, setArtStyle] = useState('cinematic');
  const [loading, setLoading] = useState(false);
  const [result, setResult] = useState(null);
  const [error, setError] = useState(null);
  const [showStory, setShowStory] = useState(false);

  const API_BASE = 'http://localhost:5002/api';

  // Genre options
  const genres = [
    { value: 'fantasy', label: 'High Fantasy' },
    { value: 'sci-fi', label: 'Science Fiction' },
    { value: 'mystery', label: 'Mystery & Intrigue' },
    { value: 'adventure', label: 'Epic Adventure' },
    { value: 'romance', label: 'Romantic Tale' },
    { value: 'horror', label: 'Gothic Horror' },
    { value: 'steampunk', label: 'Steampunk' },
    { value: 'mythology', label: 'Ancient Mythology' }
  ];

  // Tone options
  const tones = [
    { value: 'mystical', label: 'Mystical & Ethereal' },
    { value: 'dark', label: 'Dark & Brooding' },
    { value: 'whimsical', label: 'Whimsical & Light' },
    { value: 'epic', label: 'Epic & Heroic' },
    { value: 'melancholy', label: 'Melancholy & Poetic' },
    { value: 'mysterious', label: 'Mysterious & Enigmatic' },
    { value: 'hopeful', label: 'Hopeful & Uplifting' },
    { value: 'ancient', label: 'Ancient & Timeless' }
  ];

  // Art style options
  const artStyles = [
    { value: 'cinematic', label: 'Cinematic Realism' },
    { value: 'painterly', label: 'Oil Painting' },
    { value: 'ethereal', label: 'Ethereal Dream' },
    { value: 'gothic', label: 'Gothic Illustration' },
    { value: 'fantasy-art', label: 'Fantasy Concept Art' },
    { value: 'watercolor', label: 'Watercolor Magic' },
    { value: 'medieval', label: 'Medieval Manuscript' },
    { value: 'impressionist', label: 'Impressionist Vision' }
  ];

  const weaveTheTale = async () => {
    if (!storyIdea.trim()) {
      setError('The parchment yearns for your words...');
      return;
    }

    setLoading(true);
    setError(null);
    setResult(null);
    setShowStory(false);

    try {
      // Enhance the story idea with selected attributes
      const enhancedIdea = `${storyIdea} (Genre: ${genre}, Tone: ${tone}, Art Style: ${artStyle})`;
      
      const response = await fetch(`${API_BASE}/generate-complete`, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({
          story_idea: enhancedIdea
        })
      });

      if (!response.ok) {
        throw new Error(`The ancient magic faltered: ${response.status}`);
      }

      const data = await response.json();
      setResult(data);
      
      // Delayed story reveal for dramatic effect
      setTimeout(() => {
        setShowStory(true);
      }, 1500);
      
    } catch (err) {
      setError(`The spell has been disrupted: ${err.message}`);
    } finally {
      setLoading(false);
    }
  };

  // Particle animation effect
  useEffect(() => {
    const createParticle = () => {
      const particle = document.createElement('div');
      particle.className = 'magic-particle';
      particle.style.left = Math.random() * 100 + '%';
      particle.style.animationDuration = (Math.random() * 3 + 2) + 's';
      particle.style.opacity = Math.random();
      document.querySelector('.starfield').appendChild(particle);

      setTimeout(() => {
        particle.remove();
      }, 5000);
    };

    const interval = setInterval(createParticle, 300);
    return () => clearInterval(interval);
  }, []);

  return (
    <div className="magical-storybook">
      <div className="starfield"></div>
      
      <div className="book-container">
        <div className="book">
          {/* Left Page - The Spark of Creation */}
          <div className="page left-page">
            <div className="page-content">
              <h1 className="chapter-title">Chapter One: The Idea</h1>
              
              <div className="spark-section">
                <div className="story-input-container">
                  <textarea
                    className="story-input parchment-text"
                    value={storyIdea}
                    onChange={(e) => setStoryIdea(e.target.value)}
                    placeholder="A whisper of a story..."
                    disabled={loading}
                    rows={6}
                  />
                </div>

                <div className="ingredients-section">
                  <h3 className="ingredients-title">The Sacred Ingredients</h3>
                  
                  <div className="ingredient-selectors">
                    <div className="ingredient-group">
                      <label>Genre</label>
                      <select 
                        value={genre} 
                        onChange={(e) => setGenre(e.target.value)}
                        disabled={loading}
                        className="ingredient-selector"
                      >
                        {genres.map(g => (
                          <option key={g.value} value={g.value}>{g.label}</option>
                        ))}
                      </select>
                    </div>

                    <div className="ingredient-group">
                      <label>Tone</label>
                      <select 
                        value={tone} 
                        onChange={(e) => setTone(e.target.value)}
                        disabled={loading}
                        className="ingredient-selector"
                      >
                        {tones.map(t => (
                          <option key={t.value} value={t.value}>{t.label}</option>
                        ))}
                      </select>
                    </div>

                    <div className="ingredient-group">
                      <label>Art Style</label>
                      <select 
                        value={artStyle} 
                        onChange={(e) => setArtStyle(e.target.value)}
                        disabled={loading}
                        className="ingredient-selector"
                      >
                        {artStyles.map(a => (
                          <option key={a.value} value={a.value}>{a.label}</option>
                        ))}
                      </select>
                    </div>
                  </div>
                </div>

                <button 
                  className="transmute-button"
                  onClick={weaveTheTale}
                  disabled={loading || !storyIdea.trim()}
                >
                  <span className="button-text">
                    {loading ? 'Weaving the Magic...' : 'Weave the Tale'}
                  </span>
                  <div className="button-glow"></div>
                </button>

                {error && (
                  <div className="error-scroll">
                    ⚠️ {error}
                  </div>
                )}
              </div>
            </div>
          </div>

          {/* Right Page - The Unfolding Vision */}
          <div className="page right-page">
            <div className="page-content">
              {!result && !loading && (
                <div className="empty-page">
                  <div className="magical-symbol">✨</div>
                  <p className="awaiting-text">The pages await your creation...</p>
                </div>
              )}

              {loading && (
                <div className="loading-magic">
                  <div className="quill-container">
                    <div className="animated-quill"></div>
                    <div className="ink-trail"></div>
                  </div>
                  <p className="loading-text">The ancient quill inscribes your tale...</p>
                  <div className="magic-dust">
                    <div className="dust-particle"></div>
                    <div className="dust-particle"></div>
                    <div className="dust-particle"></div>
                    <div className="dust-particle"></div>
                    <div className="dust-particle"></div>
                  </div>
                </div>
              )}

              {result && showStory && (
                <div className="story-scroll">
                  <h2 className="tale-title">Your Woven Tale</h2>
                  
                  {result.images && result.images.map((image, index) => (
                    <div key={image.scene} className="scene-section">
                      <div className="scene-header">
                        <h3 className="scene-title">Scene {image.scene}</h3>
                      </div>
                      
                      <div className="scene-image-container">
                        <img
                          src={`${API_BASE}/image/${image.filename}`}
                          alt={`Scene ${image.scene}`}
                          className="scene-image"
                          onError={(e) => {
                            e.target.style.display = 'none';
                            e.target.nextSibling.style.display = 'block';
                          }}
                        />
                        <div className="image-placeholder" style={{display: 'none'}}>
                          🎨 Vision Materializing...
                        </div>
                      </div>

                      <div className="scene-text">
                        {result.story && (
                          <div className="story-excerpt">
                            {/* Extract scene-specific text - simplified for now */}
                            {result.story.split('\n\n')[index] || 
                             result.story.substring(index * 500, (index + 1) * 500)}
                          </div>
                        )}
                      </div>

                      {index < result.images.length - 1 && (
                        <div className="scene-divider">
                          <div className="divider-ornament">❦</div>
                        </div>
                      )}
                    </div>
                  ))}

                  {result.story && (
                    <div className="full-story-section">
                      <h3 className="full-story-title">The Complete Chronicle</h3>
                      <div className="full-story-text">
                        {result.story}
                      </div>
                    </div>
                  )}
                </div>
              )}
            </div>
          </div>
        </div>
      </div>

      {/* Magical ambient effects */}
      <div className="ambient-glow"></div>
    </div>
  );
};

export default MagicalStorybook;
