\# DevOps LR3 MLOps Pipeline



This project demonstrates a simple MLOps pipeline using Kubeflow Pipelines in a local Kubernetes cluster based on Minikube.



\## Tools



\- Docker Desktop

\- Minikube

\- Kubernetes

\- kubectl

\- Kubeflow Pipelines

\- Python

\- KFP SDK



\## Pipeline description



The pipeline is based on the Iris dataset and contains two components:



1\. `train-model` — loads the Iris dataset, trains a Random Forest Classifier and calculates model accuracy.

2\. `print-result` — receives the accuracy value and prints the final result.



\## Files



\- `pipeline.py` — Python source code for the Kubeflow pipeline.

\- `iris\_pipeline.yaml` — compiled pipeline specification uploaded to Kubeflow Pipelines UI.



\## Run result



The pipeline was successfully executed in Kubeflow Pipelines.  

Workflow status: `Succeeded`.



Model accuracy: `1.0`.

