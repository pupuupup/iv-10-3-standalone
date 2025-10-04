import streamlit as st
import pandas as pd
from io import BytesIO

st.title("📄 Fixed-Width TXT → CSV Converter")

st.write("""
This tool converts a fixed-width text file (like **IVALLQTY.txt**) into a CSV file.
Upload your `.txt` file below, and the app will automatically parse and let you download the result.
""")

uploaded_file = st.file_uploader("Upload .txt file", type=["txt"])

if uploaded_file is not None:
    try:
        # Read file with fixed column widths
        colspecs = [(0, 22), (23, 55), (80, 116)]  # same as your script
        df = pd.read_fwf(uploaded_file, colspecs=colspecs, encoding="ISO-8859-1")

        st.success("✅ File successfully parsed!")
        st.dataframe(df.head(20))

        # Convert to CSV for download
        csv_buffer = BytesIO()
        df.to_csv(csv_buffer, index=False)
        csv_buffer.seek(0)

        st.download_button(
            label="⬇️ Download CSV",
            data=csv_buffer,
            file_name="final.csv",
            mime="text/csv"
        )

    except Exception as e:
        st.error(f"❌ Error: {e}")
else:
    st.info("Please upload a .txt file to start.")

