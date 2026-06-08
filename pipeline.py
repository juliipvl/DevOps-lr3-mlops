from kfp import dsl, compiler


@dsl.component(
    base_image="python:3.11",
    packages_to_install=["scikit-learn", "pandas", "joblib"]
)
def train_model() -> float:
    from sklearn.datasets import load_iris
    from sklearn.model_selection import train_test_split
    from sklearn.ensemble import RandomForestClassifier
    from sklearn.metrics import accuracy_score

    data = load_iris()
    X = data.data
    y = data.target

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )

    model = RandomForestClassifier(n_estimators=100, random_state=42)
    model.fit(X_train, y_train)

    predictions = model.predict(X_test)
    accuracy = accuracy_score(y_test, predictions)

    print(f"Model accuracy: {accuracy}")
    return accuracy


@dsl.component(base_image="python:3.11")
def print_result(accuracy: float):
    print(f"Pipeline finished successfully.")
    print(f"Final model accuracy: {accuracy}")


@dsl.pipeline(
    name="iris-classification-pipeline",
    description="Simple ML Ops pipeline for Iris classification using Random Forest"
)
def iris_pipeline():
    train_task = train_model()
    print_result(accuracy=train_task.output)


if __name__ == "__main__":
    compiler.Compiler().compile(
        pipeline_func=iris_pipeline,
        package_path="iris_pipeline.yaml"
    )