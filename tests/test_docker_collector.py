
from unittest.mock import patch, MagicMock

from src.docker_collector import get_container_status
from src.docker_collector import get_remote_container_metadata
import docker
from src.docker_collector import get_remote_container_status
from src.docker_collector import get_remote_container_logs
from src.docker_collector import get_remote_container_logs
from src.docker_collector import _run_remote_inspection

from unittest.mock import patch, MagicMock
import json
import subprocess

def test_remote_container_status():
    mock_result = MagicMock()
    mock_result.stdout = json.dumps({
        "operation": "status",
        "result": "running"
    })
    mock_result.stderr = ""

    with patch(
        "src.docker_collector.subprocess.run",
        return_value=mock_result
    ) as mock_ssh:

        result = get_remote_container_status()

    assert result["operation"] == "status"
    assert result["result"] == "running"

    mock_ssh.assert_called_once()


def test_container_status(caplog):

    # Arrange: create a simulated Docker container
    caplog.set_level("INFO")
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
    assert "Successfully retrieved container: autohub-container" in caplog.text

    mock_client.containers.get.assert_called_once_with("autohub-container")


def test_container_not_found(caplog):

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
    assert "Container not found: missing-container" in caplog.text
    
def test_docker_daemon_unavailable(caplog):
    with patch(
        "src.docker_collector.docker.from_env",
        side_effect=docker.errors.DockerException(
            "Docker daemon unavailable"
        )
    ):
        result = get_container_status("autohub-container")

    assert result == {"error": "Docker daemon unavailable"}
    assert "Docker error while retrieving container autohub-container" in caplog.text

def test_remote_container_metadata():
    mock_result = MagicMock()
    mock_result.stdout = json.dumps({
        "operation": "metadata",
        "result": '"daunix02/autohub:1.0_28112026"'
    })
    mock_result.stderr = ""

    with patch(
        "src.docker_collector.subprocess.run",
        return_value=mock_result
    ) as mock_ssh:

        result = get_remote_container_metadata()

    assert result["operation"] == "metadata"
    assert result["result"] == '"daunix02/autohub:1.0_28112026"'

def test_remote_container_logs():
    mock_result = MagicMock()
    mock_result.stdout = json.dumps({
        "operation": "logs",
        "result": "AutoHub application started"
    })
    mock_result.stderr = ""

    with patch(
        "src.docker_collector.subprocess.run",
        return_value=mock_result
    ) as mock_ssh:

        result = get_remote_container_logs()

    assert result["operation"] == "logs"
    assert result["result"] == "AutoHub application started"

def test_remote_container_logs_empty():
    mock_result = MagicMock()
    mock_result.stdout = json.dumps({
        "operation": "logs",
        "result": ""
    })
    mock_result.stderr = ""

    with patch(
        "src.docker_collector.subprocess.run",
        return_value=mock_result
    ):
        result = get_remote_container_logs()

    assert result["operation"] == "logs"
    assert result["result"] == ""
def test_remote_container_logs_ssh_failure():
    with patch(
        "src.docker_collector.subprocess.run",
        side_effect=subprocess.CalledProcessError(
            returncode=255,
            cmd=["ssh"]
        )
    ):
        result = get_remote_container_logs()

    assert "error" in result

def test_remote_container_logs_helper_failure():
        with patch(
        "src.docker_collector.subprocess.run",
        side_effect=subprocess.CalledProcessError(
            returncode=1,
            cmd=["ssh"]
        )
    ):
            result = get_remote_container_logs()

def test_remote_inspection_rejects_unsupported_operation():
    with patch(
        "src.docker_collector.subprocess.run"
    ) as mock_ssh:
        result = _run_remote_inspection("restart")

    assert result == {"error": "Unsupported remote operation"}
    mock_ssh.assert_not_called()

   ## mock_ssh.assert_called_once()
