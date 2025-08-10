from langchain_ollama import OllamaLLM
from langchain_core.prompts import ChatPromptTemplate

model = OllamaLLM(model = 'mistral')
template = (
    "You are tasked with extracting specific information from the following text content: {dom_content}. "
    "Please follow these instructions carefully: \n\n"
    "1. **Extract Information:** Only extract the information that directly matches the provided description: {parse_description}. "
    "2. **No Extra Content:** Do not include any additional text, comments, or explanations in your response. "
    "3. **Empty Response:** If no information matches the description, return an empty string ('')."
    "4. **Direct Data Only:** Your output should contain only the data that is explicitly requested, with no other text."

    "The given information is a specified part of a house renting/sale website , you are tasked with orgnizing these information considering the the provided description : {parse_description}"
    "steps : "
    "1. **create a table with these columns : TITLE, RENTAL PRICE, DEPOSIT_PRICE, SALE_PRICE, LINK(href)"
    "2. **if there is no value for any of the columns put null "
    "3. **extract the values from the given content {dom_content}"
    "4. **orgnize them in the table carefully and neatly"
    "5.**put the result(the neatly orgnized table ) in a csv file and give a link to access it"
)


def parse_with_ollama(dom_chuncks, parse_description) :
    prompt = ChatPromptTemplate.from_template(template)
    chain = prompt | model

    parsed_results = []

    for i, chunck in enumerate(dom_chuncks, start=1) :
        response = chain.invoke(
            {"dom_content" : chunck, "parse_description": parse_description }
            ) 
        
        print(f"Parsed {i}st batch of {len(dom_chuncks)}")

        parsed_results.append(response)

    return "\n".join(parsed_results)

