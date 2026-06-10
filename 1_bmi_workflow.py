from langgraph.graph import StateGraph,START,END
from typing import TypedDict

# Create a state
class bmistate(TypedDict):
  width:float
  height:float
  bmi:float
  category:str

def bmi_cal(state:bmistate)->bmistate:
  w=state['width']
  h=state['height']
  bmi=w/(h**2)

  state['bmi']=round(bmi,2)
  return state


def label_bmi(state: bmistate) -> bmistate:

    bmi = state['bmi']

    if bmi < 18.5:
        state["category"] = "Underweight"
    elif 18.5 <= bmi < 25:
        state["category"] = "Normal"
    elif 25 <= bmi < 30:
        state["category"] = "Overweight"
    else:
        state["category"] = "Obese"

    return state

# Define a graph
graph=StateGraph(bmistate)

#add node in graph
graph.add_node('bmi_cal',bmi_cal)
graph.add_node('label_bmi',label_bmi)
#add edge in graph
graph.add_edge(START,'bmi_cal')
graph.add_edge('bmi_cal','label_bmi')
graph.add_edge('label_bmi',END)

# compile the graph
workflow=graph.compile()
# excuting the graph
finial_state=workflow.invoke({'width':80,'height':1.73})
print(finial_state)

