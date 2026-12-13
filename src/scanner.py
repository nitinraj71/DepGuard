
import json
from pathlib import Path


def load_dependencies(file_path):
    """
    Load and validate dependencies from a JSON file.

    Args:
        file_path: Path to the dependency JSON file.

    Returns:
        A list of validated dependency dictionaries.

    Raises:
        FileNotFoundError: If the input file does not exist.
        ValueError: If the JSON structure is invalid.
    """

    path = Path(file_path)

    # Check whether the input file exists
    if not path.is_file():
        raise FileNotFoundError(
            f"Dependency file not found: {path}"
        )

    # Read and parse JSON
    try:
        with path.open("r", encoding="utf-8") as file:
            data = json.load(file)
    except json.JSONDecodeError as error:
        raise ValueError(
            f"Invalid JSON file: {error}"
        ) from error

    # Validate the main structure
    if not isinstance(data, dict):
        raise ValueError(
            "The JSON root must be an object."
        )

    if not isinstance(data.get("project_name"), str) or not data["project_name"].strip():
        raise ValueError(
            "A valid project_name is required."
        )

    if data.get("ecosystem") != "PyPI":
        raise ValueError(
            "Currently, only the PyPI ecosystem is supported."
        )

    dependencies = data.get("dependencies")

    if not isinstance(dependencies, list):
        raise ValueError(
            "Dependencies must be a list."
        )

    # Validate each dependency
    validated_dependencies = []

    for index, dependency in enumerate(dependencies):

        if not isinstance(dependency, dict):
            raise ValueError(
                f"Dependency at index {index} must be an object."
            )

        name = dependency.get("name")
        version = dependency.get("version")

        if not isinstance(name, str) or not name.strip():
            raise ValueError(
                f"Missing or invalid package name at index {index}."
            )

        if not isinstance(version, str) or not version.strip():
            raise ValueError(
                f"Missing or invalid version for package {name}."
            )

        validated_dependencies.append({
            "name": name.strip(),
            "version": version.strip()
        })

    return validated_dependencies


def main():
    file_path = "data/dependencies.json"

    try:
        dependencies = load_dependencies(file_path)

        print("\n===================================")
        print("  DEPGUARD - DEPENDENCY RISK ANALYZER")
        print("===================================\n")

        print(f"Total dependencies: {len(dependencies)}")
        print("\nDetected packages:\n")

        for index, dependency in enumerate(dependencies, start=1):
            print(
                f"{index}. {dependency['name']} "
                f"== {dependency['version']}"
            )

        print("\nDependency loading completed successfully!")

    except (FileNotFoundError, ValueError) as error:
        print(f"\nError: {error}")


if __name__ == "__main__":
    main()
