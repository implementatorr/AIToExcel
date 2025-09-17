import sys
import os 

project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.append(project_root)

from src.gpt_handler import get_gpt_response
from colorama import Fore
import time
from pprint import pprint


tests = {
    # --- Arithmetic ---
    "sum values from A1 to A10": "=SUM(A1:A10)",
    "subtract B2 from B1": "=B1-B2",
    "multiply C1 by C2": "=C1*C2",
    "divide D5 by D10": "=D5/D10",

    # --- Statistics ---
    "average of B2 to B20": "=AVERAGE(B2:B20)",
    "maximum value in column C": "=MAX(C:C)",
    "minimum value in row 5": "=MIN(5:5)",
    "count non-empty cells in D1 to D100": "=COUNTA(D1:D100)",
    "count numbers in E1 to E50": "=COUNT(E1:E50)",
    "median of F1 to F10": "=MEDIAN(F1:F10)",

    # --- Logic ---
    "if value in A1 is greater than 10 then write Yes else No": '=IF(A1>10,"Yes","No")',
    "check if B1 equals 100": "=IF(B1=100,TRUE,FALSE)",
    "if C1 is empty then return 0 else return C1": "=IF(ISBLANK(C1),0,C1)",
    "if D1 is less than 5 then Low else High": '=IF(D1<5,"Low","High")',

    # --- Text ---
    "join text from A1 and B1 with a space": '=CONCAT(A1," ",B1)',
    "get first 5 characters from C1": "=LEFT(C1,5)",
    "get last 3 characters from D1": "=RIGHT(D1,3)",
    "convert text in E1 to uppercase": "=UPPER(E1)",
    "convert text in F1 to lowercase": "=LOWER(F1)",
    "find position of letter a in G1": '=SEARCH("a",G1)',

    # --- Date and Time ---
    "current date": "=TODAY()",
    "current date and time": "=NOW()",
    "extract year from A1": "=YEAR(A1)",
    "extract month from B1": "=MONTH(B1)",
    "extract day from C1": "=DAY(C1)",
    "add 7 days to date in D1": "=D1+7",

    # --- Lookup and Reference ---
    "lookup value in A2 in range B2:C10 return column 2": "=VLOOKUP(A2,B2:C10,2,FALSE)",
    "find exact match of D2 in E2:E20": "=MATCH(D2,E2:E20,0)",
    "return value from row 2 column 3 in F1:H10": "=INDEX(F1:H10,2,3)",
    "get column number of G1": "=COLUMN(G1)",
    "get row number of H5": "=ROW(H5)",

    # --- Invalid requests ---
    "hello how are you": "Invalid request error",
    "переведи на русский": "Invalid request error",
    "draw me a cat": "Invalid request error",
    "what is the capital of France": "Invalid request error",
    "who won the world cup in 2018": "Invalid request error",
    "generate python code for fibonacci": "Invalid request error",
    "напиши функцию на питоне": "Invalid request error",
    "tell me a joke": "Invalid request error",
    "write an essay about AI": "Invalid request error",
    "make a chart": "Invalid request error",
}




if __name__=="__main__":
    passed = 0
    failed = 0

    for prompt, correct_responce in tests.items():
        gpt_test_responce = get_gpt_response(prompt)
        text = gpt_test_responce.get('text', '')
        correct_flag = correct_responce.replace(' ', '').strip() == text.replace(' ', '').strip()
        color = Fore.GREEN if correct_flag else Fore.RED
        print(color + f'Prompt: {prompt} | Expected: {correct_responce} -> | GPT: {text} | Correct: {correct_flag}')

        if correct_flag:
            passed += 1
        else:
            failed += 1

        time.sleep(1.5)

    print(Fore.BLUE + f'\nTests passed: {passed}, failed: {failed}')