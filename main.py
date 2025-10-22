from torchtext import data , datasets
import torch
# For tokenization
TEXT = data.Field(tokenize='spacy',
    tokenizer_language='en_core_web_sm',
    include_lengths=True)
# For multi-class classification labels
LABEL = data.LabelField ()
# Load the TREC dataset
train_data, test_data = datasets.TREC.splits(TEXT, LABEL, fine_grained = False)