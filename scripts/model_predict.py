from scripts.model_serializer import get_model

def predict_model(sample_data, features):
    model = get_model()

    # Ensure it has same colum order
    sample_data = sample_data[features]

    predictions =  model.predict(sample_data)

    for i, pred in enumerate(predictions):
        print(f"Best Prediction for Customer {i + 1}: {pred}")

# Loads your trained model,
# Takes a few rows of customer data,
# Ensuring the columns are in the right format,
# Predicts churn (or any target),
# And prints out the prediction for each customer.

