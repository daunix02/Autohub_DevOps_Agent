
import docker
import logging
import subprocess
import json
logger = logging.getLogger(__name__)
UBUNTU_HOST = "192.168.64.2"
SSH_USER = "datta"
REMOTE_HELPER = "/usr/local/bin/autohub-inspect"


def get_remote_container_status():
    """
    Retrieve AutoHub container status from Ubuntu through SSH.
    """
    try:
        result = subprocess.run(
            [
                "ssh",
                "-o", "BatchMode=yes",
                f"{SSH_USER}@{UBUNTU_HOST}",
                "sudo", "-n", REMOTE_HELPER, "status"
            ],
            capture_output=True,
            text=True,
            timeout=15,
            check=True
        )

        response = json.loads(result.stdout)

        logger.info("Retrieved remote container status")

        return response

    except subprocess.TimeoutExpired:
        logger.error("SSH inspection timed out")
        return {"error": "SSH inspection timed out"}

    except subprocess.CalledProcessError as error:
        logger.error("Remote inspection failed: %s", error.stderr)
        return {"error": "Remote inspection failed"}

    except json.JSONDecodeError:
        logger.error("Invalid JSON returned by remote helper")
        return {"error": "Invalid response from remote helper"}

    except OSError as error:
        logger.error("SSH execution failed: %s", error)
        return {"error": "SSH execution failed"}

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
    
def get_remote_container_metadata():
    """
    Retrieve AutoHub container Metadata from Ubuntu through SSH.
    """
    try:
        result = subprocess.run(
            [
                "ssh",
                "-o", "BatchMode=yes",
                f"{SSH_USER}@{UBUNTU_HOST}",
                "sudo", "-n", REMOTE_HELPER, "metadata"
            ],
            capture_output=True,
            text=True,
            timeout=15,
            check=True
        )

        response = json.loads(result.stdout)

        logger.info("Retrieved remote container metadata")

        return response

    except subprocess.TimeoutExpired:
        logger.error("SSH inspection timed out")
        return {"error": "SSH inspection timed out"}

    except subprocess.CalledProcessError as error:
        logger.error("Remote inspection failed: %s", error.stderr)
        return {"error": "Remote inspection failed"}

    except json.JSONDecodeError:
        logger.error("Invalid JSON returned by remote helper")
        return {"error": "Invalid response from remote helper"}

    except OSError as error:
        logger.error("SSH execution failed: %s", error)
        return {"error": "SSH execution failed"}
    
def get_remote_container_logs():
    """
    Retrieve AutoHub container logs from Ubuntu through SSH.
    """
    try:
        result = subprocess.run(
            [
                "ssh",
                "-o", "BatchMode=yes",
                f"{SSH_USER}@{UBUNTU_HOST}",
                "sudo", "-n", REMOTE_HELPER, "logs"
            ],
            capture_output=True,
            text=True,
            timeout=15,
            check=True
        )

        response = json.loads(result.stdout)
        

        logger.info("Retrieved remote container logs")

        return response

    except subprocess.TimeoutExpired:
        logger.error("SSH inspection timed out")
        return {"error": "SSH inspection timed out"}

    except subprocess.CalledProcessError as error:
        logger.error("Remote inspection failed: %s", error.stderr)
        return {"error": "Remote inspection failed"}

    except json.JSONDecodeError:
        logger.error("Invalid JSON returned by remote helper")
        return {"error": "Invalid response from remote helper"}

    except OSError as error:
        logger.error("SSH execution failed: %s", error)
        return {"error": "SSH execution failed"}

