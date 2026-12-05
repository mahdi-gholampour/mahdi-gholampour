# Real-Time Facial Expression Recognition

**OpenCV · Vision Transformer · Temporal processing**

[← Portfolio overview](../README.md)

## Problem
Reduce unstable label changes in a local video-based visual-expression classification workflow.

## Reading a video prediction
A displayed frame can carry forward an earlier prediction. The check below asks whether each label switch follows fresh classifier output.

## Engineering work
An undergraduate capstone combining face detection, local preprocessing, pretrained classifier inference, per-face tracking and temporal smoothing. The recovered implementation separates fresh inference events from carried-forward observations.

## Recorded evidence
12 offline tests passed. A documented local run on one video recorded 214 observations for one track, including 25 fresh inference events. The temporal validator recorded zero unconfirmed changes or changes without fresh inference. This is a functional and temporal check, not classification accuracy or a generalization benchmark.

## Responsible use
Visible-expression predictions do not reliably establish internal emotions. The project is for consensual research demonstration, not personnel assessment, surveillance or safety decisions. The [public research source](https://github.com/mahdi-gholampour/Facial-Expression-Recognition-Source) includes local inference, temporal stabilization and the evaluator. Weights and identifiable media are excluded. The real-video validation figures remain owner-reported.

[← Back to portfolio](../README.md)
