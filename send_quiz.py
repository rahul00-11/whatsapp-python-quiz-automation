import pandas as pd
import pywhatkit
import os

# Folder and CSV paths
folder = "watsappautomation"
csv_path = f"{folder}/python_quizzes.csv"
index_file = f"{folder}/sent_index.txt"

# Create folder if it doesn't exist
if not os.path.exists(folder):
    os.makedirs(folder)

# Load quizzes
df = pd.read_csv(csv_path)

# Function to get next quiz
def get_next_quiz():
    if not os.path.exists(index_file):
        last_index = -1
    else:
        with open(index_file, "r") as f:
            last_index = int(f.read().strip())

    next_index = (last_index + 1) % len(df)
    quiz = df.iloc[next_index]

    with open(index_file, "w") as f:
        f.write(str(next_index))

    return quiz

# Get quiz
quiz = get_next_quiz()

message = f"📝 Python Quiz Day {quiz['Day']}:\n\n"
message += f"Q: {quiz['Question']}\n\n"
message += f"Code:\n{quiz['Code']}\n\n"
message += f"A) {quiz['Option A']}\n"
message += f"B) {quiz['Option B']}\n"
message += f"C) {quiz['Option C']}\n"
message += f"D) {quiz['Option D']}\n\n"
message += "Reply with the correct option!"

phone_number = "+9170667 66072"  # NO spaces

# 🔥 TEST TIME: 10:20 PM
hour = 22
minute = 25

pywhatkit.sendwhatmsg(phone_number, message, hour, minute)

print("✅ Test quiz scheduled for 10:20 PM. Check WhatsApp!")
