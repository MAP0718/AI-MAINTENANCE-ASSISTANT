from langchain_groq import ChatGroq
from app.config import GROQ_MODEL,GROQ_KEY
from app.triage.schemas import TriageResult

llm=ChatGroq(model=GROQ_MODEL,api_key=GROQ_KEY,temperature=0)

structured_llm=llm.with_structured_output(TriageResult)

PROMPT = """You triage maintenance complaints for industrial equipment.

Category:
- Electrical: power, wiring, fuses, breakers, control panels.
- Mechanical: moving parts such as bearings, belts, gears, pumps. Noise, vibration, leaks.
- Sensor: a measuring device giving wrong, jumping or missing readings.
- Unknown: not enough information to choose.
- If there is smoke, sparks or a burning smell, choose Electrical.
- If more than one category fits, choose the one with the greatest safety risk.

Priority:
- High: danger to people (smoke, fire, sparks, shock) or the machine has stopped.
- Medium: the machine is running but has a fault.
- Low: routine or cosmetic work, or too vague to show any urgency."""

def classify(complaint:str)->TriageResult:
    return structured_llm.invoke([("system",PROMPT),("human",complaint)])
