# Flower Detection & Counting

**Streamlit · Hosted YOLOv8 · Pillow**

[← Portfolio overview](../README.md)

## Original work
A Streamlit interface for image upload, hosted flower detection and bounding-box counting through Roboflow.

## Portfolio edition
An AI-assisted offline annotation module converts center-format detections into image coordinates, validates predictions and filters confidence before producing counts and overlays.

## Recorded evidence
12 offline tests passed. The example uses four fictional detection records; three pass the configured confidence threshold.

![Actual output of the synthetic annotation fixture](../assets/flower-demo.png)

This image is the output of the offline annotation module on a generated fixture, not a trained model prediction or a segmentation benchmark. Live inference requires service credentials.

## Relevance
AI service integration, visual output processing and validation. No original images, secrets or model weights are published; source remains private.

[← Back to portfolio](../README.md)
