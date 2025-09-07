# Impression Tools (Python 3 version)

[David Boddie](https://www.boddie.org.uk/david/Personal/index.html) created these Python tools for reading and converting Computer Concepts Impression files into other formats. Their canonical locations are David's GitLab and 
website:

* https://gitlab.com/dboddie/impression
* https://gitlab.com/dboddie/drawfile
* https://www.boddie.org.uk/david/Projects/Python/Impression/

I recently wanted to use David's Impression to XML conversion script, `Tools/impxml.py`.

It worked in Python 2.7, but as an exercise I updated it for Python 3 compatibility, with the aid of Gemini.

## Setup and Installation

This project uses `uv` for environment and package management.

### Prerequisites

* Python 3
* [uv](https://github.com/astral-sh/uv)
* The [drawfile](https://github.com/dboddie/drawfile) project is expected to be located in a directory adjacent to this one (e.g., `../drawfile`).

### Installation Steps

1.  **Create a virtual environment:**
    ```bash
    uv venv
    ```

2.  **Activate the virtual environment:**
    ```bash
    source .venv/bin/activate
    ```

3.  **Install dependencies:**
    This will install `drawfile` and `impression` in "editable" mode.
    ```bash
    uv pip install -e ../drawfile -e .
    ```

## Running the Tool

Once the dependencies are installed, you can run the `impxml.py` tool.

```bash
python Tools/impxml.py <input_file> <output_directory>
```

For example, to convert the `TEST` file included in this project:

```bash
python Tools/impxml.py TEST output_xml/
```

## Testing

To run the automated tests, use the following command:

```bash
python -m unittest discover tests
```

