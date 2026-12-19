"""Treina e avalia o modelo de classificacao: python -m ai.train"""
from ai.classification.classifier import MODEL_PATH, evaluate_model, train_and_save

if __name__ == "__main__":
    train_and_save()
    print(f"Modelo guardado em {MODEL_PATH}")
    result = evaluate_model()
    print(f"Precisao no conjunto de teste (20%): {result['accuracy']:.1%}")
    print(f"Erros so para o nivel vizinho:       {result['within_one_level']:.1%}")
    print(result["report"])
