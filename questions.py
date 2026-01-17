import pandas as pd
import os

# Create folder if it doesn't exist
folder_path = "watsappautomation"
if not os.path.exists(folder_path):
    os.makedirs(folder_path)



# Create quiz data with options
quizzes = {
    "Day": [186, 187, 188, 189, 190],
    "Question": [
        "Mystery function",
        "Repeat tuple simple",
        "Repeat tuple with loop",
        "Test function with y",
        "Numpy check shape"
    ],
    "Code": [
        "def mystery(x): return (str(x)*2, [x]*2)\na,b=mystery(7)\nprint(a)\nprint(b[0]+b[1])",
        "def repeat_tuple(t,n): return t*n\na=repeat_tuple((4,5,6),3)\nprint(a)",
        "def repeat_tuple(t,n): result=()\nfor i in range(n): result=result+t\nreturn result\na=repeat_tuple((1,2,3),2)\nprint(a)",
        "y=50\ndef test(): print(y)\n y=20\ntest()",
        "import numpy as np\ndef check_shape(): a=np.arange(6).reshape(2,3)\nreturn a.T.shape\nprint(check_shape())"
    ],
    "Option A": [
        "('77',[7,7])",
        "(4,5,6,4,5,6,4,5,6)",
        "(1,2,3,1,2,3)",
        "50",
        "(3,2)"
    ],
    "Option B": [
        "('77',[7])",
        "(12,15,18)",
        "(2,4,6)",
        "20",
        "(2,3)"
    ],
    "Option C": [
        "('7',7)",
        "(4,5,6)",
        "(1,1,2,2,3,3)",
        "Error",
        "(6,1)"
    ],
    "Option D": [
        "([7,7],'77')",
        "[4,5,6]*3",
        "[1,2,3,1,2,3]",
        "None",
        "(1,6)"
    ],
    "Answer": ["A","A","A","C","A"],
    "Notes": [
        "Tuple & list duplication",
        "Tuple repetition",
        "Loop concatenation",
        "UnboundLocalError due to local assignment",
        "Transpose changes shape"
    ]
}

# Convert to DataFrame
df = pd.DataFrame(quizzes)

# Now save CSV
df.to_csv(f"{folder_path}/python_quizzes.csv", index=False)
print("CSV saved successfully!")