
from unittest.mock import patch, MagicMock

from src.docker_collector import get_container_status
import docker
def test_container_status():

    # Arrange: create a simulated Docker container
    mock_container = MagicMock()
    mock_container.name = "autohub-container"
    mock_container.short_id = "abc123"
    mock_container.status = "running"
    mock_container.image.tags = ["daunix02/autohub:1.0_28112026"]

    # Arrange: simulate Docker client
    mock_client = MagicMock()
    mock_client.containers.get.return_value = mock_container

    # Act: replace the real Docker connection with our mock
    with patch("src.docker_collector.docker.from_env", return_value=mock_client):
        result = get_container_status("autohub-container")

    # Assert: validate returned information
    assert result["name"] == "autohub-container"
    assert result["id"] == "abc123"
    assert result["status"] == "running"
    assert result["image"] == ["daunix02/autohub:1.0_28112026"]

    mock_client.containers.get.assert_called_once_with("autohub-container")


def test_container_not_found():

    mock_client = MagicMock()

    mock_client.containers.get.side_effect = docker.errors.NotFound(
        "Container not found"
    )

    with patch(
        "src.docker_collector.docker.from_env",
        return_value=mock_client
    ):
        result = get_container_status("missing-container")

    assert result == {
        "error": "Container 'missing-container' not found"
    }
    
def test_docker_daemon_unavailable():
    with patch(
        "src.docker_collector.docker.from_env",
        side_effect=docker.errors.DockerException(
            "Docker daemon unavailable"
        )
    ):
        result = get_container_status("autohub-container")

    assert result == {"error": "Docker daemon unavailable"}
