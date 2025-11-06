from simple_llm_api import OpenAIAPI


openai = OpenAIAPI(model="MODEL_NAME")
openai._openai_endpoint = "http://localhost:8080/v1/chat/completions"

response = openai.simple_request("Hi!")
print(response)