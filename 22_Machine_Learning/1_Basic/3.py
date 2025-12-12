import scipy as norm

def calculate_accuracy(predictions, labels):
    correct = sum(p == l for p, l in zip(predictions, labels))
    return correct / len(labels)

def calculate_misclassification(predictions, labels):
    misclassified = sum(p != l for p, l in zip(predictions, labels))
    return 100.0 * misclassified / len(labels)

def threshold_classi(data, threshold):
    return ['M' if height > threshold else 'F' for height in data]

def likelihood_classi(data, mean_female, mean_male, std_dev):
    prob_female = norm.pdf(data, mean_female, std_dev)
    prob_male = norm.pdf(data, mean_male, std_dev)
    return ['F' if pf > pm else 'M' for pf, pm in zip(prob_female, prob_male)]
