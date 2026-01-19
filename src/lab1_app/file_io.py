# file_io.py
import os
import base64


def encode_file(path):
    """
    Encode a file as a Base64 string.

    Args:
        path (str): Path to a file on disk to be encoded.

    Returns:
        str: Base64 encoded contents of the file.
    """
    with open(path, "rb") as f:
        return base64.b64encode(f.read()).decode("utf-8")


def list_files(dirpath):
    """
    Iterate over files in a directory.

    Args:
        dirpath (str): Path to a directory containing files.

    Yields:
        tuple[str, str]: File name and full path for each file in the directory.
    """
    for name in os.listdir(dirpath):
        path = os.path.join(dirpath, name)
        if os.path.isfile(path):
            yield name, path

