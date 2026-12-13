# SortLab – Interactive Sorting Simulator

**Demo video:** [Watch the demonstration](https://youtu.be/JeCKkxjFXAA?si=qhZca0Y9rDo466d6)

SortLab is a Python desktop application that helps students understand sorting algorithms through animated bars and live operation counters.

## Features
- Bubble Sort, Selection Sort and Insertion Sort
- Random arrays with 5–30 values
- Adjustable animation speed and pause/resume controls
- Color-coded comparisons, swaps and completed sorting
- Live comparison and swap counts

## Installation and usage
Install Python 3 from https://www.python.org/downloads/. Tkinter is included with standard Python installations on Windows and macOS. On Ubuntu, install `python3-tk` if needed.

Download or clone this repository, open a terminal in the project folder and run:

```bash
python3 main.py
```

On Windows, `python main.py` also works if Python is on PATH.

Choose an algorithm, set the number of bars and click New array. Press Start to watch sorting. Adjust speed or pause and resume during the animation.

## Lessons Learned
The project demonstrates how generators can break algorithms into individual steps, how lists store data, and how Tkinter callbacks schedule animation without blocking the interface.

## Opportunities
Future improvements could include merge sort, side-by-side algorithm comparisons and custom input arrays.

## Wins
The main achievements are combining three algorithms in one interface and showing their comparisons and swaps in real time.
