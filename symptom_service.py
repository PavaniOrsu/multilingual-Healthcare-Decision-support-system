from models.bert_model import predict_symptoms


def process_symptoms(text):

    result = predict_symptoms(text)

    return result