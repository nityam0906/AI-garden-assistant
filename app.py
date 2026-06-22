import streamlit as st

st.title("🌱 AI Garden Assistant")

plant = st.text_input("Plant Name")
problem = st.text_area("Describe the plant problem")

if st.button("Analyze"):
    st.success("Analysis Complete")
    st.write("Plant:", plant)
    st.write("Problem:", problem)

    st.write("### Recommendations")
    st.write("- Ensure proper watering")
    st.write("- Check sunlight requirements")
    st.write("- Use organic compost regularly")
