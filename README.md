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


- Datetime and Time Operations.
- Mathematical Operations.
- Random Data Generation.
- Generate Unique Identifiers (UUID).
- File Operations.
- Explore Module Attributes using `dir()`.
- Exit.

### 1. Datetime and Time Operations

- Shows current date and time.
- Calculates the number of days between two dates.
- Formats a date as DD/MM/YYYY.
- Stopwatch: Press Enter to start and Enter again to stop.
- Countdown timer in seconds.
- Back to Main Menu.

### 2. Mathematical Operations

- Calculates the factorial of a whole number.
- Calculates compound interest.
- Calculates Sin, Cos and Tan of an angle in degrees.
- Calculates the area of a circle, rectangle or triangle.
- Calculates the logarithm (base 10) of a number greater than 0.
- Back to Main Menu.

### 3. Random Data Generation

- Generates a random number between a lowest and highest value.
- Generates a random list of numbers.
- Generates a random password of the chosen length.
- Generates a random 6-digit OTP.
- Performs random sampling by picking names from a dataset.
- Dice game: You and the computer each roll a die, and the higher number wins.
- Back to Main Menu.

### 4. Generate Unique Identifiers (UUID)

Creates a unique ID using `uuid.uuid4()` and shows it on the screen.
The ID is also saved in `toolkit_log.txt`.

### 5. File Operations

- Creates a new file.
- Writes content to a file (replaces old content).
- Reads content from a file.
- Appends content to a file (adds to the end).
- Back to Main Menu.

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
