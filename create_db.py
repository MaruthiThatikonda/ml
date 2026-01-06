import pandas as pd
import sqlite3
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# CHANGE THESE FILENAMES after you confirm them
train_path = os.path.join(BASE_DIR, "NSL_Dataset", "Train+.txt")
test_path  = os.path.join(BASE_DIR, "NSL_Dataset", "Test+.txt")

db_path = os.path.join(BASE_DIR, "data", "Disaster_ETL.db")

# Column names for NSL-KDD dataset
columns = [
    "duration","protocol_type","service","flag","src_bytes","dst_bytes","land",
    "wrong_fragment","urgent","hot","num_failed_logins","logged_in","num_compromised",
    "root_shell","su_attempted","num_root","num_file_creations","num_shells",
    "num_access_files","num_outbound_cmds","is_host_login","is_guest_login",
    "count","srv_count","serror_rate","srv_serror_rate","rerror_rate",
    "srv_rerror_rate","same_srv_rate","diff_srv_rate","srv_diff_host_rate",
    "dst_host_count","dst_host_srv_count","dst_host_same_srv_rate",
    "dst_host_diff_srv_rate","dst_host_same_src_port_rate",
    "dst_host_srv_diff_host_rate","dst_host_serror_rate",
    "dst_host_srv_serror_rate","dst_host_rerror_rate",
    "dst_host_srv_rerror_rate","label","difficulty"
]

# Read the files
train_df = pd.read_csv(train_path, names=columns)
test_df  = pd.read_csv(test_path, names=columns)

df = pd.concat([train_df, test_df], ignore_index=True)

# Create DB
conn = sqlite3.connect(db_path)
df.to_sql("messages", conn, if_exists="replace", index=False)
conn.close()
