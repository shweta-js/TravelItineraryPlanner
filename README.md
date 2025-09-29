# 🗺️ AI Travel Itinerary Planner

An intelligent travel planning application that generates personalized, day-by-day itineraries using the power of Large Language Models (LLMs). Built with Streamlit and LangChain, this app leverages the high-speed Groq API to provide users with creative and practical travel plans in seconds.

## ✨ Features

  * **Personalized Itineraries:** Generates unique travel plans based on user inputs.
  * **Intuitive UI:** A simple and clean user interface built with Streamlit.
  * **Detailed Inputs:** Users can specify:
      * Destination
      * Month of Travel
      * Travel Style (e.g., Adventure, Relaxing)
      * Budget Range (Budget-Friendly, Moderate, Luxury)
      * Miscellaneous special requests.
  * **Structured Output:** The AI provides a creative trip title and a detailed 3-day plan, including daily themes, activities, and budget considerations.
  * **High-Speed Generation:** Powered by the Groq API for near-instantaneous responses.

-----

## 🛠️ Tech Stack

  * **Backend:** Python
  * **LLM Framework:** LangChain
  * **LLM Provider:** Groq (using Llama3)
  * **Frontend:** Streamlit
  * **Dependencies:** `langchain-groq`, `python-dotenv`

-----

## 🚀 Getting Started

Follow these instructions to set up and run the project on your local machine.

### Prerequisites

  * Python 3.8+
  * Conda (or any other virtual environment manager)

### 1\. Clone the Repository

```bash
git clone https://github.com/shweta-js/TravelItineraryPlanner.git
cd your-repo-name
```

### 2\. Set Up the Environment

It is highly recommended to use a virtual environment to manage project dependencies.

```bash
# Create a new conda environment
conda create --name travel_planner python=3.10 -y

# Activate the environment
conda activate travel_planner
```

### 3\. Install Dependencies

Install all the required packages using the `requirements.txt` file.

```bash
pip install -r requirements.txt
```

### 4\. Set Up API Keys

You will need a free API key from Groq to run the application.

1.  Create a file named `.env` in the root of your project directory.

2.  Go to the [GroqCloud Console](https://console.groq.com/keys) to get your API key.

3.  Add the key to your `.env` file like this:

    ```
    GROQ_API_KEY="YOUR_GROQ_API_KEY_HERE"
    ```

### 5\. Run the Application

Once the setup is complete, you can run the Streamlit app with the following command:

```bash
streamlit run main.py
```

Your web browser should automatically open to the application's local address (usually `http://localhost:8501`). You can now start generating your personalized travel plans\!