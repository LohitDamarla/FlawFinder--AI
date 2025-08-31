# 🔍 FlawFinder AI

A comprehensive AI-powered business workflow analysis platform that detects operational flaws and provides actionable insights.

## 🚀 Overview

FlawFinder AI is a full-stack application consisting of:
- **Backend**: FastAPI-based REST API with ML-powered analysis
- **Frontend**: Modern React application with stunning UI/UX
- **Database**: PostgreSQL with Neo4j for graph analysis
- **ML Pipeline**: AgentOps integration for continuous monitoring

## 📁 Project Structure

```
FlawFinder---AI/
├── backend/                 # FastAPI backend application
│   ├── app/                # Main application code
│   ├── tests/              # Backend tests
│   ├── docs/               # Backend documentation
│   ├── migrations/         # Database migrations
│   ├── Dockerfile          # Backend container
│   ├── docker-compose.yml  # Full stack orchestration
│   └── requirements.txt    # Python dependencies
├── frontend-repo/          # React frontend application
│   ├── client/             # React application code
│   ├── .git/               # Frontend git repository
│   └── README.md           # Frontend documentation
├── .gitignore              # Git ignore rules
└── README.md               # This file
```

## 🛠️ Tech Stack

### Backend
- **Framework**: FastAPI (Python 3.11+)
- **Database**: PostgreSQL 15 + Neo4j 5.15
- **ORM**: SQLAlchemy 2.0
- **Authentication**: JWT
- **Task Queue**: Celery + Redis
- **ML Libraries**: spaCy, Stanza, NetworkX
- **Monitoring**: Prometheus
- **Containerization**: Docker

### Frontend
- **Framework**: React (Vite)
- **Styling**: Tailwind CSS
- **Animations**: Framer Motion
- **Charts**: Chart.js
- **Icons**: Lucide React
- **File Upload**: React Dropzone

## 🚀 Quick Start

### Prerequisites
- Docker and Docker Compose
- Node.js 16+ (for frontend development)
- Python 3.11+ (for backend development)

### Option 1: Full Stack with Docker (Recommended)

1. **Clone the repository**
   ```bash
   git clone <your-repo-url>
   cd FlawFinder---AI
   ```

2. **Start the entire stack**
   ```bash
   cd backend
   docker-compose up -d
   ```

3. **Access the applications**
   - Backend API: http://localhost:8000
   - API Documentation: http://localhost:8000/docs
   - Frontend: http://localhost:5173 (after starting frontend)
   - Neo4j Browser: http://localhost:7474
   - Redis Commander: http://localhost:8081

### Option 2: Development Setup

#### Backend Setup
```bash
cd backend
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
cp env.example .env
# Edit .env with your configuration
alembic upgrade head
uvicorn app.main:app --reload
```

#### Frontend Setup
```bash
cd frontend-repo
npm install
npm run dev
```

## 🔐 Demo Credentials

Use these credentials to access the demo:
- **Email**: `admin@flawfinder.ai`
- **Password**: `password123`

## 📚 Documentation

- [Backend Documentation](./backend/README.md) - Detailed backend setup and API documentation
- [Frontend Documentation](./frontend-repo/README.md) - Frontend features and development guide
- [Integration Notes](./backend/INTEGRATION_NOTES.md) - System integration details

## 🎯 Key Features

### Core Functionality
- **Process Flow Analysis**: Upload and analyze business workflows
- **Flaw Detection**: AI-powered identification of operational inefficiencies
- **Brutality Score**: Comprehensive efficiency scoring system
- **CEO Reports**: Executive-level insights and recommendations
- **Role-Based Fixes**: Tailored solutions for different user roles
- **AgentOps Integration**: ML pipeline monitoring and autonomous retraining

### User Experience
- **Modern UI**: Dark theme with glassmorphism effects
- **Responsive Design**: Works perfectly on all devices
- **Real-time Updates**: Live data visualization and progress tracking
- **Interactive Charts**: Beautiful data visualization with Chart.js
- **Smooth Animations**: Framer Motion powered micro-interactions

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add some amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🆘 Support

For support and questions:
- Create an issue in the GitHub repository
- Check the documentation in the respective README files
- Review the integration notes for technical details

## 🔄 Version History

- **v1.0.0**: Initial release with core functionality
- Backend: FastAPI with ML integration
- Frontend: React with modern UI/UX
- Database: PostgreSQL + Neo4j
- Monitoring: Prometheus + Grafana

---

**Built with ❤️ for ruthless business efficiency**
