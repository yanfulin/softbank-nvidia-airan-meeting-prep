import os
import markdown
import base64

def get_base64_image(image_path):
    with open(image_path, "rb") as img_file:
        return base64.b64encode(img_file.read()).decode('utf-8')

def build_dashboard():
    # Read Markdown files
    files = {
        "index": "00_INDEX.md",
        "briefing": "01_briefing_doc.md",
        "research": "02_deep_research_report.md",
        "intel": "03_competitive_intel.md",
        "quiz": "06_pre_call_quiz.md",
        "flashcards": "07_flashcards.md"
    }
    
    html_content = {}
    for key, filename in files.items():
        if os.path.exists(filename):
            with open(filename, 'r', encoding='utf-8') as f:
                md_text = f.read()
                html_content[key] = markdown.markdown(md_text, extensions=['tables', 'fenced_code'])
        else:
            html_content[key] = "<h2>Content not found</h2>"

    # HTML Template
    template = f"""
    <!DOCTYPE html>
    <html lang="en">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>Meeting Prep: SoftBank & Nvidia AI-RAN</title>
        <link href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap" rel="stylesheet">
        <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.4.0/css/all.min.css">
        <style>
            :root {{
                --primary: #2563eb;
                --primary-hover: #1d4ed8;
                --bg-dark: #0f172a;
                --bg-card: #1e293b;
                --text-main: #f8fafc;
                --text-muted: #94a3b8;
                --accent: #3b82f6;
                --border: #334155;
            }}
            
            * {{
                margin: 0;
                padding: 0;
                box-sizing: border-box;
            }}
            
            body {{
                font-family: 'Inter', sans-serif;
                background-color: var(--bg-dark);
                color: var(--text-main);
                display: flex;
                height: 100vh;
                overflow: hidden;
            }}
            
            /* Sidebar */
            .sidebar {{
                width: 280px;
                background-color: var(--bg-card);
                border-right: 1px solid var(--border);
                display: flex;
                flex-direction: column;
                padding: 1.5rem 0;
                z-index: 10;
            }}
            
            .sidebar-header {{
                padding: 0 1.5rem 1.5rem;
                border-bottom: 1px solid var(--border);
                margin-bottom: 1rem;
            }}
            
            .sidebar-header h1 {{
                font-size: 1.25rem;
                font-weight: 700;
                background: linear-gradient(90deg, #60a5fa, #a78bfa);
                -webkit-background-clip: text;
                -webkit-text-fill-color: transparent;
            }}
            
            .nav-item {{
                padding: 0.75rem 1.5rem;
                color: var(--text-muted);
                cursor: pointer;
                transition: all 0.2s ease;
                display: flex;
                align-items: center;
                gap: 0.75rem;
                font-weight: 500;
            }}
            
            .nav-item:hover {{
                color: var(--text-main);
                background-color: rgba(255, 255, 255, 0.05);
            }}
            
            .nav-item.active {{
                color: var(--text-main);
                background-color: rgba(37, 99, 235, 0.15);
                border-right: 3px solid var(--primary);
            }}
            
            /* Main Content */
            .main-content {{
                flex: 1;
                overflow-y: auto;
                padding: 2.5rem 4rem;
                scroll-behavior: smooth;
            }}
            
            .tab-pane {{
                display: none;
                animation: fadeIn 0.4s ease;
                max-width: 900px;
                margin: 0 auto;
            }}
            
            .tab-pane.active {{
                display: block;
            }}
            
            @keyframes fadeIn {{
                from {{ opacity: 0; transform: translateY(10px); }}
                to {{ opacity: 1; transform: translateY(0); }}
            }}
            
            /* Audio Player Card */
            .audio-card {{
                background: linear-gradient(135deg, rgba(30, 41, 59, 0.8), rgba(15, 23, 42, 0.9));
                border: 1px solid var(--border);
                border-radius: 16px;
                padding: 2rem;
                margin-bottom: 2.5rem;
                display: flex;
                align-items: center;
                gap: 1.5rem;
                box-shadow: 0 10px 25px -5px rgba(0, 0, 0, 0.5);
                backdrop-filter: blur(10px);
            }}
            
            .audio-icon {{
                background: var(--primary);
                width: 60px;
                height: 60px;
                border-radius: 50%;
                display: flex;
                align-items: center;
                justify-content: center;
                font-size: 1.5rem;
                box-shadow: 0 0 15px rgba(37, 99, 235, 0.5);
            }}
            
            .audio-info h3 {{ margin-bottom: 0.5rem; font-size: 1.25rem; }}
            .audio-info p {{ color: var(--text-muted); font-size: 0.9rem; margin-bottom: 1rem; }}
            
            audio {{
                width: 100%;
                height: 40px;
                border-radius: 20px;
                outline: none;
            }}
            audio::-webkit-media-controls-panel {{
                background-color: #f1f5f9;
            }}
            
            /* Markdown Content Styling */
            .markdown-body {{
                font-size: 1.05rem;
                line-height: 1.7;
                color: #cbd5e1;
            }}
            
            .markdown-body h1, .markdown-body h2, .markdown-body h3 {{
                color: var(--text-main);
                margin-top: 2rem;
                margin-bottom: 1rem;
                font-weight: 600;
            }}
            
            .markdown-body h1 {{ font-size: 2.25rem; border-bottom: 1px solid var(--border); padding-bottom: 0.5rem; }}
            .markdown-body h2 {{ font-size: 1.75rem; }}
            .markdown-body h3 {{ font-size: 1.25rem; }}
            
            .markdown-body p {{ margin-bottom: 1.25rem; }}
            
            .markdown-body ul, .markdown-body ol {{
                margin-bottom: 1.25rem;
                padding-left: 1.5rem;
            }}
            
            .markdown-body li {{ margin-bottom: 0.5rem; }}
            
            .markdown-body strong {{ color: #e2e8f0; font-weight: 600; }}
            
            .markdown-body blockquote {{
                border-left: 4px solid var(--primary);
                padding-left: 1rem;
                color: var(--text-muted);
                font-style: italic;
                margin-bottom: 1.25rem;
                background: rgba(30, 41, 59, 0.4);
                padding: 1rem;
                border-radius: 0 8px 8px 0;
            }}

            .markdown-body table {{
                width: 100%;
                border-collapse: collapse;
                margin-bottom: 1.5rem;
            }}
            
            .markdown-body th, .markdown-body td {{
                border: 1px solid var(--border);
                padding: 0.75rem 1rem;
                text-align: left;
            }}
            
            .markdown-body th {{ background-color: rgba(255,255,255,0.05); }}
            
            /* Image display */
            .infographic-container {{
                background: #fff;
                padding: 1rem;
                border-radius: 12px;
                box-shadow: 0 4px 20px rgba(0,0,0,0.3);
            }}
            .infographic-container img {{
                width: 100%;
                height: auto;
                border-radius: 8px;
            }}
        </style>
    </head>
    <body>

        <!-- Sidebar Navigation -->
        <nav class="sidebar">
            <div class="sidebar-header">
                <h1>AI-RAN Prep</h1>
                <p style="color: var(--text-muted); font-size: 0.8rem; margin-top: 0.25rem;">SoftBank & Nvidia</p>
            </div>
            
            <div class="nav-item active" onclick="switchTab('overview')">
                <i class="fas fa-home"></i> Overview
            </div>
            <div class="nav-item" onclick="switchTab('briefing')">
                <i class="fas fa-file-alt"></i> Executive Briefing
            </div>
            <div class="nav-item" onclick="switchTab('research')">
                <i class="fas fa-microscope"></i> Deep Research
            </div>
            <div class="nav-item" onclick="switchTab('intel')">
                <i class="fas fa-chess-knight"></i> Competitive Intel
            </div>
            <div class="nav-item" onclick="switchTab('infographic')">
                <i class="fas fa-chart-pie"></i> Market Infographic
            </div>
            <div class="nav-item" onclick="switchTab('quiz')">
                <i class="fas fa-question-circle"></i> Knowledge Quiz
            </div>
            <div class="nav-item" onclick="switchTab('flashcards')">
                <i class="fas fa-layer-group"></i> Flashcards
            </div>
        </nav>

        <!-- Main Content Area -->
        <main class="main-content">
            
            <!-- Global Audio Player available across tabs -->
            <div class="audio-card">
                <div class="audio-icon"><i class="fas fa-podcast" style="color: white;"></i></div>
                <div class="audio-info" style="flex: 1;">
                    <h3>Audio Briefing</h3>
                    <p>Listen to the synthesized deep dive podcast covering SoftBank's AI-RAN strategy on the go.</p>
                    <audio controls>
                        <source src="audio_briefing.mp3" type="audio/mpeg">
                        Your browser does not support the audio element.
                    </audio>
                </div>
            </div>

            <!-- Content Tabs -->
            <div id="overview" class="tab-pane active markdown-body">
                {html_content.get('index', '')}
            </div>
            
            <div id="briefing" class="tab-pane markdown-body">
                {html_content.get('briefing', '')}
            </div>
            
            <div id="research" class="tab-pane markdown-body">
                {html_content.get('research', '')}
            </div>
            
            <div id="intel" class="tab-pane markdown-body">
                {html_content.get('intel', '')}
            </div>
            
            <div id="infographic" class="tab-pane">
                <div class="markdown-body">
                    <h1>Market Infographic</h1>
                    <p>Visual overview of the AI-Native infrastructure strategy and ecosystem.</p>
                </div>
                <div class="infographic-container">
                    <img src="04_market_infographic.png" alt="Market Infographic">
                </div>
            </div>
            
            <div id="quiz" class="tab-pane markdown-body">
                {html_content.get('quiz', '')}
            </div>
            
            <div id="flashcards" class="tab-pane markdown-body">
                {html_content.get('flashcards', '')}
            </div>

        </main>

        <!-- Script for Tab Switching -->
        <script>
            function switchTab(tabId) {{
                // Update nav items
                document.querySelectorAll('.nav-item').forEach(item => {{
                    item.classList.remove('active');
                }});
                
                // Add active class to clicked nav item
                const navItems = document.querySelectorAll('.nav-item');
                window.event.currentTarget.classList.add('active');
                
                // Hide all tab panes
                document.querySelectorAll('.tab-pane').forEach(pane => {{
                    pane.classList.remove('active');
                }});
                
                // Show selected tab pane
                document.getElementById(tabId).classList.add('active');
                
                // Scroll to top
                document.querySelector('.main-content').scrollTop = 0;
            }}
        </script>
    </body>
    </html>
    """

    with open("index.html", "w", encoding='utf-8') as f:
        f.write(template)

    print("Dashboard generated successfully at index.html")

if __name__ == "__main__":
    build_dashboard()
