def describe_ml_pipeline() -> list[str]:
    """Return the core stages of a standard machine learning workflow."""
    return [
        "Define problem and collect data",
        "Explore and preprocess features",
        "Train and validate baseline model",
        "Evaluate metrics and iterate",
    ]


def main() -> None:
    stages = describe_ml_pipeline()
    print("ML Workflow Stages:")
    for step, stage in enumerate(stages, start=1):
        print(f"{step}. {stage}")


if _name_ == "_main_":
    main()
