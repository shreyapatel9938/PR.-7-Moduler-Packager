# PR. 7 Moduler & Packager:

## 1. Overview:

The Multi-Utility Toolkit is a Python console program that combines several
built-in modules, custom modules and a package. It has a menu-driven interface
and can do date-time operations, maths, random data generation, unique
identifiers (UUID), file handling and module exploration with `dir()`.

## 2. Objectives:

- Use built-in modules: `datetime`, `time`, `math`, `random`, `uuid`.
- Create custom modules and group them into a package with `__init__.py`.
- Separate reusable code from the main program using `__name__` and `__main__`.
- Explore module attributes dynamically using `dir()`.

### Main Menu


| 1 | Datetime and Time Operations |
| 2 | Mathematical Operations |
| 3 | Random Data Generation |
| 4 | Generate Unique Identifiers (UUID) |
| 5 | File Operations |
| 6 | Explore Module Attributes using `dir()` |
| 7 | Exit |

### 1. Datetime and Time Operations

| 1 | Shows current date and time | `2025-01-04 10:15:30` |
| 2 | Days between two dates | `2024-12-25` and `2025-01-04` gives `10 days` |
| 3 | Formats a date as DD/MM/YYYY | `2025-01-04` gives `04/01/2025` |
| 4 | Stopwatch: press Enter to start, Enter to stop | `Stopwatch Time: 3.42 seconds` |
| 5 | Countdown timer in seconds | counts down and prints `Time's up!` |
| 6 | Back to Main Menu | |

### 2. Mathematical Operations

| 1 | Factorial of a whole number (example: `5` gives `120`) |
| 2 | Compound interest (example: 1000, 5%, 2 years gives `102.50`) |
| 3 | Sin, Cos and Tan of an angle in degrees |
| 4 | Area of a circle, rectangle or triangle |
| 5 | Logarithm (base 10) of a number greater than 0 |
| 6 | Back to Main Menu |

### 3. Random Data Generation

| 1 | Random number between a lowest and highest value |
| 2 | Random list of numbers |
| 3 | Random password of the length you choose |
| 4 | Random 6-digit OTP |
| 5 | Random sampling: picks names from a dataset |
| 6 | Dice game: you and the computer each roll a die, the higher number wins |
| 7 | Back to Main Menu |

### 4. Generate Unique Identifiers (UUID)

Creates a unique ID using `uuid.uuid4()` and shows it on the screen.
The ID is also saved in `toolkit_log.txt`.

### 5. File Operations

| 1 | Create a new file |
| 2 | Write to a file (replaces old content) |
| 3 | Read from a file |
| 4 | Append to a file (adds to the end) |
| 5 | Back to Main Menu |

### 6. Explore Module Attributes

Type the name of any module (for example `math`, `random` or `uuid`) and the
program shows all of its attributes using `dir()`.

### Output:

![screenshot 1](1.png)
![screenshot 2](2.png)
![screenshot 3](3.png)
![screenshot 4](4.png)
![screenshot 5](5.png)
![screenshot 6](6.png)
![screenshot 7](7.png)
![screenshot 8](8.png)
![screenshot 9](9.png)