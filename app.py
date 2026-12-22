def get_pipeline_status():
    return {
        "module": "06",
        "topic": "AWS DevOps & CI/CD",
        "author": "Siya Sarate",
        "stages": ["source", "build-and-test", "artifact", "deploy"],
    }


if __name__ == "__main__":
    print(get_pipeline_status())
