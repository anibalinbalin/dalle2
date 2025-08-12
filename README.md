# DALL-E 2 Web Interface

A modern web interface for DALL-E 2 image generation, featuring a clean UI similar to the original OpenAI interface.

![DALL-E 2 Generator](https://img.shields.io/badge/DALL--E%202-Generator-purple)
![Next.js](https://img.shields.io/badge/Next.js-15-black)
![FastAPI](https://img.shields.io/badge/FastAPI-0.115-green)

## Features

- 🎨 **Clean, modern UI** similar to original DALL-E 2 interface
- 🚀 **Prompt Enhancement** with GPT-4 for better results
- 📏 **Multiple image sizes** (256x256, 512x512, 1024x1024)
- 🖼️ **Batch generation** (up to 4 images at once)
- 📂 **Generation history** with visual thumbnails
- 💾 **Local image storage** with automatic organization
- 🔄 **Raw mode** for unenhanced prompts
- 📱 **Responsive design** for all devices

## Tech Stack

### Frontend
- **Next.js 15** with App Router
- **TypeScript** for type safety
- **Tailwind CSS** for styling
- **React 19 RC** for latest features

### Backend
- **FastAPI** (Python)
- **OpenAI API** integration
- **DALL-E 2** image generation
- **GPT-4** prompt enhancement

## Prerequisites

- Python 3.8+
- Node.js 18+
- OpenAI API key

## Quick Start

### 1. Clone the repository
```bash
git clone https://github.com/anibalinbalin/dalle2.git
cd dalle2
```

### 2. Set up your OpenAI API key
```bash
# Copy the example env file
cp .env.example .env

# Edit .env and add your OpenAI API key
# OPENAI_API_KEY=your-api-key-here
```

### 3. Run the application
```bash
# Make the script executable
chmod +x run.sh

# Start both frontend and backend
./run.sh
```

The application will be available at:
- 🌐 **Frontend**: http://localhost:3000
- 🔧 **Backend API**: http://localhost:8000
- 📚 **API Docs**: http://localhost:8000/docs

## Manual Setup

### Backend Setup
```bash
cd backend
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
python main.py
```

### Frontend Setup
```bash
cd frontend
npm install
npm run dev
```

## Project Structure

```
dalle2/
├── frontend/               # Next.js 15 application
│   ├── app/               # App router pages
│   ├── components/        # React components
│   └── public/           # Static assets
│
├── backend/              # FastAPI server
│   ├── main.py          # API endpoints
│   └── requirements.txt  # Python dependencies
│
├── dalle2_generator.py   # Core DALL-E 2 generator
├── generated_images/     # Local image storage
└── run.sh               # Startup script
```

## Usage

1. **Enter a prompt** in the text area
2. **Adjust settings** (optional):
   - Size: Choose image resolution
   - Images: Generate 1-4 images
   - Enhance: Use GPT-4 to improve prompts
   - Raw Mode: Skip enhancement, use max quality
3. **Click Generate** and wait for results
4. **Download or view** generated images
5. **Check history** for previous generations

## API Endpoints

- `POST /api/generate` - Generate images
- `GET /api/images/{filename}` - Serve generated images
- `GET /api/history` - Get generation history
- `DELETE /api/history` - Clear history
- `POST /api/variations` - Generate variations

## Configuration

### Environment Variables
- `OPENAI_API_KEY` - Your OpenAI API key (required)

### Deployment

#### Deploy Frontend to Vercel (Free Tier)
1. Push code to GitHub
2. Import project in Vercel
3. Deploy with automatic builds

#### Local Backend
The backend runs locally on your machine. For public access:
- Use ngrok for temporary public URL
- Or deploy to Railway.app (free tier available)

## Cost Information

- **256x256**: ~$0.016 per image
- **512x512**: ~$0.018 per image  
- **1024x1024**: ~$0.020 per image
- **GPT-4 Enhancement**: ~$0.01 per prompt

## Troubleshooting

### Backend won't start
- Check Python version: `python3 --version` (needs 3.8+)
- Verify API key is set in `.env`
- Ensure port 8000 is not in use

### Frontend won't start
- Check Node version: `node --version` (needs 18+)
- Clear Next.js cache: `rm -rf .next`
- Ensure port 3000 is not in use

### Images not generating
- Verify OpenAI API key is valid
- Check API quota/credits
- Look for errors in backend console

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## License

MIT License - feel free to use this project for personal or commercial purposes.

## Acknowledgments

- OpenAI for DALL-E 2 and GPT-4 APIs
- Next.js team for the amazing framework
- FastAPI for the excellent Python web framework

---

Built with ❤️ for creative image generation