
import docker


def get_container_status(container_name):
    """
    Retrieve Docker container status without modifying it.
    """
    try:
        client = docker.from_env()
        container = client.containers.get(container_name)

        return {
            "name": container.name,
            "id": container.short_id,
            "status": container.status,
            "image": container.image.tags
        }

    except docker.errors.NotFound:
        return {"error": f"Container '{container_name}' not found"}

    except docker.errors.DockerException as error:
        return {"error": str(error)}
