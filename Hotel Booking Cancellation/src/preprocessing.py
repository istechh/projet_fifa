from sklearn.preprocessing import StandardScaler


def create_preprocessing_pipeline():
    features = [
        "number of adults",
        "number of children",
        "number of weekend nights",
        "number of week nights",
        "car parking space",
        "lead time",
        "average price",
        "special requests",
        "market segment type"
    ]
    return StandardScaler(), features
