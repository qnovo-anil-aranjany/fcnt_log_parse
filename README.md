# FCNT Log File Parser

This project is used for parsing FCNT log files and generating output result data.

---

## Files Included

* `run_parsing.sh`
  Shell script to automate setup and execution.
  
* `run_parsing.ps1`
  Script for power shell users. (.\run_parsing.ps1)


* `fcnt_log_parses.py`
  Main Python parsing script.

    ---

    ## What `run_parsing.sh` Does

    The `run_parsing.sh` script performs the following steps automatically:

    1. Creates a Python virtual environment.
    2. Activates the virtual environment.
    3. Installs all required dependencies.
    4. Executes the parsing script.
    5. Deactivates the virtual environment after execution.

    ---

    ## What `fcnt_log_parses.py` Does

    The parsing script performs the following operations:

    1. Checks for input folders named in the format `Phone_x`.
    2. Reads all files inside each input folder.
    3. Creates corresponding `Result_` folders.

       * If the result folder already exists, it will be deleted and recreated.
       4. Processes the input log files and generates output result files.
       5. Renames processed input folders to backup format:

       ```text
       Backup_<foldername>_<Date>
       ```

       This is done to preserve processed input data.

       ---

       ## Input Folder Format

       Place input folders in the project directory using the following naming convention:

       ```text
       Phone_1
       Phone_2
       Phone_3
       ```

       Each folder should contain the FCNT log files to be processed.

       ---

       ## Output

       Processed output files will be generated inside the corresponding:

       ```text
       Result_
       ```

       folders.

       ---

## Pre-Run

       Make sure to have input folders with naming convention (Phone_1, Phone_2...etc)

       Make sure input folders have log files for processing.
       

## How to Run

  Make the shell script executable:

  #### 🟦 Provide execute permission
  <p style="color:green;">
  👉 chmod +x run_parsing.sh*
  </p>

  <br>

  #### 🟦 Run command

  <p style="color:green;">
  👉 ./run_parsing.sh*
  </p>

  <br>

  ### Notes

  * Existing result folders are automatically removed before new output generation.
  * Processed input folders are renamed and backed up automatically.
  * Check the `Result_` folders for generated output files.

