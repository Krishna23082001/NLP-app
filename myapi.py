#pip install nlpcloud
import nlpcloud
class API:
    def Sentiment_Analysis(self,text):
        client = nlpcloud.Client("gpt-oss-120b", "e3f8cd6a47f3da188b048eca6b4f675cefb6a394", gpu=True)
        response=client.sentiment(text,target="NLP Cloud")
        return response
    
    def Chatbot_Analysis(self,text):
        client = nlpcloud.Client("gpt-oss-120b", "b028d393a0377b01c01ee0bcb304a598a1b1ea7b", gpu=True)
        response=client.chatbot(text,
            context="""This is a discussion between a human and an AI. The human is sad but the AI is empathetic and reassuring. The AI is called Patrick.""",
            history=[
            {
                "input":"Hello friend",
                "response":"Hi there, how is it going today?"
            },
            {
                "input":"Well, not that good...",
                "response":"Oh? What happened?"
            }])
        return response
    def gs_corection(self,text):
        client = nlpcloud.Client("gpt-oss-120b", "b028d393a0377b01c01ee0bcb304a598a1b1ea7b", gpu=True)
        response=client.gs_correction(text)
        return response