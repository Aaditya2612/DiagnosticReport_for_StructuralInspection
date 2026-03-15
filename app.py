import streamlit as st

from pdf_reader import extract_text
from thermal_image_extractor import extract_images_from_pdf
from thermal_analyzer import analyze_thermal_image
from ai_report import generate_report


st.title("AI Thermal Diagnostic System")

st.write("Upload inspection and thermal reports to generate a DDR.")

inspection_pdf = st.file_uploader("Upload Inspection Report", type=["pdf"])

thermal_pdf = st.file_uploader("Upload Thermal Report", type=["pdf"])


if st.button("Generate Diagnostic Report"):

    if inspection_pdf and thermal_pdf:

        st.write("Reading inspection report...")

        inspection_text = extract_text(inspection_pdf)

        with open("thermal.pdf", "wb") as f:
            f.write(thermal_pdf.read())

        st.write("Extracting thermal images...")

        images = extract_images_from_pdf("thermal.pdf")

        observations = []

        for img in images:

            obs = analyze_thermal_image(img)

            observations.append(obs)

        thermal_summary = "\n".join(observations)

        st.write("Generating AI diagnostic report...")

        report = generate_report(inspection_text, thermal_summary)

        st.subheader("Detailed Diagnostic Report")

        st.write(report)

        st.download_button(
            "Download Report",
            report,
            file_name="DDR_report.txt"
        )

    else:

        st.warning("Please upload both reports.")
