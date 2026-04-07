from langchain_core.language_models.llms import LLM
import requests  as rq

class CustomLangOllama(LLM):

    def custom_llm_ollama(self, prompt: str)-> dict:
        link = "http://localhost:11434/api/generate"
        body = {
            "model":"llama3",
            "prompt":prompt,
            "stream":False
        }
        response = rq.post(link, json=body)

        return {"response":response.json()["response"]
        }
    
    def _call(self,prompt:str ,stop=None)-> dict:
        result = self.custom_llm_ollama(prompt)
        return result.get("response")

    @property
    def _llm_type(self):
        return "custom_ollama"

   
    
