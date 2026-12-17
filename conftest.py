"""Configure imports for the Assignment 2 pricing implementations."""

import sys
from pathlib import Path


SOURCE_ROOT = (
    Path(__file__).resolve().parents[2]
    / "350627_SandeepTingilikari_Assignment 2"
    / "part_a_prompting_techniques"
)

if not SOURCE_ROOT.is_dir():
    raise RuntimeError(f"Pricing source directory does not exist: {SOURCE_ROOT}")

for module_directory in (
    SOURCE_ROOT / "shared",
    SOURCE_ROOT / "01_zero_shot",
    SOURCE_ROOT / "02_few_shot",
    SOURCE_ROOT / "03_chain_of_thought",
):
    module_directory_string = str(module_directory)
    if module_directory_string not in sys.path:
        sys.path.insert(0, module_directory_string)

