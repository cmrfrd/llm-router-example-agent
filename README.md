# Soup Information Agent

A comprehensive soup information agent powered by LLM Router that provides detailed information about soups from around the world through an easy-to-use web interface.

## Features

- 🍲 **Comprehensive Soup Knowledge**: Get detailed information about any soup using advanced LLM capabilities
- 📝 **Multiple Information Types**: Generate general information, detailed recipes, or nutritional facts
- 🌐 **Web Interface**: Simple, clean HTML interface with no dependencies
- ⚡ **Instant Results**: Get comprehensive soup information in seconds
- 🌍 **Global Coverage**: Information about soups from all cultures and cuisines
- 🚀 **Easy Setup**: Minimal configuration with LLM Router integration

## Prerequisites

- Python 3.11 or later
- LLM Router setup with API key file at `/etc/llm-router/api-key`
- LLM Router URL is built into the runtime environment

## Quick Start

### 1. Clone and Install

```bash
# Clone the repository
git clone <your-repo-url>
cd llm-router-agent-example

# Install dependencies
pip install -r requirements.txt
```

### 2. Set Up LLM Router

Configure your LLM Router API key:

1. **API Key File**: Ensure your API key is available at `/etc/llm-router/api-key`
2. **LLM Router URL**: Built into the runtime environment (no configuration needed)

Set up the API key file:

```bash
# Create API key file
sudo mkdir -p /etc/llm-router
echo "your_api_key_here" | sudo tee /etc/llm-router/api-key

# Set appropriate permissions
sudo chmod 600 /etc/llm-router/api-key
```

### 3. Run the Server

```bash
python server.py
```

The server will start at `http://localhost:8000`

## Usage

1. Open your browser and go to `http://localhost:8000`
2. Enter your soup query (e.g., "chicken noodle soup", "French onion soup", "miso soup")
3. Select the information type:
   - **General Information**: Comprehensive overview, history, and cultural significance
   - **Recipe**: Detailed ingredients list and step-by-step cooking instructions
   - **Nutrition Facts**: Nutritional information, health benefits, and dietary considerations
4. Click "Get Soup Info" and get instant results

## Project Structure

```
llm-router-agent-example/
├── server.py              # FastAPI backend server
├── static/
│   └── index.html        # Web interface
├── requirements.txt      # Python dependencies
├── agent_description.md  # Agent documentation
├── deployment_config.yaml # Deployment configuration
└── README.md            # This file
```

## API Endpoints

- `GET /` - Serves the web interface
- `POST /soup-info` - Gets comprehensive soup information
- `GET /health` - Health check and service status

### Soup Information Endpoint

```bash
curl -X POST "http://localhost:8000/soup-info" \
  -H "Content-Type: application/json" \
  -d '{
    "query": "chicken noodle soup",
    "info_type": "recipe"
  }'
```

Response:
```json
{
  "information": "# Chicken Noodle Soup Recipe\n\n## Ingredients:\n- 1 whole chicken...",
  "soup_type": "Chicken Noodle Soup",
  "origin": "American/European",
  "difficulty": "Easy"
}
```

## Configuration

The soup information agent uses GPT-4o models via LLM Router. Typical requests:
- Complete in seconds
- Cost depends on your LLM Router pricing
- Generate comprehensive, accurate soup information

## Troubleshooting

### "Service may not be fully operational" warning
- Verify API key file exists at `/etc/llm-router/api-key`
- Check the `/health` endpoint to verify service status
- Ensure API key file has correct permissions (600)

### LLM client creation fails
- Check API key file permissions and content
- Verify the API key file is readable by the application
- Ensure the LLM Router runtime environment is properly configured

### Empty or generic responses
- Try more specific soup names (e.g., "Italian minestrone" vs "soup")
- Different information types may provide varying detail levels
- Check LLM Router logs for any processing issues

## Security Notes

- Never commit API keys to version control
- Secure the `/etc/llm-router/api-key` file with appropriate permissions (600)
- The LLM Router URL is built into the runtime for security
- Consider using secrets management in production environments

## Learn More

- [OpenAI API Documentation](https://platform.openai.com/docs)
- [FastAPI Documentation](https://fastapi.tiangolo.com/)
- [LLM Router Setup Guide](https://your-llm-router-docs.com/)

## Example Queries

Try these soup queries to explore the agent's capabilities:

- **Classic Soups**: "chicken noodle soup", "tomato soup", "clam chowder"
- **International**: "pho", "borscht", "gazpacho", "miso soup"
- **Regional Specialties**: "New England clam chowder", "Italian wedding soup", "French onion soup"
- **Dietary Specific**: "vegan mushroom soup", "keto broccoli soup", "gluten-free chicken soup"

## License

This example is provided as-is for educational purposes. 
