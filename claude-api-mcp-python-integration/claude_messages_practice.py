from unittest.mock import Mock
from anthropic import Anthropic

# No real API calls will be made
client = Anthropic(api_key="dummy-key")

# Mock Claude's response
mock_response = Mock()

mock_response.id = "msg_mock_001"
mock_response.type = "message"
mock_response.role = "assistant"
mock_response.model = "claude-sonnet-4-5"
mock_response.stop_reason = "end_turn"

# Simulated content
mock_response.content = [
    Mock(
        type="text",
        text=(
            "Spark transformations are lazy operations "
            "that create a new DataFrame or RDD."
        )
    )
]

# Simulated token usage
mock_response.usage.input_tokens = 25
mock_response.usage.output_tokens = 18

# Replace the API method with a mock
client.messages.create = Mock(
    return_value=mock_response
)

# Construct a real SDK-style request
response = client.messages.create(
    model="claude-sonnet-4-5",
    max_tokens=1024,
    system="You are an expert Data Engineer.",
    messages=[
        {
            "role": "user",
            "content": "Explain Spark transformations."
        }
    ]
)

print("Message ID:", response.id)
print("Role:", response.role)
print("Response:", response.content[0].text)
print("Stop Reason:", response.stop_reason)
print("Input Tokens:", response.usage.input_tokens)
print("Output Tokens:", response.usage.output_tokens)