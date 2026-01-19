# main.py
import argparse
import json

from lab1_app import file_io as io_mod
from lab1_app import gpt


def process_directory(dirpath):
    """
    Process all receipt files in a directory and extract structured information.

    Args:
        dirpath (str): Path to a directory containing receipt image files.

    Returns:
        dict: A dictionary mapping each file name to its extracted receipt data.
    """
    results = {}
    for name, path in io_mod.list_files(dirpath):
        image_b64 = io_mod.encode_file(path)
        data = gpt.extract_receipt_info(image_b64)
        results[name] = data
    return results


def main():
    """
    Command-line entry point for the receipt processing application.

    Parses command line arguments, processes receipt images in the given
    directory, and optionally prints the extracted information as JSON.
    """
    parser = argparse.ArgumentParser()
    parser.add_argument("dirpath")
    parser.add_argument("--print", action="store_true")
    args = parser.parse_args()

    data = process_directory(args.dirpath)
    if args.print:
        print(json.dumps(data, indent=2))


if __name__ == "__main__":
    main()

