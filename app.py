import streamlit as st
from api_calling import * 
from PIL import Image

st.title("Note Summerizer")
st.markdown("Upload upto 3 image to generate a summary of the notes in the image")



with st.sidebar:
    st.header("Upload your notes")


    images = st.file_uploader("Upload your notes", type=["jpg", "jpeg", "png"], accept_multiple_files=True)

    if images :
        if len(images) > 3:
            st.warning("Please upload a maximum of 3 images.")
        
        else :
            st. subheader("Uploaded Images")

            col =st.columns(len(images))
            for i, image in enumerate(images):
                with col[i]:
                    st.image(image)


    
    selected_option = st.selectbox("Enter the difficulty of the quiz",("Easy", "Medium", "Hard"),index=None)


    
    press = st.button("Generate",type="primary")


if press:

    if not images:
        st.error("You must upload 1 image")
    if not selected_option:
        st.error("you must select difficulty")

    if images and selected_option:
        
        with st.container(border=True):
            st.subheader("Your summary")
            with st.spinner("Ai is writing notes for you "):

                notes = note_generator(images)
                st.markdown(notes)
            
        with st.container(border=True):
            st.subheader("Audio transcript")
            with st.spinner("converting to audio"):

                notes = notes.replace("#","")
                notes = notes.replace("*","")
                notes = notes.replace("-","")
                notes = notes.replace("_","")

                st.audio(audio(notes))
                
            
        
        with st.container(border=True):
            st.subheader(f"Quiz {selected_option} Difficulty")
            with st.spinner("Quiz generator"):
                st.markdown(quiz_gen(images,selected_option))
                
                            










