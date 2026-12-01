# ccc_py : A personal Cloudflight Coding Contest Repository

A personal repository started around 2 years ago for all coding contests I attend and write in Python.

All editions can be found under their respective branches, main is only for the surrounding code I prepare beforehand!

The workflow (as of december 2026) is as follows:

- Before writing any code, create a new branch and edit the `.gitignore` to allow your level files.

1. Create a new level.py (for example: `src/ccc_levels/level2.py`)
2. Edit the classname and add the class to `src/ccc_controller/find_level.py`.
3. Prepare the required folders with `just p <LEVEL>`.
4. Extract the zip-file with `just e <LEVEL> <FILE>`.
5. Edit `solve_singular()` in your new level so it solves the problem!
6. Run your code with `just sa <LEVEL>`. Or solve only one input file with `just s <LEVEL> <FILE>`!
7. Upload your solutions and repeat!
