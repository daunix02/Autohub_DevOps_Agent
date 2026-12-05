
from src.docker_collector import get_container_status


def test_container_status():
    result = get_container_status("autohub-container")

    print(result)

    assert "error" not in result
    assert result["name"] == "autohub-container"
    assert result["status"] in ["running", "exited"]