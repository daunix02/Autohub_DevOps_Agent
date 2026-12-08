
import docker
import logging

logger = logging.getLogger(__name__)

def get_container_status(container_name):
    """
    Retrieve Docker container status without modifying it.
    """
    try:
        client = docker.from_env()
        container = client.containers.get(container_name)
        logger.info("Successfully retrieved container: %s", container_name)

        return {
            "name": container.name,
            "id": container.short_id,
            "status": container.status,
            "image": container.image.tags
        }
    

    except docker.errors.NotFound:
        logger.warning("Container not found: %s", container_name)
        return {"error": f"Container '{container_name}' not found"}


    except docker.errors.DockerException as error:
        logger.error("Docker error while retrieving container %s: %s", container_name, error)
        return {"error": str(error)}
    
