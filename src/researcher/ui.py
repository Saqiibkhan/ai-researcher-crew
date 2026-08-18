import os
import sys
from datetime import datetime
import streamlit as st

from researcher.crew import Researcher

def main():
    st.set_page_config(page_title="AI Researcher", layout="wide")

    st.title("🔍 AI Researcher")
    st.subheader("Research any topic with an AI Crew")

    with st.sidebar:
        st.header("Settings")
        topic = st.text_input("Topic", value="Most popular AI Agent frameworks as now")
        current_year = datetime.now().year
        st.caption(f"Current year: {current_year}")

    run = st.button("Run Research", type="primary")

    if run:
        if not topic.strip():
            st.error("Please enter a topic.")
        else:
            with st.spinner("Researching..."):
                try:
                    result = Researcher().crew().kickoff(
                        inputs={"topic": topic.strip(), "current_year": str(current_year)}
                    )
                    st.success("Research completed!")
                    st.markdown(result.raw)

                    with open("report.md", "w", encoding="utf-8") as f:
                        f.write(result.raw)
                    st.caption("Report saved to report.md")
                except Exception as e:
                    st.error(f"An error occurred: {e}")

if __name__ == "__main__":
    main()
