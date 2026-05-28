#!/usr/bin/env python

import os
import shutil
import re
import pandas as pd
from pathlib import Path
from datetime import datetime
from colorama import Fore, Style, init


# Current path
BASE_PATH = Path.cwd()

TIME_GAP_THRESHOLD = 100

# Regex to extract timestamp, soc, current (i), voltage (v), temperature (t)
pattern = re.compile(
    r'(?P<time>\d+\.\d+):D:soc:\s*'
    r'(?P<soc>[\d.]+)(?:\s*\([^)]+\))?,\s*'
    r'i:(?P<i>[-\d.]+),\s*'
    r'v:(?P<v>[\d.]+),\s*'
    r't:(?P<t>[\d.]+)(?:\s*\([^)]+\))?'
)


def get_valid_folders():
    # Current requirement is to have folders with names starting with Phone_1, Phone_2 etc for each phones data.
    valid_folders = []
    for folder_name in os.listdir(BASE_PATH):
        phone_folder = os.path.join(BASE_PATH, folder_name)
        if not os.path.isdir(phone_folder) or not folder_name.lower().startswith("phone"):
            continue
        else:
            valid_folders.append(phone_folder)
    return valid_folders

def create_output_folders(folder_name):
    # Prepare the updated-phone output folder
    phone_index = ''.join(ch for ch in folder_name if ch.isdigit()) or "0"
    updated_parent = os.path.join(BASE_PATH, f"Result_Phone_{phone_index}")
    if os.path.exists(updated_parent):
        shutil.rmtree(updated_parent)
    os.makedirs(updated_parent, exist_ok=False)
    return updated_parent

def process_input_files(input_folder, output_folder):
    start_time = None
    output_index = 0  # global counter across all files in this phone

    # Process each log file in the folder, in sorted order
    for filename in sorted(os.listdir(input_folder)):
        file_path = os.path.join(input_folder, filename)
        if not os.path.isfile(file_path):
            continue

        rows = []
        with open(file_path, "r") as f:
            for line in f:
                m = pattern.search(line)
                if not m:
                    continue
                try:
                    ts = float(m.group("time"))
                    soc = float(m.group("soc"))
                    i = float(m.group("i"))
                    v = float(m.group("v"))
                    t = float(m.group("t"))
                except ValueError:
                    continue

                if start_time is None:
                    start_time = ts
                elapsed = ts - start_time

                rows.append({
                    "time_s": round(elapsed, 3),
                    "se_currents_A": f"[{i}]",
                    "se_voltages_V": f"[{v}]",
                    "se_temperatures_K": f"[{t}]",
                    "se_socs": f"[{soc}]",
                    "se_capacities_C": "[18000]"
                })

        if not rows:
            continue

        df = pd.DataFrame(rows)
        df["diff"] = df["time_s"].diff().abs()
        df["group"] = (df["diff"] > TIME_GAP_THRESHOLD).cumsum()

        # Write each group CSV directly under Phone_updated_X
        for _, grp_df in df.groupby("group"):
            out_path = os.path.join(output_folder, f"output_{filename}.csv")
            grp_df.drop(columns=["diff", "group"]).to_csv(out_path, index=False)
            output_index += 1
    return True

def backup_folder(old_name):
    now = datetime.now()
    dt_string = now.strftime("%Y-%m-%d_%H-%M-%S")
    new_name = "Backup_" +old_name + "_" + dt_string
    os.rename(old_name, new_name)
    print(f"\n Folder {Fore.BLUE}{old_name}{Style.RESET_ALL} Backup Completed."
          f" Renamed to {Fore.BLUE}{new_name}{Style.RESET_ALL}")

if __name__ == '__main__':
    # get folders with Phine_# names
    valid_folders = get_valid_folders()
    if valid_folders:
        for folder in valid_folders:
            output_folder = create_output_folders(folder)
            if process_input_files(folder, output_folder):
                print(f"\n Folder : {Fore.GREEN}{Path(folder).name}{Style.RESET_ALL} completed,"
                      f" output results in : {Fore.GREEN}{Path(output_folder).name}{Style.RESET_ALL}")
                # rename input folder for backup
                backup_folder(Path(folder).name, )
    else:
        print("\n No Valid folders found: Use input folders with naming (Phone_1, Phone_2..etc)")

