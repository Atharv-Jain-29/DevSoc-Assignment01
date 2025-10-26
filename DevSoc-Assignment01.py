from google import genai
import json
import os

API_KEY = os.getenv("GEMINI_API_KEY")
MODEL_NAME = "gemini-2.5-flash"

INPUT_FILE_PATH= "test.txt"
OUTPUT_FILE_PATH = "response.json"

def load_prompt (file_path : str) -> str:
    with open(file_path,"r",encoding = "utf-8") as file :
        return file.read().strip()
    
def call_gemini_api(prompt : str) -> str:
    client = genai.Client(api_key = API_KEY)

    response = client.models.generate_content(
        model = MODEL_NAME,
        contents = prompt,
    )
    return response.text

def save_response(response_text:str,file_path:str):
    with open(file_path,"w",encoding = "utf-8") as json_file:
        json.dump({"response":response_text},json_file,indent = 4)

def main():
    prompt = load_prompt(INPUT_FILE_PATH)
    response_text = call_gemini_api(prompt)
    save_response(response_text,OUTPUT_FILE_PATH)
    print(f"Response saved successfully to : {OUTPUT_FILE_PATH}")

if __name__ == "__main__":
    if not API_KEY:
        raise ValueError("Missing API key.Set GEMINI_API_KEY environment variable.")
    main()     
