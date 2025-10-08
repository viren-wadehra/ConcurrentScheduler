# Concurrent Scheduler

A multithreaded job scheduling simulator built in Python that demonstrates concurrent execution, synchronization, and performance evaluation of scheduling algorithms. It features a Tkinter-based GUI, real-time logging, and a Gantt chart visualization of job execution timelines.

## Features

- Concurrent worker threads processing jobs simultaneously  
- Configurable job attributes such as burst time and priority  
- Logging of start, finish, wait, and turnaround times  
- Gantt chart visualization using Matplotlib  
- Simple Tkinter GUI for adding and running jobs  

## Architecture Overview

```
ConcurrentScheduler/
│
├── scheduler.py         # Main entry point – manages job queue and worker threads
├── worker.py            # Worker thread class executing jobs
├── metrics_logger.py    # Handles performance metric computation and summaries
├── visualization.py     # Generates Gantt chart visualization
├── gui.py               # Tkinter-based user interface
└── README.md            # Project documentation
```

## How It Works

1. The Tkinter GUI accepts job details (Job ID, Burst Time, Priority).  
2. When scheduling begins, worker threads pick jobs concurrently.  
3. The MetricsLogger records job start, finish, waiting, and turnaround times.  
4. After execution, Matplotlib generates a Gantt chart to visualize performance.  

## Technologies Used

- Language: Python  
- Libraries: threading, queue, matplotlib, tkinter  
- Concepts: Multithreading, Synchronization, Scheduling Algorithms, Data Visualization  

## Example Output

Console Metrics:
```
--- Metrics ---
Average Wait Time: 3.45
Average Turnaround: 6.20
Total Jobs: 5
-----------------
```

Gantt Chart:
Displays job execution intervals across workers for timeline visualization.

## Future Improvements

- Add more scheduling algorithms (Round Robin, Priority Preemption, SJF)  
- Real-time GUI progress updates  
- CSV export of logs and metrics  

## Run Instructions

```
# Clone the repository
git clone https://github.com/viren-wadehra/ConcurrentScheduler.git

# Navigate to the directory
cd ConcurrentScheduler

# Run the GUI
python gui.py
```

## Author

Viren Wadehra  
github.com/viren-wadehra
