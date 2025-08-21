from transformers import pipeline
classifier = pipeline(
    "sentiment-analysis", 
    model="cardiffnlp/twitter-roberta-base-sentiment"
)

result=classifier("this resturant is awsome")
print(result)