# Async Weather Intelligence

A Python project built to understand asynchronous programming through a simulated weather service.

The project compares sequential and concurrent execution using Python's `asyncio` library and demonstrates how asynchronous programming reduces execution time for I/O-bound workloads.

---

## Objective

Learn asynchronous programming by implementing—not memorizing—the following concepts:

- `async`
- `await`
- Coroutines
- Event Loop
- `asyncio.run()`
- `asyncio.gather()`

---

## Project Structure

```
async-weather-intelligence/
│
├── main.py
│
├── weather/
│   ├── client.py
│   ├── orchestrator.py
│   ├── utils.py
│   └── __init__.py
│
├── pyproject.toml
└── README.md
```

---

## Workflow

```
City Names
     │
     ▼
fetch_all_weather()
     │
     ▼
fetch_weather()
     │
     ▼
Simulated API Delay
     │
     ▼
Weather Result
```

---

## Concepts Learned

- Asynchronous Programming
- Blocking vs Non-blocking Operations
- Coroutines
- Event Loop
- `asyncio.run()`
- `asyncio.gather()`
- Concurrent Execution
- Execution Time Benchmarking

---

## Performance Comparison

Sequential Execution

```
≈ 5–8 seconds
```

Concurrent Execution

```
≈ 2–3 seconds
```

The concurrent version executes multiple simulated API requests simultaneously, reducing the overall execution time from approximately the sum of all request durations to the duration of the slowest request.

---

## Run

Create a virtual environment

```bash
uv venv
```

Install dependencies

```bash
uv sync
```

Run

```bash
python main.py
```

---

## Future Improvements

- Replace simulated weather with a real Weather API
- Add exception handling
- Add request timeout support
- Add unit tests
- Convert into a FastAPI service

---

## Learning Outcome

This project demonstrates how asynchronous programming improves the performance of I/O-bound applications and provides the foundation for building production AI systems that interact with LLM APIs, vector databases, external tools, and web services.