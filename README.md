# Spotify Clone Application

A comprehensive Spotify clone built with Python Tkinter featuring user authentication, music browsing, playlist management, and visual playback controls.

## 🎵 Features

### User Authentication
- **Login/Signup System**: Secure user authentication with in-memory storage
- **Personal User Data**: Each user has their own playlists, liked songs, and liked albums
- **Demo Account**: Pre-configured demo account for quick testing

### Music Library
- **6 Featured Artists**: The Weeknd, Taylor Swift, Drake, Ed Sheeran, Bad Bunny, and Ariana Grande
- **Real Artist Images**: High-quality images for all artists and albums
- **Pre-populated Albums**: Each artist has albums with real song data
- **30+ Songs**: Comprehensive music library with song details

### Core Features
1. **Home Page**
   - Featured playlists with quick access
   - Popular artists section with artist images
   - Popular albums section with album covers
   - Smooth scrollable interface

2. **Search Functionality**
   - Real-time search through songs and artists
   - Search results with song details
   - Browse categories (Podcasts, Charts, Pop, Hip-Hop, Rock, etc.)

3. **Playlist Management**
   - Create custom playlists
   - Add songs to playlists
   - View and play playlists
   - Delete/manage playlists

4. **Liked Songs**
   - Like/unlike individual songs
   - Dedicated "Liked Songs" playlist
   - Heart icon visual feedback
   - Persistent liked songs per user

5. **Browse Podcasts**
   - Dedicated podcasts section
   - Popular podcast list
   - Podcast browsing interface

6. **Visual Playback Controls** (Simulated)
   - Play/Pause button (centered, prominent)
   - Previous/Next track buttons
   - Shuffle and Repeat buttons
   - Like button for current song
   - Now playing information display

