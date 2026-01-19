# Lab 1 – Receipt Processing CLI

## Description
This project is a command-line Python application that processes a directory of receipt images.
For each receipt, it calls a language model to extract structured information including the date,
total amount, vendor name, and expense category.

The program outputs a JSON object mapping each receipt filename to the extracted information.

## Requirements
- Python 3
- OpenAI API key set in the environment variable OPENAI_API_KEY

## How to Run
1. Create and activate a virtual environment.
2. Install dependencies.
3. Run the application using the Makefile:

make run

## Output
When executed, the program prints a JSON object to standard output.

