import streamlit as st
import pickle
import numpy as np

# Load the pre-trained models
# Make sure the 'models' directory and the pickle files are in the same directory as this app.py file.
try:
    ridge_model = pickle.load(open('models/ridge.pkl', 'rb'))
    standard_scaler = pickle.load(open('models/scaler.pkl', 'rb'))
except FileNotFoundError:
    st.error("Model files not found. Please make sure 'models/ridge.pkl' and 'models/scaler.pkl' exist.")
    st.stop()
except Exception as e:
    st.error(f"An error occurred while loading the model files: {e}")
    st.stop()


def predict_fwi(input_data):
    """
    This function takes the user input, scales it, and returns the FWI prediction.
    """
    # Reshape and scale the input data
    input_data_reshaped = np.array(input_data).reshape(1, -1)
    scaled_input = standard_scaler.transform(input_data_reshaped)

    # Make a prediction
    prediction = ridge_model.predict(scaled_input)
    return prediction[0]


def main():
    """
    Main function to run the Streamlit app.
    """
    # Custom CSS for styling the app
    st.markdown("""
    <style>
    .main {
        background-color: #2E333A;
        color: white;
    }
    .stApp {
        background-color: #2E333A;
    }
    h1 {
        color: #FFA500; /* Orange color for the title */
        text-align: center;
    }
    .stButton>button {
        color: white;
        background-color: #4CAF50; /* Green */
        border-radius: 8px;
        padding: 10px 24px;
        border: none;
        font-size: 16px;
        display: block;
        margin: 0 auto;
    }
    .stTextInput>div>div>input, .stNumberInput>div>div>input {
        background-color: #3B4048;
        color: white;
        border-radius: 5px;
    }
    .prediction-text {
        font-size: 22px;
        font-weight: bold;
        text-align: center;
        margin-top: 20px;
    }
    </style>
    """, unsafe_allow_html=True)

    # App layout
    st.markdown("<h1 style='text-align: center;'>🔥 FWI Prediction 🔥</h1>", unsafe_allow_html=True)

    # Use columns to center the input form
    col1, col2, col3 = st.columns([1, 2, 1])

    with col2:
        temperature = st.number_input('Temperature', min_value=-20.0, max_value=60.0, value=None, step=0.1, format="%.1f", placeholder="Enter value...")
        rh = st.number_input('Relative Humidity (RH)', min_value=0.0, max_value=100.0, value=None, step=0.1, format="%.1f", placeholder="Enter value...")
        ws = st.number_input('Wind Speed (Ws)', min_value=0.0, max_value=100.0, value=None, step=0.1, format="%.1f", placeholder="Enter value...")
        rain = st.number_input('Rainfall', min_value=0.0, max_value=50.0, value=None, step=0.1, format="%.1f", placeholder="Enter value...")
        ffmc = st.number_input('FFMC', min_value=0.0, max_value=100.0, value=None, step=0.1, format="%.1f", placeholder="Enter value...")
        dmc = st.number_input('DMC', min_value=0.0, max_value=300.0, value=None, step=0.1, format="%.1f", placeholder="Enter value...")
        isi = st.number_input('ISI', min_value=0.0, max_value=60.0, value=None, step=0.1, format="%.1f", placeholder="Enter value...")
        fire_class = st.selectbox('Fire Class', (0, 1), index=None, placeholder="Select Fire Class")
        region = st.selectbox('Region', (1, 2), index=None, placeholder="Select Region")

        # Prediction button
        if st.button('Predict'):
            # The order of features must match the order your model was trained on.
            # Assuming the order is: Temperature, RH, Ws, Rain, FFMC, DMC, ISI, Classes, Region
            input_features = [temperature, rh, ws, rain, ffmc, dmc, isi, fire_class, region]

            result = predict_fwi(input_features)

            st.markdown(f"<p class='prediction-text'>🔥 The FWI prediction is: {result:.2f} 🔥</p>", unsafe_allow_html=True)


if __name__ == '__main__':
    main()