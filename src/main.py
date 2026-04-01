from baltic_scanner.pipeline import run_pipeline


if __name__ == "__main__":
    result = run_pipeline(
        input_path="sample_data/baltic_sample_fundamentals.csv",
        output_path="output/sample_ranked_results.csv",
    )
    print(result.to_string(index=False))
