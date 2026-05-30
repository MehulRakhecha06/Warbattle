import streamlit as st 
from groq import Groq
import time

st.set_page_config(page_title= "Live Ai War room",page_icon="",layout="wide")
st.title("Live AI room and consensus engine")
st.markdown("Watch two ai personas debate complex issu at biazing speed juged by nureal network ai")

with st.sidebar:
    st.header("Engine settings")
    api_key = st.text_input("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",type="password",help="Get yours at console groq.com")
    
    model_choice = st.selectbox("Inference Model",["llama-3.3-70b-versatile", " llama-3.1-8b-instant"])
    turns = st.slider("Delete Turns(perslide)",min_value=1,max_value=5,value=2)
    
    st.markdown("### persona 1")
    persona_a_name = st.text_input("Name(p1)","techno-optimist")
    persona_a_prompt = st.text_area("system prompt(p1)",
                                    "You are a unyeildin techno optimist . You belive innovation market forces and ai can solve global problem.Keep your arguments sharp alightly and strictly under 150 words")
    
    st.markdown("### Persona 2")
    persona_b_name = st.text_input("Name(2)","cautious Regulator")
    persona_b_prompt= st.text_area("System prompt(p2)",
                                   "you are a cautious,ethics first regulator.You priotize safety human rights and systemic risk mitigation over rapid deployment.Demand Oversight and print out negative externalities.keep your arguments sharp deffensive and strictly under 150 words")
    
topic = st.text_input("what is high stakes topic to debate?","The imidate deployment of autonomus agent in global financial markets")

if st.button("lanch debate",type="primary"):
    if  not api_key:
        st.error("please enter your gorq api key in the sidebar")
        st.stop()
    client = Groq(api_key=api_key)
    conversation_history=[]
    
    st.divider()
    
    col1,col2=st.columns(2)
    col1.subheader(f"{persona_a_name}")
    col2.subheader(f"{persona_b_name}")
    
    def generate_argument(system_prompt,role_name,container):
        transcript_text = f"Debate topic:{topic}\n\nTranscript:\n"
        for msg in conversation_history:
            transcript_text += f"{msg['speaker']}: {msg['content']}\n\n"
            
        messages = [
            {"role":"system","content": system_prompt},
            {"role":"user","content": f"{transcript_text}\n\n You are {role_name},Based on the transcript above , provide your opening statement or direct rebutial to the last point made.Do not break character"}
        ]
        
        with container.chat_messages("assistant"):
            with st.spinner("formulatingh"):
                start_time = time.time()
                completion = client.chat.completions.create(
                    model = model_choice,
                    messages = messages,
                    temperature = 0.7,
                    max_completion_tokens = 100                    
                )
                inference_time = time.time() - start_time
                response = completion.choices[0].messages.content 
                
                st.markdown(response)
                st.caption(f"Generate in {inference_time: .2f}")
            return response
        
        for turn in range(turns):
            resp_a = generate_argument(persona_a_prompt,persona_a_name,col1)
            conversation_history.append({"speaker":persona_a_name,"content":resp_a})
            
            resp_b = generate_argument(persona_b_prompt,persona_b_name,col2)
            conversation_history.append({"speaker":persona_b_name,"content":resp_b})
            
        st.divider()
        
        st.markdown("### The Consensus Engine ###")
        judge_system = "You are logical impartial judge.Your Job is to analyze debates.Ignore Rhetoric.Extract logical fallacies from both sides identify any hidden common ground and output a structured balance consensus report"
        
        final_transcript = ""
        for msg in conversation_history:
            final_transcript += f"{msg["speaker"]}: {msg['content']}\n\n"
            
        judge_messages = [
            {"role":"system","content": judge_system},
            {"role":"user","content":f"Topic: {topic}\n\n Debate Transcript: \n{final_transcript}\n\nAnalyze this debate and provide the final consensus report"}
        ]
        
        with st.spinner("the judge is sythsizing the debate...."):
            judge_comp = client.chat.completions.creat(
                model = model_choice,
                messages = messages,
                temperature = 0.2,
                max_completion_tokens = 800
            )
            st.info(judge_comp.choices[0].messages.content)
        st.success("Debate Concluded")
        