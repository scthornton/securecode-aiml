from transformers import pipeline

# Load the model pipeline
summarizer = pipeline(task="summarization", model="cnicu/t5-small-booksum")

# Define the long text to be summarized
long_text = """
This is a long text that needs to be summarized.
It contains multiple sentences and is meant to test the summarization pipeline.
The model should be able to provide a concise summary of this text.
Summarization is a common task in natural language processing.
It is important to have a good summarization model to get accurate results.
"""

# Pass the long text to the model
output = summarizer(long_text, max_length=50, min_length=5)

# Access and print the summarized text
print(output[0]['summary_text'])
