# mini-RAG

A minimal implementation of the RAG (Retrieval-Augmented Generation) model for question answering.

## About

This is an educational project where all of the code is explained step-by-step via a set of Arabic YouTube videos.

## Requirements

- Python 3.10
- MiniConda (recommended)

## Installation

### Step 1: Install System Dependencies

```bash
sudo apt update
sudo apt install libpq-dev gcc python3-dev
```

### Step 2: Install MiniConda

Download and install MiniConda from [here](https://docs.conda.io/en/latest/miniconda.html).

### Step 3: Create and Activate Environment

Create a new conda environment:

```bash
conda create -n mini-rag python=3.10
```

Activate the environment:

```bash
conda activate mini-rag
```

### Step 4: (Optional) Setup Command Line Interface

For better readability, you can customize your command prompt:

```bash
export PS1="\[\033[01;32m\]\u@\h:\w\n\[\033[00m\]\$ "
```

## Usage

_Add usage instructions here once the project is set up._

## Instalation
###install required packages
pip install -r requirements.txt

### setup env files
cp .env.example .env


## Run the Fast API
```bash
$ uvicorn main:app --host 0.0.0.0 --port 5000

## License

_Add license information here if applicable._
