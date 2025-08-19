# Origin Beta 0.1

A minimal daily regulation tool API built with FastAPI and SQLite. Track your daily tasks and habits with a simple REST API.

## Features

- ✅ Add daily tasks/habits
- 📋 List all tasks
- ✔️ Mark tasks as completed
- 🏥 Health check endpoint
- 📚 Interactive API documentation

## Quick Start

### Prerequisites

- Python 3.9 or higher
- Git

### Installation

1. **Clone and setup:**
   ```bash
   git clone <your-repo-url>
   cd origin-beta
   ```

2. **Create virtual environment:**
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   ```

3. **Install dependencies:**
   ```bash
   pip install fastapi uvicorn[standard] sqlalchemy databases[sqlite] aiosqlite pytest
   ```

4. **Run the server:**
   ```bash
   python run.py
   ```

5. **Visit the API:**
   - API Root: http://127.0.0.1:8000
   - Interactive Docs: http://127.0.0.1:8000/docs
   - Health Check: http://127.0.0.1:8000/health

## API Endpoints

### Core Endpoints

| Method | Endpoint | Description | Example |
|--------|----------|-------------|---------|
| `GET` | `/` | API status and info | `curl http://127.0.0.1:8000/` |
| `GET` | `/health` | Health check | `curl http://127.0.0.1:8000/health` |

### Task Management

| Method | Endpoint | Description | Request Body |
|--------|----------|-------------|--------------|
| `POST` | `/tasks` | Create new task | `{"title": "Exercise 30min"}` |
| `GET` | `/tasks` | List all tasks | None |
| `PUT` | `/tasks/{id}/complete` | Mark task complete | None |

### Example Usage

**Create a task:**
```bash
curl -X POST http://127.0.0.1:8000/tasks \
  -H "Content-Type: application/json" \
  -d '{"title": "Drink 8 glasses of water"}'
```

**List tasks:**
```bash
curl http://127.0.0.1:8000/tasks
```

**Mark task complete:**
```bash
curl -X PUT http://127.0.0.1:8000/tasks/1/complete
```

## Development

### Project Structure

```
origin-beta/
├── main.py          # FastAPI application and endpoints
├── models.py        # SQLAlchemy database models
├── database.py      # Database utility functions
├── run.py          # Development server launcher
├── test_main.py    # Basic API tests
├── database.db     # SQLite database file
└── requirements.txt # Dependencies (generated)
```

### Running Tests

```bash
pytest test_main.py -v
```

### Database

- **Type:** SQLite (file-based)
- **Location:** `./database.db`
- **Schema:** Single `tasks` table with `id`, `title`, `done` columns
- **Auto-created:** Database and tables are created automatically on first run

## Interactive Documentation

FastAPI automatically generates interactive API documentation:

1. Start the server: `python run.py`
2. Visit: http://127.0.0.1:8000/docs
3. Try out all endpoints directly in your browser!

## Deployment Options

### Local Development
Already configured! Just run `python run.py`

### Production Options
- **Render:** Connect your Git repo for automatic deployment
- **Railway:** Simple Python app deployment
- **Heroku:** Classic PaaS option
- **DigitalOcean App Platform:** Managed container deployment

## Next Steps / Future Features

- [ ] Task categories/tags
- [ ] Due dates and reminders
- [ ] Task priority levels
- [ ] User authentication
- [ ] Frontend web interface
- [ ] Mobile app integration
- [ ] Data export functionality

## Troubleshooting

**Server won't start?**
- Check Python version: `python3 --version`
- Verify virtual environment: `which python` (should show venv path)
- Reinstall dependencies: `pip install -r requirements.txt`

**Database issues?**
- Delete `database.db` file to reset
- Tables are auto-created on startup

**Tests failing?**
- Ensure virtual environment is active
- Run: `pip install pytest`

## Contributing

1. Fork the repository
2. Create a feature branch
3. Add tests for new features
4. Submit a pull request

## License

MIT License - feel free to use this project for learning and development.

---

**Origin Beta 0.1** - Built with ❤️ using FastAPI, SQLAlchemy, and SQLite# origin-beta
