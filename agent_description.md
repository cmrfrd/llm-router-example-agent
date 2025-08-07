### Soup Information Agent

The Soup Information Agent is a web-based tool designed to provide comprehensive information about different types of soups. It offers a user-friendly interface for querying soup-related information and delivers detailed responses about soup recipes, ingredients, origins, and nutritional facts.

#### Functionality

*   **Web Interface:** Offers an interactive web page where users can submit soup-related queries and select the desired information type.
*   **Soup Knowledge Base:** Provides detailed information about various soups from around the world, including recipes, ingredients, cooking methods, and cultural significance.
*   **Information Generation:** Creates structured responses about soups, which can be detailed descriptions, ingredient lists, or cooking instructions.
*   **Comprehensive Coverage:** Covers a wide range of soup types including broths, bisques, chowders, stews, and international varieties.
*   **Health Check:** Includes an endpoint to verify the service status.

#### Inputs

*   **HTTP POST to `/soup-info` (via Web UI or API call):**
    *   `query` (string): The specific soup or soup-related question for which information is needed.
    *   `info_type` (string, optional): The desired type of information. Supported types include "general_info" (default), "recipe", and "nutrition".

#### Outputs

*   **HTTP GET from `/` (Web UI):**
    *   An HTML page (`static/index.html`) providing the user interface.
*   **HTTP POST from `/soup-info` (JSON response):**
    *   `information` (string): The generated soup information content, typically in Markdown format.
    *   `soup_type` (string): The type of soup being described.
    *   `origin` (string): The cultural or geographical origin of the soup.
    *   `difficulty` (string): Cooking difficulty level if applicable.

#### Prerequisites

*   **No API Keys Required:** This agent uses a built-in knowledge base and does not require external API keys.