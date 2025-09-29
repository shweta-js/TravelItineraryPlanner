# langchain_helper.py

from langchain_groq import ChatGroq
from langchain.prompts import PromptTemplate
from langchain.chains import LLMChain
from langchain.chains import SequentialChain
from dotenv import load_dotenv
import os

load_dotenv()

llm = ChatGroq(temperature=0.7, model_name="openai/gpt-oss-20b")

def generate_travel_itinerary(travel_details):
    # Chain 1: Generate a catchy trip title (Remains the same)
    prompt_template_title = PromptTemplate(
        input_variables=['travel_details'],
        template="Suggest a catchy and creative title for a trip based on these details: {travel_details}."
    )
    title_chain = LLMChain(llm=llm, prompt=prompt_template_title, output_key="trip_title")

    # --- CHAIN 2 MODIFIED ---
    # The prompt is now enhanced to use the detailed user input.
    prompt_template_plan = PromptTemplate(
        input_variables=['trip_title', 'travel_details'],
        template="""You are an expert travel planner. Based on the trip titled '{trip_title}' and the user's detailed plan: '{travel_details}', 
        create a 3-day detailed itinerary.

        **Crucially, you must adhere to the user's specified budget and any miscellaneous requests mentioned in the plan.**

        For each day, provide:
        1. A theme for the day.
        2. A morning activity (approx. 9 AM - 1 PM).
        3. An afternoon activity (approx. 2 PM - 6 PM).
        4. An evening suggestion.
        5. An estimated daily budget category that strictly aligns with the user's overall budget preference.
        
        At the end, add a "Special Notes" section to specifically address any miscellaneous requests from the user.
        """
    )
    
    plan_chain = LLMChain(llm=llm, prompt=prompt_template_plan, output_key="itinerary_plan")

    # The SequentialChain configuration remains the same
    chain = SequentialChain(
        chains=[title_chain, plan_chain],
        input_variables=['travel_details'],
        output_variables=['trip_title', 'itinerary_plan'],
        verbose=True
    )

    response = chain({'travel_details': travel_details})
    
    return response