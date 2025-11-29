import tkinter as tk
from tkinter import ttk, messagebox
from PIL import Image, ImageTk
import os
import random

class SpotifyCloneApp:
    def __init__(self, root):
        self.root = root
        self.root.geometry('1400x900')
        self.root.title("Spotify Clone")
        self.root.configure(bg='#121212')
        
        # Get the base directory
        self.base_dir = os.path.dirname(os.path.abspath(__file__))
        self.assets_dir = os.path.join(self.base_dir, 'assets')
        
        # User database (in-memory storage)
        self.users_db = {
            "demo": {
                "password": "demo123",
                "playlists": [],
                "liked_songs": [],
                "liked_albums": []
            }
        }
        
        # Current user session
        self.current_user = None
        
        # Sample data for artists with real images
        self.artists_data = {
            "The Weeknd": {
                "name": "The Weeknd",
                "image": "the-weeknd-after-hours-album.webp",
                "monthly_listeners": "85M",
                "albums": [
                    {
                        "name": "After Hours",
                        "year": "2020",
                        "color": "#FF0000",
                        "image": "the-weeknd-after-hours-album.webp",
                        "songs": [
                            {"title": "Blinding Lights", "duration": "3:20"},
                            {"title": "Save Your Tears", "duration": "3:35"},
                            {"title": "In Your Eyes", "duration": "3:57"},
                            {"title": "Heartless", "duration": "3:18"},
                            {"title": "After Hours", "duration": "6:01"}
                        ]
                    }
                ]
            },
            "Taylor Swift": {
                "name": "Taylor Swift",
                "image": "taylor_swift.webp",
                "monthly_listeners": "78M",
                "albums": [
                    {
                        "name": "Midnights",
                        "year": "2022",
                        "color": "#191970",
                        "image": "taylor_swift.webp",
                        "songs": [
                            {"title": "Anti-Hero", "duration": "3:20"},
                            {"title": "Lavender Haze", "duration": "3:22"},
                            {"title": "Midnight Rain", "duration": "2:54"},
                            {"title": "Snow On The Beach", "duration": "4:16"},
                            {"title": "You're On Your Own, Kid", "duration": "3:14"}
                        ]
                    }
                ]
            },
            "Drake": {
                "name": "Drake",
                "image": "drake.jpg",
                "monthly_listeners": "68M",
                "albums": [
                    {
                        "name": "Scorpion",
                        "year": "2018",
                        "color": "#2F4F4F",
                        "image": "drake.jpg",
                        "songs": [
                            {"title": "God's Plan", "duration": "3:18"},
                            {"title": "Nice For What", "duration": "3:30"},
                            {"title": "In My Feelings", "duration": "3:37"},
                            {"title": "Nonstop", "duration": "3:58"},
                            {"title": "Emotionless", "duration": "5:02"}
                        ]
                    }
                ]
            },
            "Ed Sheeran": {
                "name": "Ed Sheeran",
                "image": "ed_sheeran-.jpg",
                "monthly_listeners": "65M",
                "albums": [
                    {
                        "name": "+",
                        "year": "2011",
                        "color": "#FF8C00",
                        "image": "ed_sheeran-.jpg",
                        "songs": [
                            {"title": "The A Team", "duration": "4:18"},
                            {"title": "Lego House", "duration": "3:05"},
                            {"title": "Give Me Love", "duration": "4:23"},
                            {"title": "Small Bump", "duration": "4:18"},
                            {"title": "Kiss Me", "duration": "4:03"}
                        ]
                    }
                ]
            },
            "Bad Bunny": {
                "name": "Bad Bunny",
                "image": "bad bunny.jpg",
                "monthly_listeners": "72M",
                "albums": [
                    {
                        "name": "Un Verano Sin Ti",
                        "year": "2022",
                        "color": "#87CEEB",
                        "image": "bad bunny.jpg",
                        "songs": [
                            {"title": "Moscow Mule", "duration": "4:02"},
                            {"title": "Después de la Playa", "duration": "3:37"},
                            {"title": "Me Porto Bonito", "duration": "2:58"},
                            {"title": "Tití Me Preguntó", "duration": "4:03"},
                            {"title": "Un Ratito", "duration": "3:12"}
                        ]
                    }
                ]
            },
            "Ariana Grande": {
                "name": "Ariana Grande",
                "image": "ariana grande.jpg",
                "monthly_listeners": "62M",
                "albums": [
                    {
                        "name": "Positions",
                        "year": "2020",
                        "color": "#FFB6C1",
                        "image": "ariana grande.jpg",
                        "songs": [
                            {"title": "positions", "duration": "2:52"},
                            {"title": "34+35", "duration": "2:53"},
                            {"title": "motive", "duration": "2:52"},
                            {"title": "just like magic", "duration": "2:28"},
                            {"title": "off the table", "duration": "4:00"}
                        ]
                    }
                ]
            }
        }
        
        # Flatten all songs for easy access
        self.all_songs = []
        for artist_name, artist_data in self.artists_data.items():
            for album in artist_data["albums"]:
                for song in album["songs"]:
                    self.all_songs.append({
                        "title": song["title"],
                        "artist": artist_name,
                        "album": album["name"],
                        "duration": song["duration"],
                        "album_image": album["image"]
                    })
        
        # Featured playlists
        self.featured_playlists = [
            {"name": "Today's Top Hits", "creator": "Spotify", "songs": self.all_songs[:8]},
            {"name": "RapCaviar", "creator": "Spotify", "songs": self.all_songs[8:16]},
            {"name": "Hot Country", "creator": "Spotify", "songs": self.all_songs[16:24]},
            {"name": "All Out 2010s", "creator": "Spotify", "songs": self.all_songs[:8]},
            {"name": "Rock Classics", "creator": "Spotify", "songs": self.all_songs[8:16]},
            {"name": "Chill Hits", "creator": "Spotify", "songs": self.all_songs[16:24]}
        ]
        
        # Podcasts data
        self.podcasts = [
            {"name": "The Joe Rogan Experience", "creator": "Joe Rogan", "type": "podcast"},
            {"name": "Crime Junkie", "creator": "audiochuck", "type": "podcast"},
            {"name": "The Daily", "creator": "The New York Times", "type": "podcast"},
            {"name": "Stuff You Should Know", "creator": "iHeartPodcasts", "type": "podcast"},
            {"name": "SmartLess", "creator": "Jason Bateman, Sean Hayes", "type": "podcast"},
            {"name": "Call Her Daddy", "creator": "Alex Cooper", "type": "podcast"}
        ]
        
        # Playback state
        self.current_song = None
        self.is_playing = False
        self.current_playlist = None
        self.current_playlist_index = 0
        
        # Load images
        self.load_images()
        
        # UI references
        self.main_container = None
        self.content_frame = None
        self.library_sidebar = None
        self.playback_btn = None
        self.like_btn = None
        self.current_song_label = None
        self.current_artist_label = None
        
        # Show login screen first
        self.show_login_screen()
    
    def load_images(self):
        """Load all artist images and logos"""
        self.images = {}
        try:
            # Load Spotify logo
            logo_path = os.path.join(self.assets_dir, "spotify logo.png")
            if os.path.exists(logo_path):
                img = Image.open(logo_path)
                img = img.resize((40, 40), Image.Resampling.LANCZOS)
                self.images["spotify_logo"] = ImageTk.PhotoImage(img)
            
            # Load artist images
            for artist_name, artist_data in self.artists_data.items():
                image_file = artist_data["image"]
                image_path = os.path.join(self.assets_dir, image_file)
                if os.path.exists(image_path):
                    # Load full size for artist pages
                    img = Image.open(image_path)
                    img_large = img.resize((180, 180), Image.Resampling.LANCZOS)
                    self.images[f"{artist_name}_large"] = ImageTk.PhotoImage(img_large)
                    
                    # Load smaller size for cards
                    img_small = img.resize((120, 120), Image.Resampling.LANCZOS)
                    self.images[f"{artist_name}_small"] = ImageTk.PhotoImage(img_small)
                    
                    # Load album covers
                    for album in artist_data["albums"]:
                        album_img = img.resize((160, 160), Image.Resampling.LANCZOS)
                        self.images[f"{album['name']}_album"] = ImageTk.PhotoImage(album_img)
        except Exception as e:
            print(f"Error loading images: {e}")
    
    def show_login_screen(self):
        """Show login/signup screen"""
        # Clear root
        for widget in self.root.winfo_children():
            widget.destroy()
        
        # Create login frame
        login_frame = tk.Frame(self.root, bg='#121212')
        login_frame.pack(fill='both', expand=True)
        
        # Logo and title
        logo_frame = tk.Frame(login_frame, bg='#121212')
        logo_frame.pack(pady=(100, 30))
        
        if "spotify_logo" in self.images:
            logo_label = tk.Label(logo_frame, image=self.images["spotify_logo"], bg='#121212')
            logo_label.pack()
        
        title_label = tk.Label(logo_frame, text="Spotify", font=('Arial', 48, 'bold'),
                              bg='#121212', fg='#1DB954')
        title_label.pack(pady=10)
        
        subtitle_label = tk.Label(logo_frame, text="Millions of songs. Free on Spotify.",
                                 font=('Arial', 16), bg='#121212', fg='white')
        subtitle_label.pack()
        
        # Login form
        form_frame = tk.Frame(login_frame, bg='#121212')
        form_frame.pack(pady=30)
        
        # Username
        tk.Label(form_frame, text="Username", font=('Arial', 12, 'bold'),
                bg='#121212', fg='white').pack(anchor='w', pady=(0, 5))
        
        username_entry = tk.Entry(form_frame, font=('Arial', 14), bg='#535353',
                                 fg='white', insertbackground='white', width=30, bd=0)
        username_entry.pack(pady=(0, 20), ipady=10)
        
        # Password
        tk.Label(form_frame, text="Password", font=('Arial', 12, 'bold'),
                bg='#121212', fg='white').pack(anchor='w', pady=(0, 5))
        
        password_entry = tk.Entry(form_frame, font=('Arial', 14), bg='#535353',
                                 fg='white', insertbackground='white', width=30,
                                 bd=0, show='*')
        password_entry.pack(pady=(0, 30), ipady=10)
        
        # Login button
        def login():
            username = username_entry.get().strip()
            password = password_entry.get().strip()
            
            if not username or not password:
                messagebox.showerror("Error", "Please enter username and password")
                return
            
            if username in self.users_db and self.users_db[username]["password"] == password:
                self.current_user = username
                self.setup_main_ui()
            else:
                messagebox.showerror("Error", "Invalid username or password")
        
        login_btn = tk.Button(form_frame, text="LOG IN", font=('Arial', 14, 'bold'),
                             bg='#1DB954', fg='white', bd=0, padx=40, pady=12,
                             command=login, cursor='hand2')
        login_btn.pack(pady=(0, 20))
        login_btn.bind("<Enter>", lambda e: login_btn.config(bg='#1ed760'))
        login_btn.bind("<Leave>", lambda e: login_btn.config(bg='#1DB954'))
        
        # Signup link
        signup_frame = tk.Frame(form_frame, bg='#121212')
        signup_frame.pack()
        
        tk.Label(signup_frame, text="Don't have an account?", font=('Arial', 12),
                bg='#121212', fg='#b3b3b3').pack(side='left', padx=(0, 5))
        
        signup_btn = tk.Label(signup_frame, text="Sign up", font=('Arial', 12, 'bold'),
                             bg='#121212', fg='#1DB954', cursor='hand2')
        signup_btn.pack(side='left')
        signup_btn.bind("<Button-1>", lambda e: self.show_signup_screen())
        
        # Demo credentials
        demo_frame = tk.Frame(login_frame, bg='#282828', bd=2, relief='solid')
        demo_frame.pack(pady=30, padx=50)
        
        tk.Label(demo_frame, text="Demo Credentials", font=('Arial', 12, 'bold'),
                bg='#282828', fg='#1DB954').pack(pady=(10, 5))
        tk.Label(demo_frame, text="Username: demo", font=('Arial', 11),
                bg='#282828', fg='white').pack(pady=2)
        tk.Label(demo_frame, text="Password: demo123", font=('Arial', 11),
                bg='#282828', fg='white').pack(pady=(2, 10))
        
        # Bind Enter key
        username_entry.bind('<Return>', lambda e: login())
        password_entry.bind('<Return>', lambda e: login())
        password_entry.focus()
    
    def show_signup_screen(self):
        """Show signup screen"""
        # Clear root
        for widget in self.root.winfo_children():
            widget.destroy()
        
        # Create signup frame
        signup_frame = tk.Frame(self.root, bg='#121212')
        signup_frame.pack(fill='both', expand=True)
        
        # Logo and title
        logo_frame = tk.Frame(signup_frame, bg='#121212')
        logo_frame.pack(pady=(80, 30))
        
        if "spotify_logo" in self.images:
            logo_label = tk.Label(logo_frame, image=self.images["spotify_logo"], bg='#121212')
            logo_label.pack()
        
        title_label = tk.Label(logo_frame, text="Sign up for free", font=('Arial', 36, 'bold'),
                              bg='#121212', fg='white')
        title_label.pack(pady=10)
        
        # Signup form
        form_frame = tk.Frame(signup_frame, bg='#121212')
        form_frame.pack(pady=20)
        
        # Username
        tk.Label(form_frame, text="Username", font=('Arial', 12, 'bold'),
                bg='#121212', fg='white').pack(anchor='w', pady=(0, 5))
        
        username_entry = tk.Entry(form_frame, font=('Arial', 14), bg='#535353',
                                 fg='white', insertbackground='white', width=30, bd=0)
        username_entry.pack(pady=(0, 15), ipady=10)
        
        # Password
        tk.Label(form_frame, text="Password", font=('Arial', 12, 'bold'),
                bg='#121212', fg='white').pack(anchor='w', pady=(0, 5))
        
        password_entry = tk.Entry(form_frame, font=('Arial', 14), bg='#535353',
                                 fg='white', insertbackground='white', width=30,
                                 bd=0, show='*')
        password_entry.pack(pady=(0, 15), ipady=10)
        
        # Confirm Password
        tk.Label(form_frame, text="Confirm Password", font=('Arial', 12, 'bold'),
                bg='#121212', fg='white').pack(anchor='w', pady=(0, 5))
        
        confirm_password_entry = tk.Entry(form_frame, font=('Arial', 14), bg='#535353',
                                          fg='white', insertbackground='white', width=30,
                                          bd=0, show='*')
        confirm_password_entry.pack(pady=(0, 30), ipady=10)
        
        # Signup button
        def signup():
            username = username_entry.get().strip()
            password = password_entry.get().strip()
            confirm_password = confirm_password_entry.get().strip()
            
            if not username or not password:
                messagebox.showerror("Error", "Please fill all fields")
                return
            
            if password != confirm_password:
                messagebox.showerror("Error", "Passwords do not match")
                return
            
            if username in self.users_db:
                messagebox.showerror("Error", "Username already exists")
                return
            
            # Create new user
            self.users_db[username] = {
                "password": password,
                "playlists": [],
                "liked_songs": [],
                "liked_albums": []
            }
            
            messagebox.showinfo("Success", "Account created successfully!")
            self.show_login_screen()
        
        signup_btn = tk.Button(form_frame, text="SIGN UP", font=('Arial', 14, 'bold'),
                              bg='#1DB954', fg='white', bd=0, padx=40, pady=12,
                              command=signup, cursor='hand2')
        signup_btn.pack(pady=(0, 20))
        signup_btn.bind("<Enter>", lambda e: signup_btn.config(bg='#1ed760'))
        signup_btn.bind("<Leave>", lambda e: signup_btn.config(bg='#1DB954'))
        
        # Login link
        login_frame = tk.Frame(form_frame, bg='#121212')
        login_frame.pack()
        
        tk.Label(login_frame, text="Already have an account?", font=('Arial', 12),
                bg='#121212', fg='#b3b3b3').pack(side='left', padx=(0, 5))
        
        login_btn = tk.Label(login_frame, text="Log in", font=('Arial', 12, 'bold'),
                            bg='#121212', fg='#1DB954', cursor='hand2')
        login_btn.pack(side='left')
        login_btn.bind("<Button-1>", lambda e: self.show_login_screen())
        
        # Bind Enter key
        confirm_password_entry.bind('<Return>', lambda e: signup())
    
    def setup_main_ui(self):
        """Setup main UI after login"""
        # Clear root
        for widget in self.root.winfo_children():
            widget.destroy()
        
        # Create main container
        self.main_container = tk.Frame(self.root, bg='#121212')
        self.main_container.pack(fill='both', expand=True)
        
        # Create top navigation bar
        self.create_top_navbar()
        
        # Create main content area with library sidebar
        self.create_main_content_with_library()
        
        # Create now playing bar
        self.create_now_playing_bar()
        
        # Show home screen
        self.show_home()
    
    def create_top_navbar(self):
        """Create top navigation bar"""
        # Top navigation bar
        navbar = tk.Frame(self.main_container, bg='#000000', height=70)
        navbar.pack(fill='x')
        navbar.pack_propagate(False)
        
        # Left section: Logo and Navigation
        left_section = tk.Frame(navbar, bg='#000000')
        left_section.pack(side='left', padx=20, pady=10)
        
        # Logo
        if "spotify_logo" in self.images:
            logo_label = tk.Label(left_section, image=self.images["spotify_logo"], bg='#000000')
            logo_label.pack(side='left', padx=(0, 10))
        
        logo_text = tk.Label(left_section, text="Spotify", font=('Arial', 24, 'bold'),
                           bg='#000000', fg='#1DB954')
        logo_text.pack(side='left', padx=(0, 30))
        
        # Home button
        home_btn = tk.Button(left_section, text="🏠 Home", font=('Arial', 14),
                           bg='#000000', fg='#b3b3b3', bd=0, padx=15, pady=8,
                           command=self.show_home, cursor='hand2')
        home_btn.pack(side='left', padx=5)
        home_btn.bind("<Enter>", lambda e: home_btn.config(fg='white'))
        home_btn.bind("<Leave>", lambda e: home_btn.config(fg='#b3b3b3'))
        
        # Search button
        search_btn = tk.Button(left_section, text="🔍 Search", font=('Arial', 14),
                             bg='#000000', fg='#b3b3b3', bd=0, padx=15, pady=8,
                             command=self.show_search, cursor='hand2')
        search_btn.pack(side='left', padx=5)
        search_btn.bind("<Enter>", lambda e: search_btn.config(fg='white'))
        search_btn.bind("<Leave>", lambda e: search_btn.config(fg='#b3b3b3'))
        
        # Right section: Premium, Support, Download, Install App, User
        right_section = tk.Frame(navbar, bg='#000000')
        right_section.pack(side='right', padx=20)
        
        # Premium button
        premium_btn = tk.Button(right_section, text="Premium", font=('Arial', 12, 'bold'),
                              bg='#000000', fg='white', bd=0, padx=15, pady=8,
                              command=self.show_premium, cursor='hand2')
        premium_btn.pack(side='left', padx=5)
        premium_btn.bind("<Enter>", lambda e: premium_btn.config(fg='#1DB954'))
        premium_btn.bind("<Leave>", lambda e: premium_btn.config(fg='white'))
        
        # Support button
        support_btn = tk.Button(right_section, text="Support", font=('Arial', 12, 'bold'),
                              bg='#000000', fg='white', bd=0, padx=15, pady=8,
                              command=self.show_support, cursor='hand2')
        support_btn.pack(side='left', padx=5)
        support_btn.bind("<Enter>", lambda e: support_btn.config(fg='#1DB954'))
        support_btn.bind("<Leave>", lambda e: support_btn.config(fg='white'))
        
        # Download button
        download_btn = tk.Button(right_section, text="Download", font=('Arial', 12, 'bold'),
                               bg='#000000', fg='white', bd=0, padx=15, pady=8,
                               command=self.show_download, cursor='hand2')
        download_btn.pack(side='left', padx=5)
        download_btn.bind("<Enter>", lambda e: download_btn.config(fg='#1DB954'))
        download_btn.bind("<Leave>", lambda e: download_btn.config(fg='white'))
        
        # Separator
        tk.Label(right_section, text="|", font=('Arial', 16), bg='#000000',
                fg='#535353').pack(side='left', padx=10)
        
        # Install App button
        install_btn = tk.Button(right_section, text="📱 Install App", font=('Arial', 12, 'bold'),
                              bg='#000000', fg='white', bd=0, padx=15, pady=8,
                              command=self.show_install_app, cursor='hand2')
        install_btn.pack(side='left', padx=5)
        install_btn.bind("<Enter>", lambda e: install_btn.config(fg='#1DB954'))
        install_btn.bind("<Leave>", lambda e: install_btn.config(fg='white'))
        
        # User button
        user_btn = tk.Button(right_section, text=f"👤 {self.current_user}",
                           font=('Arial', 12, 'bold'), bg='#282828', fg='white',
                           bd=0, padx=15, pady=8, command=self.show_user_menu,
                           cursor='hand2')
        user_btn.pack(side='left', padx=(10, 0))
        user_btn.bind("<Enter>", lambda e: user_btn.config(bg='#383838'))
        user_btn.bind("<Leave>", lambda e: user_btn.config(bg='#282828'))
    
    def create_main_content_with_library(self):
        """Create main content area with library sidebar"""
        # Content container
        content_container = tk.Frame(self.main_container, bg='#121212')
        content_container.pack(fill='both', expand=True)
        
        # Library sidebar
        self.create_library_sidebar(content_container)
        
        # Main content area
        self.content_frame = tk.Frame(content_container, bg='#121212')
        self.content_frame.pack(side='left', fill='both', expand=True, padx=20, pady=10)
    
    def create_library_sidebar(self, parent):
        """Create library sidebar"""
        self.library_sidebar = tk.Frame(parent, bg='#000000', width=280)
        self.library_sidebar.pack(side='left', fill='y', padx=(20, 0))
        self.library_sidebar.pack_propagate(False)
        
        # Library header
        library_header = tk.Frame(self.library_sidebar, bg='#000000')
        library_header.pack(fill='x', padx=20, pady=20)
        
        tk.Label(library_header, text="📚 Your Library", font=('Arial', 18, 'bold'),
                bg='#000000', fg='white').pack(anchor='w')
        
        # Create Playlist button
        create_btn = tk.Button(self.library_sidebar, text="+ Create Playlist",
                             font=('Arial', 14, 'bold'), bg='#282828', fg='white',
                             bd=0, padx=20, pady=12, command=self.create_playlist,
                             cursor='hand2')
        create_btn.pack(fill='x', padx=20, pady=10)
        create_btn.bind("<Enter>", lambda e: create_btn.config(bg='#383838'))
        create_btn.bind("<Leave>", lambda e: create_btn.config(bg='#282828'))
        
        # Liked Songs button
        liked_btn = tk.Button(self.library_sidebar, text="💜 Liked Songs",
                            font=('Arial', 14), bg='#000000', fg='#b3b3b3',
                            bd=0, padx=20, pady=12, anchor='w',
                            command=self.show_liked_songs, cursor='hand2')
        liked_btn.pack(fill='x', padx=20, pady=5)
        liked_btn.bind("<Enter>", lambda e: liked_btn.config(bg='#282828', fg='white'))
        liked_btn.bind("<Leave>", lambda e: liked_btn.config(bg='#000000', fg='#b3b3b3'))
        
        # Browse Podcasts button
        podcasts_btn = tk.Button(self.library_sidebar, text="🎙️ Podcasts",
                               font=('Arial', 14), bg='#000000', fg='#b3b3b3',
                               bd=0, padx=20, pady=12, anchor='w',
                               command=self.show_podcasts, cursor='hand2')
        podcasts_btn.pack(fill='x', padx=20, pady=5)
        podcasts_btn.bind("<Enter>", lambda e: podcasts_btn.config(bg='#282828', fg='white'))
        podcasts_btn.bind("<Leave>", lambda e: podcasts_btn.config(bg='#000000', fg='#b3b3b3'))
        
        # User playlists section
        tk.Label(self.library_sidebar, text="YOUR PLAYLISTS", font=('Arial', 10, 'bold'),
                bg='#000000', fg='#b3b3b3').pack(anchor='w', padx=20, pady=(20, 10))
        
        # Scrollable playlist list
        self.playlist_list_frame = tk.Frame(self.library_sidebar, bg='#000000')
        self.playlist_list_frame.pack(fill='both', expand=True, padx=20)
        
        self.update_playlist_list()
    
    def update_playlist_list(self):
        """Update the playlist list in sidebar"""
        # Clear existing
        for widget in self.playlist_list_frame.winfo_children():
            widget.destroy()
        
        # Add user playlists
        user_data = self.users_db.get(self.current_user, {})
        for playlist in user_data.get("playlists", []):
            playlist_btn = tk.Button(self.playlist_list_frame, text=f"🎵 {playlist['name']}",
                                    font=('Arial', 12), bg='#000000', fg='#b3b3b3',
                                    bd=0, anchor='w', padx=10, pady=8,
                                    command=lambda p=playlist: self.show_user_playlist(p),
                                    cursor='hand2')
            playlist_btn.pack(fill='x', pady=2)
            playlist_btn.bind("<Enter>", lambda e, b=playlist_btn: b.config(bg='#282828'))
            playlist_btn.bind("<Leave>", lambda e, b=playlist_btn: b.config(bg='#000000'))
    
    def create_now_playing_bar(self):
        """Create now playing bar at bottom"""
        now_playing_bar = tk.Frame(self.root, bg='#181818', height=90, bd=1, relief='flat')
        now_playing_bar.pack(side='bottom', fill='x')
        now_playing_bar.pack_propagate(False)
        
        # Left section - Song info and like button
        left_section = tk.Frame(now_playing_bar, bg='#181818')
        left_section.pack(side='left', padx=20, pady=10, fill='y')
        
        song_info_frame = tk.Frame(left_section, bg='#181818')
        song_info_frame.pack(side='left')
        
        self.current_song_label = tk.Label(song_info_frame, text="No song playing",
                                          font=('Arial', 12, 'bold'), bg='#181818', fg='white')
        self.current_song_label.pack(anchor='w')
        
        self.current_artist_label = tk.Label(song_info_frame, text="Select a song to play",
                                            font=('Arial', 10), bg='#181818', fg='#b3b3b3')
        self.current_artist_label.pack(anchor='w')
        
        # Like button
        self.like_btn = tk.Button(left_section, text="🤍", font=('Arial', 20),
                                 bg='#181818', fg='white', bd=0,
                                 command=self.toggle_like_current_song, cursor='hand2')
        self.like_btn.pack(side='left', padx=(20, 0))
        
        # Center section - Playback controls
        controls_frame = tk.Frame(now_playing_bar, bg='#181818')
        controls_frame.pack(expand=True)
        
        buttons_container = tk.Frame(controls_frame, bg='#181818')
        buttons_container.pack(pady=15)
        
        # Shuffle button
        shuffle_btn = tk.Button(buttons_container, text="🔀", font=('Arial', 16),
                              bg='#181818', fg='white', bd=0, cursor='hand2')
        shuffle_btn.pack(side='left', padx=5)
        shuffle_btn.bind("<Enter>", lambda e: shuffle_btn.config(fg='#1DB954'))
        shuffle_btn.bind("<Leave>", lambda e: shuffle_btn.config(fg='white'))
        
        # Previous button
        prev_btn = tk.Button(buttons_container, text="⏮", font=('Arial', 20),
                           bg='#181818', fg='white', bd=0,
                           command=self.skip_previous, cursor='hand2')
        prev_btn.pack(side='left', padx=10)
        prev_btn.bind("<Enter>", lambda e: prev_btn.config(fg='#1DB954'))
        prev_btn.bind("<Leave>", lambda e: prev_btn.config(fg='white'))
        
        # Play/Pause button (centered, larger)
        self.playback_btn = tk.Button(buttons_container, text="▶", font=('Arial', 32),
                                     bg='white', fg='black', bd=0, width=2,
                                     command=self.toggle_playback, cursor='hand2',
                                     relief='flat')
        self.playback_btn.pack(side='left', padx=15)
        self.playback_btn.bind("<Enter>", lambda e: self.playback_btn.config(bg='#f0f0f0'))
        self.playback_btn.bind("<Leave>", lambda e: self.playback_btn.config(bg='white'))
        
        # Next button
        next_btn = tk.Button(buttons_container, text="⏭", font=('Arial', 20),
                           bg='#181818', fg='white', bd=0,
                           command=self.skip_next, cursor='hand2')
        next_btn.pack(side='left', padx=10)
        next_btn.bind("<Enter>", lambda e: next_btn.config(fg='#1DB954'))
        next_btn.bind("<Leave>", lambda e: next_btn.config(fg='white'))
        
        # Repeat button
        repeat_btn = tk.Button(buttons_container, text="🔁", font=('Arial', 16),
                             bg='#181818', fg='white', bd=0, cursor='hand2')
        repeat_btn.pack(side='left', padx=5)
        repeat_btn.bind("<Enter>", lambda e: repeat_btn.config(fg='#1DB954'))
        repeat_btn.bind("<Leave>", lambda e: repeat_btn.config(fg='white'))
        
        # Right section - Volume
        volume_frame = tk.Frame(now_playing_bar, bg='#181818')
        volume_frame.pack(side='right', padx=20)
        
        volume_btn = tk.Button(volume_frame, text="🔊", font=('Arial', 16),
                             bg='#181818', fg='white', bd=0, cursor='hand2')
        volume_btn.pack(pady=30)
    
    def clear_content(self):
        """Clear main content area"""
        for widget in self.content_frame.winfo_children():
            widget.destroy()
    
    def show_home(self):
        """Show home page"""
        self.clear_content()
        
        # Create scrollable canvas
        canvas = tk.Canvas(self.content_frame, bg='#121212', highlightthickness=0)
        scrollbar = ttk.Scrollbar(self.content_frame, orient="vertical", command=canvas.yview)
        scrollable_frame = tk.Frame(canvas, bg='#121212')
        
        scrollable_frame.bind("<Configure>",
                             lambda e: canvas.configure(scrollregion=canvas.bbox("all")))
        
        canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)
        
        # Enable mouse wheel scrolling
        def _on_mousewheel(event):
            canvas.yview_scroll(int(-1*(event.delta/120)), "units")
        canvas.bind_all("<MouseWheel>", _on_mousewheel)
        
        # Welcome section
        welcome_label = tk.Label(scrollable_frame, text="Good afternoon",
                                font=('Arial', 32, 'bold'), bg='#121212', fg='white')
        welcome_label.pack(anchor='w', padx=30, pady=(30, 20))
        
        # Featured Playlists (quick access)
        self.create_featured_playlists(scrollable_frame)
        
        # Popular Artists section
        self.create_artists_section(scrollable_frame)
        
        # Popular Albums section
        self.create_albums_section(scrollable_frame)
        
        # Pack canvas and scrollbar
        canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")
    
    def create_featured_playlists(self, parent):
        """Create featured playlists section"""
        section_frame = tk.Frame(parent, bg='#121212')
        section_frame.pack(fill='x', padx=30, pady=20)
        
        for i in range(2):  # 2 rows
            row_frame = tk.Frame(section_frame, bg='#121212')
            row_frame.pack(fill='x', pady=5)
            
            for j in range(3):  # 3 columns
                idx = i * 3 + j
                if idx < len(self.featured_playlists):
                    playlist = self.featured_playlists[idx]
                    
                    playlist_btn = tk.Button(row_frame, text=f"♪  {playlist['name']}",
                                           font=('Arial', 14, 'bold'),
                                           bg='#282828', fg='white', bd=0,
                                           padx=20, pady=20, anchor='w',
                                           command=lambda p=playlist: self.show_playlist(p),
                                           cursor='hand2')
                    playlist_btn.pack(side='left', padx=(0, 15), fill='x', expand=True)
                    playlist_btn.bind("<Enter>", lambda e, b=playlist_btn: b.config(bg='#383838'))
                    playlist_btn.bind("<Leave>", lambda e, b=playlist_btn: b.config(bg='#282828'))
    
    def create_artists_section(self, parent):
        """Create popular artists section with real images"""
        section_frame = tk.Frame(parent, bg='#121212')
        section_frame.pack(fill='x', padx=30, pady=(40, 20))
        
        # Section header
        tk.Label(section_frame, text="Popular Artists", font=('Arial', 24, 'bold'),
                bg='#121212', fg='white').pack(anchor='w', pady=(0, 20))
        
        # Artists grid
        grid_frame = tk.Frame(section_frame, bg='#121212')
        grid_frame.pack(fill='x')
        
        row_frame = None
        for i, (artist_name, artist_data) in enumerate(self.artists_data.items()):
            if i % 6 == 0:
                row_frame = tk.Frame(grid_frame, bg='#121212')
                row_frame.pack(fill='x', pady=10)
            
            # Artist card
            artist_card = tk.Frame(row_frame, bg='#181818', width=180, height=260)
            artist_card.pack(side='left', padx=(0, 15))
            artist_card.pack_propagate(False)
            
            # Artist image
            image_key = f"{artist_name}_small"
            if image_key in self.images:
                img_label = tk.Label(artist_card, image=self.images[image_key],
                                   bg='#181818')
                img_label.pack(pady=(20, 10))
            else:
                placeholder = tk.Label(artist_card, text="👤", font=('Arial', 48),
                                     bg='#535353', fg='white', width=5, height=3)
                placeholder.pack(pady=(20, 10))
            
            # Artist info
            info_frame = tk.Frame(artist_card, bg='#181818')
            info_frame.pack(fill='x', padx=15, pady=10)
            
            tk.Label(info_frame, text=artist_name, font=('Arial', 13, 'bold'),
                    bg='#181818', fg='white').pack(anchor='w')
            
            tk.Label(info_frame, text=f"{artist_data['monthly_listeners']} monthly listeners",
                    font=('Arial', 10), bg='#181818', fg='#b3b3b3').pack(anchor='w')
            
            # Play button
            play_btn = tk.Button(artist_card, text="▶", font=('Arial', 14),
                               bg='#1DB954', fg='black', bd=0, width=3,
                               command=lambda a=artist_name: self.play_artist(a),
                               cursor='hand2')
            play_btn.place(relx=0.85, rely=0.85, anchor='center')
            play_btn.bind("<Enter>", lambda e, b=play_btn: b.config(bg='#1ed760'))
            play_btn.bind("<Leave>", lambda e, b=play_btn: b.config(bg='#1DB954'))
    
    def create_albums_section(self, parent):
        """Create popular albums section"""
        section_frame = tk.Frame(parent, bg='#121212')
        section_frame.pack(fill='x', padx=30, pady=(40, 20))
        
        # Section header
        tk.Label(section_frame, text="Popular Albums", font=('Arial', 24, 'bold'),
                bg='#121212', fg='white').pack(anchor='w', pady=(0, 20))
        
        # Albums grid
        grid_frame = tk.Frame(section_frame, bg='#121212')
        grid_frame.pack(fill='x')
        
        row_frame = None
        col_count = 0
        
        for artist_name, artist_data in self.artists_data.items():
            for album in artist_data["albums"]:
                if col_count % 6 == 0:
                    row_frame = tk.Frame(grid_frame, bg='#121212')
                    row_frame.pack(fill='x', pady=10)
                
                # Album card
                album_card = tk.Frame(row_frame, bg='#181818', width=180, height=260)
                album_card.pack(side='left', padx=(0, 15))
                album_card.pack_propagate(False)
                
                # Album image
                image_key = f"{album['name']}_album"
                if image_key in self.images:
                    img_label = tk.Label(album_card, image=self.images[image_key],
                                       bg='#181818')
                    img_label.pack(pady=(20, 10))
                else:
                    placeholder = tk.Label(album_card, text="💿", font=('Arial', 48),
                                         bg=album['color'], fg='white', width=5, height=3)
                    placeholder.pack(pady=(20, 10))
                
                # Album info
                info_frame = tk.Frame(album_card, bg='#181818')
                info_frame.pack(fill='x', padx=15, pady=10)
                
                tk.Label(info_frame, text=album['name'], font=('Arial', 13, 'bold'),
                        bg='#181818', fg='white', wraplength=150).pack(anchor='w')
                
                tk.Label(info_frame, text=f"{artist_name} • {album['year']}",
                        font=('Arial', 10), bg='#181818', fg='#b3b3b3').pack(anchor='w')
                
                # Play button
                play_btn = tk.Button(album_card, text="▶", font=('Arial', 14),
                                   bg='#1DB954', fg='black', bd=0, width=3,
                                   command=lambda a=album, ar=artist_name: self.show_album(a, ar),
                                   cursor='hand2')
                play_btn.place(relx=0.85, rely=0.85, anchor='center')
                play_btn.bind("<Enter>", lambda e, b=play_btn: b.config(bg='#1ed760'))
                play_btn.bind("<Leave>", lambda e, b=play_btn: b.config(bg='#1DB954'))
                
                # Like button
                like_btn = tk.Button(album_card, text="+", font=('Arial', 16, 'bold'),
                                   bg='#181818', fg='white', bd=0,
                                   command=lambda a=album, ar=artist_name: self.like_album(a, ar),
                                   cursor='hand2')
                like_btn.place(relx=0.15, rely=0.85, anchor='center')
                like_btn.bind("<Enter>", lambda e, b=like_btn: b.config(fg='#1DB954'))
                like_btn.bind("<Leave>", lambda e, b=like_btn: b.config(fg='white'))
                
                col_count += 1
    
    def show_album(self, album, artist_name):
        """Show album details with songs"""
        self.clear_content()
        
        # Create scrollable canvas
        canvas = tk.Canvas(self.content_frame, bg='#121212', highlightthickness=0)
        scrollbar = ttk.Scrollbar(self.content_frame, orient="vertical", command=canvas.yview)
        scrollable_frame = tk.Frame(canvas, bg='#121212')
        
        scrollable_frame.bind("<Configure>",
                             lambda e: canvas.configure(scrollregion=canvas.bbox("all")))
        
        canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)
        
        # Album header
        header_frame = tk.Frame(scrollable_frame, bg=album['color'], height=280)
        header_frame.pack(fill='x')
        header_frame.pack_propagate(False)
        
        header_content = tk.Frame(header_frame, bg=album['color'])
        header_content.pack(fill='both', expand=True, padx=40, pady=30)
        
        # Album image
        image_key = f"{album['name']}_album"
        if image_key in self.images:
            img_label = tk.Label(header_content, image=self.images[image_key], bg=album['color'])
            img_label.pack(anchor='w', pady=(0, 10))
        
        tk.Label(header_content, text="ALBUM", font=('Arial', 11, 'bold'),
                bg=album['color'], fg='white').pack(anchor='w')
        
        tk.Label(header_content, text=album['name'], font=('Arial', 48, 'bold'),
                bg=album['color'], fg='white').pack(anchor='w', pady=(5, 10))
        
        tk.Label(header_content, text=f"{artist_name} • {album['year']} • {len(album['songs'])} songs",
                font=('Arial', 13), bg=album['color'], fg='white').pack(anchor='w')
        
        # Controls
        controls_frame = tk.Frame(scrollable_frame, bg='#121212')
        controls_frame.pack(fill='x', padx=40, pady=20)
        
        play_btn = tk.Button(controls_frame, text="▶ Play", font=('Arial', 16, 'bold'),
                           bg='#1DB954', fg='white', bd=0, padx=30, pady=12,
                           command=lambda: self.play_album(album, artist_name), cursor='hand2')
        play_btn.pack(side='left', padx=(0, 15))
        play_btn.bind("<Enter>", lambda e: play_btn.config(bg='#1ed760'))
        play_btn.bind("<Leave>", lambda e: play_btn.config(bg='#1DB954'))
        
        # Songs list
        songs_frame = tk.Frame(scrollable_frame, bg='#121212')
        songs_frame.pack(fill='both', expand=True, padx=40, pady=(0, 20))
        
        # Column headers
        header_row = tk.Frame(songs_frame, bg='#121212')
        header_row.pack(fill='x', pady=(0, 10))
        
        tk.Label(header_row, text="#", font=('Arial', 12, 'bold'),
                bg='#121212', fg='#b3b3b3', width=3).pack(side='left', padx=(0, 20))
        tk.Label(header_row, text="TITLE", font=('Arial', 12, 'bold'),
                bg='#121212', fg='#b3b3b3', width=40, anchor='w').pack(side='left')
        tk.Label(header_row, text="⏱", font=('Arial', 12, 'bold'),
                bg='#121212', fg='#b3b3b3', width=8).pack(side='left')
        
        # Songs
        for i, song in enumerate(album['songs'], 1):
            song_data = {
                "title": song["title"],
                "artist": artist_name,
                "album": album["name"],
                "duration": song["duration"],
                "album_image": album["image"]
            }
            
            song_frame = tk.Frame(songs_frame, bg='#121212')
            song_frame.pack(fill='x', pady=5)
            
            tk.Label(song_frame, text=str(i), font=('Arial', 12),
                    bg='#121212', fg='#b3b3b3', width=3).pack(side='left', padx=(0, 20))
            
            song_info = tk.Frame(song_frame, bg='#121212')
            song_info.pack(side='left', fill='x', expand=True)
            
            tk.Label(song_info, text=song["title"], font=('Arial', 13),
                    bg='#121212', fg='white', anchor='w').pack(anchor='w')
            tk.Label(song_info, text=artist_name, font=('Arial', 11),
                    bg='#121212', fg='#b3b3b3', anchor='w').pack(anchor='w')
            
            tk.Label(song_frame, text=song["duration"], font=('Arial', 12),
                    bg='#121212', fg='#b3b3b3', width=8).pack(side='left')
            
            # Action buttons
            action_frame = tk.Frame(song_frame, bg='#121212')
            action_frame.pack(side='right', padx=10)
            
            # Like button
            is_liked = self.is_song_liked(song_data)
            like_text = "💜" if is_liked else "🤍"
            song_like_btn = tk.Button(action_frame, text=like_text, font=('Arial', 14),
                                     bg='#121212', fg='white', bd=0,
                                     command=lambda s=song_data: self.toggle_like_song(s),
                                     cursor='hand2')
            song_like_btn.pack(side='left', padx=5)
            
            # Play button
            play_song_btn = tk.Button(action_frame, text="▶", font=('Arial', 14),
                                     bg='#121212', fg='white', bd=0,
                                     command=lambda s=song_data: self.play_song(s),
                                     cursor='hand2')
            play_song_btn.pack(side='left', padx=5)
            play_song_btn.bind("<Enter>", lambda e, b=play_song_btn: b.config(fg='#1DB954'))
            play_song_btn.bind("<Leave>", lambda e, b=play_song_btn: b.config(fg='white'))
            
            # Hover effect
            song_frame.bind("<Enter>", lambda e, f=song_frame: f.config(bg='#282828'))
            song_frame.bind("<Leave>", lambda e, f=song_frame: f.config(bg='#121212'))
            for child in song_frame.winfo_children():
                if isinstance(child, tk.Label):
                    child.bind("<Enter>", lambda e, f=song_frame: f.config(bg='#282828'))
                    child.bind("<Leave>", lambda e, f=song_frame: f.config(bg='#121212'))
        
        canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")
    
    def show_playlist(self, playlist):
        """Show playlist details"""
        self.clear_content()
        
        # Create scrollable canvas
        canvas = tk.Canvas(self.content_frame, bg='#121212', highlightthickness=0)
        scrollbar = ttk.Scrollbar(self.content_frame, orient="vertical", command=canvas.yview)
        scrollable_frame = tk.Frame(canvas, bg='#121212')
        
        scrollable_frame.bind("<Configure>",
                             lambda e: canvas.configure(scrollregion=canvas.bbox("all")))
        
        canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)
        
        # Playlist header
        colors = ["#1DB954", "#FF6B6B", "#4ECDC4", "#45B7D1", "#FFA07A", "#98D8C8"]
        header_color = random.choice(colors)
        
        header_frame = tk.Frame(scrollable_frame, bg=header_color, height=280)
        header_frame.pack(fill='x')
        header_frame.pack_propagate(False)
        
        header_content = tk.Frame(header_frame, bg=header_color)
        header_content.pack(fill='both', expand=True, padx=40, pady=30)
        
        tk.Label(header_content, text="♪", font=('Arial', 64),
                bg=header_color, fg='white').pack(anchor='w', pady=(0, 10))
        
        tk.Label(header_content, text="PLAYLIST", font=('Arial', 11, 'bold'),
                bg=header_color, fg='white').pack(anchor='w')
        
        tk.Label(header_content, text=playlist['name'], font=('Arial', 48, 'bold'),
                bg=header_color, fg='white').pack(anchor='w', pady=(5, 10))
        
        songs = playlist.get('songs', [])
        tk.Label(header_content, text=f"By {playlist['creator']} • {len(songs)} songs",
                font=('Arial', 13), bg=header_color, fg='white').pack(anchor='w')
        
        # Controls
        controls_frame = tk.Frame(scrollable_frame, bg='#121212')
        controls_frame.pack(fill='x', padx=40, pady=20)
        
        play_btn = tk.Button(controls_frame, text="▶ Play", font=('Arial', 16, 'bold'),
                           bg='#1DB954', fg='white', bd=0, padx=30, pady=12,
                           command=lambda: self.play_playlist(songs), cursor='hand2')
        play_btn.pack(side='left')
        play_btn.bind("<Enter>", lambda e: play_btn.config(bg='#1ed760'))
        play_btn.bind("<Leave>", lambda e: play_btn.config(bg='#1DB954'))
        
        # Songs list
        self.create_songs_list(scrollable_frame, songs)
        
        canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")
    
    def create_songs_list(self, parent, songs):
        """Create songs list view"""
        songs_frame = tk.Frame(parent, bg='#121212')
        songs_frame.pack(fill='both', expand=True, padx=40, pady=(0, 20))
        
        if not songs:
            tk.Label(songs_frame, text="No songs in this playlist",
                    font=('Arial', 16), bg='#121212', fg='#b3b3b3').pack(pady=50)
            return
        
        # Column headers
        header_row = tk.Frame(songs_frame, bg='#121212')
        header_row.pack(fill='x', pady=(0, 10))
        
        tk.Label(header_row, text="#", font=('Arial', 12, 'bold'),
                bg='#121212', fg='#b3b3b3', width=3).pack(side='left', padx=(0, 20))
        tk.Label(header_row, text="TITLE", font=('Arial', 12, 'bold'),
                bg='#121212', fg='#b3b3b3', width=30, anchor='w').pack(side='left')
        tk.Label(header_row, text="ALBUM", font=('Arial', 12, 'bold'),
                bg='#121212', fg='#b3b3b3', width=20, anchor='w').pack(side='left')
        tk.Label(header_row, text="⏱", font=('Arial', 12, 'bold'),
                bg='#121212', fg='#b3b3b3', width=8).pack(side='left')
        
        # Songs
        for i, song in enumerate(songs, 1):
            song_frame = tk.Frame(songs_frame, bg='#121212')
            song_frame.pack(fill='x', pady=5)
            
            tk.Label(song_frame, text=str(i), font=('Arial', 12),
                    bg='#121212', fg='#b3b3b3', width=3).pack(side='left', padx=(0, 20))
            
            song_info = tk.Frame(song_frame, bg='#121212', width=300)
            song_info.pack(side='left')
            
            tk.Label(song_info, text=song["title"], font=('Arial', 13),
                    bg='#121212', fg='white', anchor='w').pack(anchor='w')
            tk.Label(song_info, text=song["artist"], font=('Arial', 11),
                    bg='#121212', fg='#b3b3b3', anchor='w').pack(anchor='w')
            
            tk.Label(song_frame, text=song.get("album", "Unknown"), font=('Arial', 12),
                    bg='#121212', fg='#b3b3b3', width=20, anchor='w').pack(side='left')
            
            tk.Label(song_frame, text=song["duration"], font=('Arial', 12),
                    bg='#121212', fg='#b3b3b3', width=8).pack(side='left')
            
            # Action buttons
            action_frame = tk.Frame(song_frame, bg='#121212')
            action_frame.pack(side='right', padx=10)
            
            # Like button
            is_liked = self.is_song_liked(song)
            like_text = "💜" if is_liked else "🤍"
            song_like_btn = tk.Button(action_frame, text=like_text, font=('Arial', 14),
                                     bg='#121212', fg='white', bd=0,
                                     command=lambda s=song: self.toggle_like_song(s),
                                     cursor='hand2')
            song_like_btn.pack(side='left', padx=5)
            
            # Play button
            play_song_btn = tk.Button(action_frame, text="▶", font=('Arial', 14),
                                     bg='#121212', fg='white', bd=0,
                                     command=lambda s=song, sl=songs: self.play_song_from_list(s, sl),
                                     cursor='hand2')
            play_song_btn.pack(side='left', padx=5)
            play_song_btn.bind("<Enter>", lambda e, b=play_song_btn: b.config(fg='#1DB954'))
            play_song_btn.bind("<Leave>", lambda e, b=play_song_btn: b.config(fg='white'))
            
            # Hover effect
            song_frame.bind("<Enter>", lambda e, f=song_frame: f.config(bg='#282828'))
            song_frame.bind("<Leave>", lambda e, f=song_frame: f.config(bg='#121212'))
    
    def show_search(self):
        """Show search page"""
        self.clear_content()
        
        # Search frame
        search_frame = tk.Frame(self.content_frame, bg='#121212')
        search_frame.pack(fill='both', expand=True, padx=30, pady=30)
        
        # Search header
        tk.Label(search_frame, text="Search", font=('Arial', 32, 'bold'),
                bg='#121212', fg='white').pack(anchor='w', pady=(0, 20))
        
        # Search input
        search_input_frame = tk.Frame(search_frame, bg='#282828')
        search_input_frame.pack(fill='x', pady=(0, 30))
        
        search_var = tk.StringVar()
        search_entry = tk.Entry(search_input_frame, textvariable=search_var,
                               font=('Arial', 16), bg='#282828', fg='white',
                               insertbackground='white', bd=0)
        search_entry.pack(side='left', fill='x', expand=True, padx=15, pady=15)
        
        def perform_search():
            query = search_var.get().strip().lower()
            if not query:
                messagebox.showinfo("Search", "Please enter a search query")
                return
            
            # Search through songs and artists
            results = []
            for song in self.all_songs:
                if query in song["title"].lower() or query in song["artist"].lower():
                    results.append(song)
            
            # Show results
            self.show_search_results(query, results)
        
        search_btn = tk.Button(search_input_frame, text="🔍 Search",
                             font=('Arial', 14, 'bold'), bg='#1DB954', fg='white',
                             bd=0, padx=20, command=perform_search, cursor='hand2')
        search_btn.pack(side='left', padx=(0, 15))
        search_btn.bind("<Enter>", lambda e: search_btn.config(bg='#1ed760'))
        search_btn.bind("<Leave>", lambda e: search_btn.config(bg='#1DB954'))
        
        search_entry.bind('<Return>', lambda e: perform_search())
        
        # Browse categories
        tk.Label(search_frame, text="Browse all", font=('Arial', 20, 'bold'),
                bg='#121212', fg='white').pack(anchor='w', pady=(20, 20))
        
        categories = [
            ("Podcasts", "#1DB954"), ("Made For You", "#1E3264"),
            ("Charts", "#8D67AB"), ("New Releases", "#E13300"),
            ("Pop", "#DC148C"), ("Hip-Hop", "#BA5D07"),
            ("Rock", "#E91429"), ("Latin", "#DC148C"),
            ("Workout", "#BC5900"), ("Chill", "#27856A"),
            ("Country", "#5179a1"), ("R&B", "#B49BC8")
        ]
        
        # Create category grid
        grid_frame = tk.Frame(search_frame, bg='#121212')
        grid_frame.pack(fill='both', expand=True)
        
        row_frame = None
        for i, (category, color) in enumerate(categories):
            if i % 4 == 0:
                row_frame = tk.Frame(grid_frame, bg='#121212')
                row_frame.pack(fill='x', pady=10)
            
            cat_btn = tk.Button(row_frame, text=category, font=('Arial', 16, 'bold'),
                               bg=color, fg='white', bd=0, width=15, height=4,
                               cursor='hand2')
            cat_btn.pack(side='left', padx=(0, 15), pady=5)
    
    def show_search_results(self, query, results):
        """Show search results"""
        self.clear_content()
        
        # Create scrollable canvas
        canvas = tk.Canvas(self.content_frame, bg='#121212', highlightthickness=0)
        scrollbar = ttk.Scrollbar(self.content_frame, orient="vertical", command=canvas.yview)
        scrollable_frame = tk.Frame(canvas, bg='#121212')
        
        scrollable_frame.bind("<Configure>",
                             lambda e: canvas.configure(scrollregion=canvas.bbox("all")))
        
        canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)
        
        # Results header
        tk.Label(scrollable_frame, text=f"Search results for '{query}'",
                font=('Arial', 28, 'bold'), bg='#121212', fg='white').pack(anchor='w',
                                                                           padx=40, pady=30)
        
        if not results:
            tk.Label(scrollable_frame, text="No results found",
                    font=('Arial', 16), bg='#121212', fg='#b3b3b3').pack(pady=50)
        else:
            tk.Label(scrollable_frame, text=f"Found {len(results)} songs",
                    font=('Arial', 16), bg='#121212', fg='#b3b3b3').pack(anchor='w',
                                                                         padx=40, pady=(0, 20))
            self.create_songs_list(scrollable_frame, results)
        
        canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")
    
    def show_liked_songs(self):
        """Show liked songs"""
        self.clear_content()
        
        user_data = self.users_db.get(self.current_user, {})
        liked_songs = user_data.get("liked_songs", [])
        
        # Create scrollable canvas
        canvas = tk.Canvas(self.content_frame, bg='#121212', highlightthickness=0)
        scrollbar = ttk.Scrollbar(self.content_frame, orient="vertical", command=canvas.yview)
        scrollable_frame = tk.Frame(canvas, bg='#121212')
        
        scrollable_frame.bind("<Configure>",
                             lambda e: canvas.configure(scrollregion=canvas.bbox("all")))
        
        canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)
        
        # Header
        header_frame = tk.Frame(scrollable_frame, bg='#5f3dc4', height=280)
        header_frame.pack(fill='x')
        header_frame.pack_propagate(False)
        
        header_content = tk.Frame(header_frame, bg='#5f3dc4')
        header_content.pack(fill='both', expand=True, padx=40, pady=30)
        
        tk.Label(header_content, text="💜", font=('Arial', 64),
                bg='#5f3dc4', fg='white').pack(anchor='w', pady=(0, 10))
        
        tk.Label(header_content, text="PLAYLIST", font=('Arial', 11, 'bold'),
                bg='#5f3dc4', fg='white').pack(anchor='w')
        
        tk.Label(header_content, text="Liked Songs", font=('Arial', 48, 'bold'),
                bg='#5f3dc4', fg='white').pack(anchor='w', pady=(5, 10))
        
        tk.Label(header_content, text=f"{self.current_user} • {len(liked_songs)} songs",
                font=('Arial', 13), bg='#5f3dc4', fg='white').pack(anchor='w')
        
        # Songs list
        if liked_songs:
            controls_frame = tk.Frame(scrollable_frame, bg='#121212')
            controls_frame.pack(fill='x', padx=40, pady=20)
            
            play_btn = tk.Button(controls_frame, text="▶ Play All", font=('Arial', 16, 'bold'),
                               bg='#1DB954', fg='white', bd=0, padx=30, pady=12,
                               command=lambda: self.play_playlist(liked_songs), cursor='hand2')
            play_btn.pack(side='left')
            play_btn.bind("<Enter>", lambda e: play_btn.config(bg='#1ed760'))
            play_btn.bind("<Leave>", lambda e: play_btn.config(bg='#1DB954'))
        
        self.create_songs_list(scrollable_frame, liked_songs)
        
        canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")
    
    def show_podcasts(self):
        """Show podcasts page"""
        self.clear_content()
        
        # Create scrollable canvas
        canvas = tk.Canvas(self.content_frame, bg='#121212', highlightthickness=0)
        scrollbar = ttk.Scrollbar(self.content_frame, orient="vertical", command=canvas.yview)
        scrollable_frame = tk.Frame(canvas, bg='#121212')
        
        scrollable_frame.bind("<Configure>",
                             lambda e: canvas.configure(scrollregion=canvas.bbox("all")))
        
        canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)
        
        # Header
        tk.Label(scrollable_frame, text="Podcasts", font=('Arial', 32, 'bold'),
                bg='#121212', fg='white').pack(anchor='w', padx=30, pady=(30, 20))
        
        tk.Label(scrollable_frame, text="Popular podcasts", font=('Arial', 20, 'bold'),
                bg='#121212', fg='white').pack(anchor='w', padx=30, pady=(20, 20))
        
        # Podcasts grid
        grid_frame = tk.Frame(scrollable_frame, bg='#121212')
        grid_frame.pack(fill='x', padx=30)
        
        row_frame = None
        for i, podcast in enumerate(self.podcasts):
            if i % 4 == 0:
                row_frame = tk.Frame(grid_frame, bg='#121212')
                row_frame.pack(fill='x', pady=10)
            
            # Podcast card
            podcast_card = tk.Frame(row_frame, bg='#181818', width=220, height=280)
            podcast_card.pack(side='left', padx=(0, 15))
            podcast_card.pack_propagate(False)
            
            # Podcast image (placeholder)
            colors = ["#1DB954", "#E91429", "#8D67AB", "#BA5D07", "#DC148C", "#5179a1"]
            podcast_img = tk.Label(podcast_card, text="🎙️", font=('Arial', 48),
                                  bg=colors[i % len(colors)], fg='white', width=10, height=5)
            podcast_img.pack(pady=(20, 10))
            
            # Podcast info
            info_frame = tk.Frame(podcast_card, bg='#181818')
            info_frame.pack(fill='x', padx=15, pady=10)
            
            tk.Label(info_frame, text=podcast['name'], font=('Arial', 13, 'bold'),
                    bg='#181818', fg='white', wraplength=180).pack(anchor='w')
            
            tk.Label(info_frame, text=podcast['creator'], font=('Arial', 10),
                    bg='#181818', fg='#b3b3b3', wraplength=180).pack(anchor='w', pady=(5, 0))
            
            # Play button
            play_btn = tk.Button(podcast_card, text="▶", font=('Arial', 14),
                               bg='#1DB954', fg='black', bd=0, width=3,
                               command=lambda p=podcast: messagebox.showinfo("Podcast",
                                                                             f"Playing: {p['name']}"),
                               cursor='hand2')
            play_btn.place(relx=0.85, rely=0.85, anchor='center')
            play_btn.bind("<Enter>", lambda e, b=play_btn: b.config(bg='#1ed760'))
            play_btn.bind("<Leave>", lambda e, b=play_btn: b.config(bg='#1DB954'))
        
        canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")
    
    def create_playlist(self):
        """Create new playlist"""
        # Create dialog
        dialog = tk.Toplevel(self.root)
        dialog.title("Create Playlist")
        dialog.geometry("400x200")
        dialog.configure(bg='#282828')
        dialog.transient(self.root)
        dialog.grab_set()
        
        # Center dialog
        dialog.update_idletasks()
        x = (self.root.winfo_screenwidth() - dialog.winfo_width()) // 2
        y = (self.root.winfo_screenheight() - dialog.winfo_height()) // 2
        dialog.geometry(f"+{x}+{y}")
        
        # Title
        tk.Label(dialog, text="Create New Playlist", font=('Arial', 18, 'bold'),
                bg='#282828', fg='white').pack(pady=20)
        
        # Input
        tk.Label(dialog, text="Playlist Name:", font=('Arial', 12),
                bg='#282828', fg='white').pack(pady=(0, 5))
        
        name_entry = tk.Entry(dialog, font=('Arial', 14), bg='#121212', fg='white',
                             insertbackground='white', width=30)
        name_entry.pack(pady=5, padx=20)
        name_entry.focus()
        
        # Buttons
        btn_frame = tk.Frame(dialog, bg='#282828')
        btn_frame.pack(pady=20)
        
        def create():
            name = name_entry.get().strip()
            if name:
                playlist = {
                    "name": name,
                    "creator": self.current_user,
                    "songs": []
                }
                self.users_db[self.current_user]["playlists"].append(playlist)
                self.update_playlist_list()
                dialog.destroy()
                messagebox.showinfo("Success", f"Created playlist: {name}")
            else:
                messagebox.showwarning("Invalid", "Please enter a playlist name")
        
        create_btn = tk.Button(btn_frame, text="Create", font=('Arial', 12, 'bold'),
                             bg='#1DB954', fg='white', bd=0, padx=30, pady=10,
                             command=create, cursor='hand2')
        create_btn.pack(side='left', padx=5)
        
        cancel_btn = tk.Button(btn_frame, text="Cancel", font=('Arial', 12),
                             bg='#121212', fg='white', bd=0, padx=30, pady=10,
                             command=dialog.destroy, cursor='hand2')
        cancel_btn.pack(side='left', padx=5)
        
        name_entry.bind('<Return>', lambda e: create())
    
    def show_user_playlist(self, playlist):
        """Show user-created playlist"""
        self.show_playlist(playlist)
    
    def show_user_menu(self):
        """Show user menu"""
        menu = tk.Menu(self.root, tearoff=0, bg='#282828', fg='white',
                      activebackground='#1DB954', activeforeground='white')
        menu.add_command(label="Account", command=lambda: messagebox.showinfo("Account",
                                                                              f"Logged in as: {self.current_user}"))
        menu.add_command(label="Profile", command=lambda: messagebox.showinfo("Profile",
                                                                              "Profile settings"))
        menu.add_separator()
        menu.add_command(label="Settings", command=lambda: messagebox.showinfo("Settings",
                                                                               "App settings"))
        menu.add_separator()
        menu.add_command(label="Log out", command=self.logout)
        
        # Show menu at cursor position
        try:
            menu.tk_popup(self.root.winfo_pointerx(), self.root.winfo_pointery())
        finally:
            menu.grab_release()
    
    def logout(self):
        """Logout user"""
        self.current_user = None
        self.current_song = None
        self.is_playing = False
        messagebox.showinfo("Logged Out", "You have been logged out successfully")
        self.show_login_screen()
    
    # Playback methods
    def play_song(self, song):
        """Play a song"""
        self.current_song = song
        self.is_playing = True
        self.update_now_playing()
        self.playback_btn.config(text="⏸")
        messagebox.showinfo("Now Playing", f"Playing: {song['title']} by {song['artist']}")
    
    def play_song_from_list(self, song, playlist):
        """Play song from a playlist"""
        self.current_playlist = playlist
        self.current_playlist_index = playlist.index(song)
        self.play_song(song)
    
    def play_playlist(self, songs):
        """Play a playlist"""
        if songs:
            self.current_playlist = songs
            self.current_playlist_index = 0
            self.play_song(songs[0])
    
    def play_album(self, album, artist_name):
        """Play an album"""
        songs = []
        for song in album['songs']:
            songs.append({
                "title": song["title"],
                "artist": artist_name,
                "album": album["name"],
                "duration": song["duration"],
                "album_image": album["image"]
            })
        self.play_playlist(songs)
    
    def play_artist(self, artist_name):
        """Play popular songs from artist"""
        artist_songs = [s for s in self.all_songs if s["artist"] == artist_name]
        if artist_songs:
            self.play_playlist(artist_songs)
    
    def toggle_playback(self):
        """Toggle play/pause"""
        if self.current_song:
            self.is_playing = not self.is_playing
            self.playback_btn.config(text="⏸" if self.is_playing else "▶")
        else:
            messagebox.showinfo("No Song", "Please select a song to play")
    
    def skip_previous(self):
        """Skip to previous song"""
        if self.current_playlist and self.current_playlist_index > 0:
            self.current_playlist_index -= 1
            self.play_song(self.current_playlist[self.current_playlist_index])
        else:
            messagebox.showinfo("Previous", "No previous song")
    
    def skip_next(self):
        """Skip to next song"""
        if self.current_playlist and self.current_playlist_index < len(self.current_playlist) - 1:
            self.current_playlist_index += 1
            self.play_song(self.current_playlist[self.current_playlist_index])
        else:
            messagebox.showinfo("Next", "No next song")
    
    def update_now_playing(self):
        """Update now playing bar"""
        if self.current_song:
            self.current_song_label.config(text=self.current_song["title"])
            self.current_artist_label.config(text=self.current_song["artist"])
            
            # Update like button
            is_liked = self.is_song_liked(self.current_song)
            self.like_btn.config(text="💜" if is_liked else "🤍")
    
    def toggle_like_current_song(self):
        """Toggle like for current song"""
        if self.current_song:
            self.toggle_like_song(self.current_song)
        else:
            messagebox.showinfo("No Song", "No song is currently playing")
    
    def toggle_like_song(self, song):
        """Toggle like status for a song"""
        user_data = self.users_db.get(self.current_user, {})
        liked_songs = user_data.get("liked_songs", [])
        
        # Check if already liked
        is_liked = self.is_song_liked(song)
        
        if is_liked:
            # Remove from liked
            user_data["liked_songs"] = [s for s in liked_songs
                                       if not (s["title"] == song["title"] and
                                             s["artist"] == song["artist"])]
            messagebox.showinfo("Removed", f"Removed '{song['title']}' from Liked Songs")
        else:
            # Add to liked
            liked_songs.append(song)
            messagebox.showinfo("Liked", f"Added '{song['title']}' to Liked Songs")
        
        # Update like button if this is current song
        if self.current_song and self.current_song["title"] == song["title"]:
            self.like_btn.config(text="💜" if not is_liked else "🤍")
    
    def is_song_liked(self, song):
        """Check if song is liked"""
        user_data = self.users_db.get(self.current_user, {})
        liked_songs = user_data.get("liked_songs", [])
        return any(s["title"] == song["title"] and s["artist"] == song["artist"]
                  for s in liked_songs)
    
    def like_album(self, album, artist_name):
        """Like an album"""
        user_data = self.users_db.get(self.current_user, {})
        liked_albums = user_data.get("liked_albums", [])
        
        album_data = {
            "name": album["name"],
            "artist": artist_name,
            "year": album["year"]
        }
        
        # Check if already liked
        if any(a["name"] == album["name"] for a in liked_albums):
            messagebox.showinfo("Already Liked", f"'{album['name']}' is already in your library")
        else:
            liked_albums.append(album_data)
            messagebox.showinfo("Added", f"Added '{album['name']}' to your library")
    
    # Top bar button handlers
    def show_premium(self):
        """Show premium info"""
        messagebox.showinfo("Spotify Premium",
                          "Get Premium to enjoy:\n\n" +
                          "• Ad-free music listening\n" +
                          "• Download to listen offline\n" +
                          "• Play songs in any order\n" +
                          "• High quality audio\n" +
                          "• Group listening with friends\n\n" +
                          "Starting at $9.99/month")
    
    def show_support(self):
        """Show support info"""
        messagebox.showinfo("Support & Help",
                          "Need help?\n\n" +
                          "Visit our Help Center at:\n" +
                          "support.spotify.com\n\n" +
                          "Or contact us:\n" +
                          "• Live chat: Available 24/7\n" +
                          "• Email: support@spotify.com\n" +
                          "• Community forums")
    
    def show_download(self):
        """Show download info"""
        messagebox.showinfo("Download Spotify",
                          "Download Spotify for:\n\n" +
                          "• Windows\n" +
                          "• Mac\n" +
                          "• Linux\n" +
                          "• iOS (App Store)\n" +
                          "• Android (Google Play)\n\n" +
                          "Visit: www.spotify.com/download")
    
    def show_install_app(self):
        """Show install app info"""
        messagebox.showinfo("Install App",
                          "Install Spotify as a Progressive Web App (PWA)\n\n" +
                          "Benefits:\n" +
                          "• Works like a native app\n" +
                          "• Quick access from your desktop\n" +
                          "• Offline capability\n\n" +
                          "Click 'Install' in your browser menu to get started!")


def main():
    root = tk.Tk()
    app = SpotifyCloneApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
