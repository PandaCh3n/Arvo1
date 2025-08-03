def parse_description(description: str):
    description = description.lower()

    frameworks = ["flask", "django", "node.js", "nodejs", "fastapi", "express"]
    clouds = ["aws", "azure", "gcp", "google cloud", "google"]

    detected_framework = None
    detected_cloud = None

    for fw in frameworks:
        if fw in description:
            detected_framework = fw.replace("node.js", "nodejs")  # Unified Naming
            break

    for cloud in clouds:
        if cloud in description:
            if "aws" in cloud:
                detected_cloud = "aws"
            elif "azure" in cloud:
                detected_cloud = "azure"
            elif "gcp" in cloud or "google" in cloud:
                detected_cloud = "gcp"
            break

    return {
        "framework": detected_framework,
        "cloud": detected_cloud
    }
