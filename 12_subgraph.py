
from typing_extensions import TypedDict
from langgraph.graph import StateGraph, START, END
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
load_dotenv()
True
class SubState(TypedDict):

    input_text: str
    translated_text: str
subgraph_llm = ChatOpenAI(model='gpt-4o')
def translate_text(state: SubState):

    prompt = f"""
Translate the following text to Hindi.
Keep it natural and clear. Do not add extra content.

Text:
{state["input_text"]}
""".strip()
    
    translated_text = subgraph_llm.invoke(prompt).content

    return {'translated_text': translated_text}
subgraph_builder = StateGraph(SubState)

subgraph_builder.add_node('translate_text', translate_text)

subgraph_builder.add_edge(START, 'translate_text')
subgraph_builder.add_edge('translate_text', END)

subgraph = subgraph_builder.compile()
class ParentState(TypedDict):

    question: str
    answer_eng: str
    answer_hin: str
    
parent_llm = ChatOpenAI(model='gpt-4o-mini')
def generate_answer(state: ParentState):

    answer = parent_llm.invoke(f"You are a helpful assistant. Answer clearly.\n\nQuestion: {state['question']}").content
    return {'answer_eng': answer}
def translate_answer(state: ParentState):

    # call the subgraph
    result = subgraph.invoke({'input_text': state['answer_eng']})

    return {'answer_hin': result['translated_text']}
parent_builder = StateGraph(ParentState)

parent_builder.add_node("answer", generate_answer)
parent_builder.add_node("translate", translate_answer)

parent_builder.add_edge(START, 'answer')
parent_builder.add_edge('answer', 'translate')
parent_builder.add_edge('translate', END)
<langgraph.graph.state.StateGraph at 0x113836150>
graph = parent_builder.compile()

graph

graph.invoke({'question': 'What is quantum physics'})
{'question': 'What is quantum physics',
 'answer_eng': 'Quantum physics, also known as quantum mechanics, is a fundamental branch of physics that studies the behavior of matter and energy at the smallest scales, typically at the level of atoms and subatomic particles. It explores phenomena that classical physics cannot adequately explain, such as the dual wave-particle nature of particles, quantization of energy levels, superposition, entanglement, and uncertainty principles.\n\nKey concepts in quantum physics include:\n\n1. **Wave-Particle Duality**: Particles, such as electrons and photons, exhibit both wave-like and particle-like properties depending on how they are observed.\n\n2. **Superposition**: A quantum system can exist in multiple states simultaneously until it is measured, at which point it "collapses" into a definite state.\n\n3. **Entanglement**: Quantum particles can become entangled, meaning the state of one particle is directly related to the state of another, regardless of the distance separating them.\n\n4. **Uncertainty Principle**: Proposed by Werner Heisenberg, this principle states that certain pairs of physical properties, like position and momentum, cannot be simultaneously measured with arbitrary precision.\n\nQuantum physics has profound implications for our understanding of the universe and has led to the development of many technologies, including semiconductors, lasers, and quantum computing.',
 'answer_hin': 'क्वांटम भौतिकी, जिसे क्वांटम मैकेनिक्स भी कहा जाता है, भौतिकी की एक मौलिक शाखा है जो पदार्थ और ऊर्जा के सबसे छोटे स्तरों पर व्यवहार का अध्ययन करती है, आमतौर पर परमाणु और उप-परमाणु कणों के स्तर पर। यह उन घटनाओं का अन्वेषण करती है जिन्हें शास्त्रीय भौतिकी पर्याप्त रूप से समझा नहीं सकती, जैसे कणों की द्वैत तरंग-कण प्रकृति, ऊर्जा स्तरों का क्वांटीकरण, सुपरपोजिशन, उलझन, और अनिश्चितता सिद्धांत।\n\nक्वांटम भौतिकी में प्रमुख अवधारणाएँ शामिल हैं:\n\n1. **तरंग-कण द्वैतता**: इलेक्ट्रॉन और फोटॉन जैसे कण, जब देखे जाते हैं, तो वे तरंग-समान और कण-समान गुणधर्म दोनों प्रदर्शित करते हैं।\n\n2. **सुपरपोजिशन**: एक क्वांटम प्रणाली एक साथ कई अवस्थाओं में हो सकती है जब तक कि वह मापी नहीं जाती, उस बिंदु पर यह एक निश्चित अवस्था में "गिर" जाती है।\n\n3. **उलझन**: क्वांटम कण उलझ सकते हैं, यानी एक कण की अवस्था सीधे तौर पर दूसरे की स्थिति से संबंधित होती है, भले ही वे कितनी भी दूरी पर हों।\n\n4. **अनिश्चितता सिद्धांत**: वर्नर हाइजेनबर्ग द्वारा प्रस्तावित, यह सिद्धांत कहता है कि भौतिक गुणों के कुछ युग्म, जैसे स्थिति और संवेग, को एक साथ मनमानी सटीकता के साथ मापा नहीं जा सकता।\n\nक्वांटम भौतिकी का हमारे ब्रह्मांड की समझ पर गहरा प्रभाव है और इसने अर्धचालक, लेजर, और क्वांटम कंप्यूटिंग जैसी कई प्रौद्योगिकियों के विकास का मार्ग प्रशस्त किया है।'}
 