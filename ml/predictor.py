import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.tree import DecisionTreeRegressor
from sklearn.ensemble import RandomForestRegressor

from sklearn.metrics import (
    r2_score,
    mean_absolute_error,
    mean_squared_error
)


class Predictor:

    @staticmethod
    def train(df, target, algorithm):

        # Copy dataset
        data = df.copy()

        # Remove rows containing missing values
        data = data.dropna()

        # Target variable
        y = data[target]

        # Feature variables
        X = data.drop(columns=[target])

        # Remove ID-like columns
        drop_cols = [
            col for col in X.columns
            if any(
                key in col.lower()
                for key in ["id", "order", "tracking"]
            )
        ]

        X = X.drop(columns=drop_cols, errors="ignore")

        # Convert datetime columns into numeric timestamps
        for col in X.columns:
            if pd.api.types.is_datetime64_any_dtype(X[col]):
                X[col] = X[col].astype("int64") // 10**9

        # Convert categorical columns
        X = pd.get_dummies(
            X,
            drop_first=True
        )

        # Convert everything into float
        X = X.astype("float64")

        # Split dataset
        X_train, X_test, y_train, y_test = train_test_split(
            X,
            y,
            test_size=0.20,
            random_state=42
        )

        # Select model
        if algorithm == "Linear Regression":
            model = LinearRegression()

        elif algorithm == "Decision Tree":
            model = DecisionTreeRegressor(
                random_state=42
            )

        else:
            model = RandomForestRegressor(
                n_estimators=100,
                random_state=42
            )

        # Train model
        model.fit(X_train, y_train)

        # Predict
        predictions = model.predict(X_test)

        # Metrics
        r2 = r2_score(y_test, predictions)

        mae = mean_absolute_error(
            y_test,
            predictions
        )

        rmse = (
            mean_squared_error(
                y_test,
                predictions
            )
        ) ** 0.5

        return {
            "model": model,
            "r2": r2,
            "mae": mae,
            "rmse": rmse,
            "actual": y_test,
            "predicted": predictions,
            "features": X.columns
        }