### Additional Features
- **Premium Button**: Information about Spotify Premium features
- **Support Button**: Help and support information
- **Download Button**: Download options for different platforms
- **Install App Button**: PWA installation information
- **User Profile Menu**: Account settings and logout
- **Responsive Design**: Adapts to window size
- **Spotify Theme**: Authentic green (#1DB954) and black theme

## 📋 Requirements

### Python Version
- Python 3.6 or higher

### Required Libraries
```bash
pip install pillow
```

### System Requirements
- Tkinter (usually comes with Python)
- PIL/Pillow for image handling
- 1400x900 minimum screen resolution recommended

## 🚀 Installation

1. **Extract/Clone the files**:
   ```bash
   cd /home/ubuntu/spotify_clone_app
   ```

2. **Install dependencies**:
   ```bash
   pip install pillow
   ```

3. **Verify assets folder**:
   Ensure the `assets` folder contains all required images:
   - `spotify logo.png`
   - `ariana grande.jpg`
   - `bad bunny.jpg`
   - `drake.jpg`
   - `ed_sheeran-.jpg`
   - `taylor_swift.webp`
   - `the-weeknd-after-hours-album.webp`

## 🎮 Usage

### Running the Application

```bash
python spotify_app.py
```

or

```bash
python3 spotify_app.py
```

### Demo Credentials

For quick access, use the demo account:
- **Username**: `demo`
- **Password**: `demo123`

### Creating a New Account

1. Click "Sign up" on the login screen
2. Enter a username and password
3. Confirm your password
4. Click "SIGN UP"
5. Log in with your new credentials

## 🎯 How to Use

### Navigation

1. **Home** 🏠: Browse featured playlists, artists, and albums
2. **Search** 🔍: Search for songs, artists, or browse categories
3. **Your Library** 📚: Access your created playlists and liked songs
4. **Podcasts** 🎙️: Browse available podcasts

### Playing Music

1. **Play a Song**:
   - Click the ▶ button on any song card
   - Song will appear in the playback bar at the bottom

2. **Play an Album**:
   - Click on an album to view all songs
   - Click "▶ Play" to play the entire album
   - Or click ▶ on individual songs

3. **Play an Artist**:
   - Click the ▶ button on an artist card
   - Plays popular songs from that artist

4. **Playback Controls**:
   - **▶/⏸**: Play or pause the current song
   - **⏮**: Skip to previous track
   - **⏭**: Skip to next track
   - **🔀**: Shuffle mode (visual)
   - **🔁**: Repeat mode (visual)

### Managing Playlists

1. **Create a Playlist**:
   - Click "+ Create Playlist" in the sidebar
   - Enter a playlist name
   - Click "Create"

2. **View Playlists**:
   - Your playlists appear in the sidebar under "YOUR PLAYLISTS"
   - Click on a playlist to view its contents

### Liking Songs

1. **Like a Song**:
   - Click the 🤍 (heart outline) button next to any song
   - It will turn to 💜 (purple heart) when liked
   - Song is added to your "Liked Songs" collection

2. **Unlike a Song**:
   - Click the 💜 (purple heart) button
   - It will turn back to 🤍 (heart outline)
   - Song is removed from "Liked Songs"

3. **View Liked Songs**:
   - Click "💜 Liked Songs" in the sidebar
   - All your liked songs appear in one playlist

### Searching

1. **Search for Music**:
   - Click "🔍 Search" in the top bar or search input
   - Enter artist name or song title
   - Press Enter or click "🔍 Search"
   - Results appear instantly

2. **Browse Categories**:
   - Click on any category card (Pop, Rock, Hip-Hop, etc.)
   - Discover music by genre

## 🎨 Design Features

### Color Scheme
- **Primary**: Spotify Green (#1DB954)
- **Background**: Black (#121212, #000000)
- **Cards**: Dark Gray (#181818, #282828)
- **Text**: White (#FFFFFF) and Gray (#b3b3b3)

### Visual Elements
- Smooth hover effects on all buttons
- Centered playback controls
- Real artist and album images
- Professional Spotify-inspired layout
- Scrollable content areas
- Responsive grid layouts

## 🔧 Technical Details

### Architecture
```
spotify_clone_app/
├── spotify_app.py          # Main application file
├── assets/                 # Images folder
│   ├── spotify logo.png
│   ├── ariana grande.jpg
│   ├── bad bunny.jpg
│   ├── drake.jpg
│   ├── ed_sheeran-.jpg
│   ├── taylor_swift.webp
│   └── the-weeknd-after-hours-album.webp
└── README.md              # This file
```

### Data Storage
- **In-Memory Database**: User data stored in Python dictionary
- **User Data Structure**:
  ```python
  {
    "username": {
      "password": "hashed_password",
      "playlists": [],
      "liked_songs": [],
      "liked_albums": []
    }
  }
  ```

### Key Classes and Methods

**SpotifyCloneApp**
- `__init__`: Initialize application and load data
- `show_login_screen()`: Display login interface
- `show_signup_screen()`: Display signup interface
- `setup_main_ui()`: Setup main application UI
- `create_top_navbar()`: Create navigation bar
- `create_library_sidebar()`: Create sidebar with library
- `create_now_playing_bar()`: Create playback controls
- `show_home()`: Display home page
- `show_search()`: Display search interface
- `show_liked_songs()`: Display liked songs
- `show_podcasts()`: Display podcasts
- `play_song()`: Play a song (simulated)
- `toggle_like_song()`: Toggle like status for song
- `create_playlist()`: Create new playlist

## 📝 Notes

### Important Information
- **No Actual Audio Playback**: This is a visual clone only. Playback controls are simulated.
- **In-Memory Storage**: User data is not persistent. Data is lost when the application closes.
- **Demo Account**: Pre-configured for testing (username: demo, password: demo123)
- **Image Requirements**: All artist images must be in the `assets` folder for proper display

### Limitations
- No actual audio playback (visual simulation only)
- No persistent data storage (in-memory only)
- No streaming functionality
- No real-time music player features
- No social features (sharing, following, etc.)

## 🐛 Troubleshooting

### Common Issues

**Issue**: Images not displaying
- **Solution**: Ensure all images are in the `assets` folder and named correctly

**Issue**: "No module named 'PIL'"
- **Solution**: Install Pillow: `pip install pillow`

**Issue**: Window too small
- **Solution**: Maximize the window or adjust resolution to at least 1400x900

**Issue**: Login not working
- **Solution**: Use demo credentials (username: demo, password: demo123) or create a new account

## 📖 Usage Examples

### Example 1: Quick Start with Demo Account
```bash
# Run the application
python spotify_app.py

# Use demo credentials on login screen:
Username: demo
Password: demo123

# Click "LOG IN"
```

### Example 2: Create Account and Like Songs
```bash
# Run application
python spotify_app.py

# Click "Sign up"
# Enter credentials and create account
# Browse home page
# Click ▶ on any song to play
# Click 🤍 to like the song
# View liked songs in sidebar
```

### Example 3: Create and Manage Playlist
```bash
# Log in to your account
# Click "+ Create Playlist"
# Enter playlist name: "My Favorites"
# Browse songs
# Like songs you want in your playlist
# Access playlists from sidebar
```

## 🎓 Educational Purpose

This application was created as a final project to demonstrate:
- GUI development with Python Tkinter
- User authentication systems
- Data management and storage
- Image handling with PIL
- Event-driven programming
- UI/UX design principles
- Object-oriented programming

## 📜 License

This is an educational project created for learning purposes. Spotify and all related trademarks are property of Spotify AB.

## 🙏 Acknowledgments

- Spotify for design inspiration
- Python Tkinter documentation
- PIL/Pillow image library
- Artist images from public sources

## 📞 Support

For questions or issues:
1. Check the Troubleshooting section
2. Verify all dependencies are installed
3. Ensure Python 3.6+ is being used
4. Check that all images are in the assets folder

---

**Enjoy your Spotify Clone! 🎵🎶**
