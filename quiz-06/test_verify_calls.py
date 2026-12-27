from unittest.mock import Mock


def test_verify_mock_calls():
    mock_service = Mock()

    mock_service.send("Hello")
    mock_service.send("World")

    mock_service.send.assert_called()
    assert mock_service.send.call_count == 2

    mock_service.send.assert_called_with("World")
    mock_service.send.assert_any_call("Hello")

    assert mock_service.send.call_args_list == [
        (("Hello",), {}),
        (("World",), {}),
    ]
    