# VTU SGPA Calculator API - CI/CD + Ansible + Kubernetes

Flask REST API: `GET /`, `GET /health`, `GET /grades`, `POST /sgpa`.
Pipeline: Git -> Jenkins (test + package, versioned) -> Ansible (systemd service) -> Docker -> Kubernetes (3 replicas, probes, ConfigMap, rollback).

## Usage
POST /sgpa with a subjects list of name, credits and grade.

## Usage
POST /sgpa with a JSON list of subjects (name, credits, grade) returns the SGPA.

CI trigger test.

CI trigger test.
demo change
