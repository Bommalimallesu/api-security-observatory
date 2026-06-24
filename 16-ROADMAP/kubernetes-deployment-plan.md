# Kubernetes Deployment Plan

## Purpose

The current API Security Observatory runs in a local Docker Compose environment.

This document explains how the project could be migrated to Kubernetes in the future for improved scalability, service management, and production-style deployment.

---

# Current State

Current deployment:

```text
Docker Compose
```

Current services:

```text
observatory-api
observatory-kong
observatory-grafana
observatory-loki
observatory-prometheus
observatory-promtail
```

Current environment:

```text
Local Docker-Based Lab
```

---

# Why Kubernetes?

Kubernetes would help improve:

* Scalability
* Service discovery
* Container orchestration
* Health checks
* Rolling updates
* Secrets management
* Production-style deployment

---

# Proposed Kubernetes Components

## API Service

Current:

```text
Flask API container
```

Future Kubernetes resources:

```text
Deployment
Service
```

Purpose:

* Run the protected API
* Expose the API internally to Kong

---

## Kong Gateway

Current:

```text
Kong container in Docker Compose
```

Future Kubernetes resources:

```text
Kong Deployment
Kong Service
Ingress Controller
ConfigMap
```

Purpose:

* API routing
* Authentication enforcement
* Rate limiting
* Request blocking
* Security policy enforcement

---

## Grafana

Current:

```text
Grafana container
```

Future Kubernetes resources:

```text
Grafana Deployment
Grafana Service
PersistentVolumeClaim
```

Purpose:

* SOC dashboard visualization
* Alerting
* Monitoring UI

---

## Loki

Current:

```text
Loki container
```

Future Kubernetes resources:

```text
Loki Deployment
Loki Service
PersistentVolumeClaim
```

Purpose:

* Centralized log storage
* Security event retention

---

## Promtail

Current:

```text
Promtail container
```

Future Kubernetes resource:

```text
DaemonSet
```

Purpose:

* Collect logs from Kubernetes nodes and pods
* Forward logs to Loki

---

## Prometheus

Current:

```text
Prometheus container
```

Future Kubernetes resources:

```text
Prometheus Deployment
Prometheus Service
PersistentVolumeClaim
```

Purpose:

* Metrics collection
* Platform monitoring

---

# Proposed Namespace

All resources should run inside a dedicated namespace:

```text
api-security-observatory
```

Purpose:

* Logical isolation
* Easier management
* Cleaner security boundaries

---

# Kubernetes Migration Steps

## Step 1: Create Namespace

```text
kubectl create namespace api-security-observatory
```

---

## Step 2: Create ConfigMaps

ConfigMaps would store non-secret configuration such as:

* Kong declarative configuration
* Prometheus scrape configuration
* Loki configuration
* Promtail configuration
* Grafana provisioning files

---

## Step 3: Create Secrets

Secrets would store sensitive values such as:

* SMTP password
* API credentials
* Admin passwords
* Future JWT signing secrets

---

## Step 4: Deploy API

Deploy the Flask API as a Kubernetes Deployment.

Expose it internally using a ClusterIP Service.

---

## Step 5: Deploy Kong Gateway

Deploy Kong as the gateway layer.

Configure routes, authentication, rate limiting, and blocking policies through ConfigMaps or Kong Ingress resources.

---

## Step 6: Deploy Observability Stack

Deploy:

* Loki
* Promtail
* Prometheus
* Grafana

Promtail should be deployed as a DaemonSet to collect container logs from all nodes.

---

## Step 7: Configure Dashboards and Alerts

Grafana dashboards and alerting rules should be provisioned automatically using ConfigMaps.

---

## Step 8: Validate Security Controls

Run the same validation tests used in the Docker Compose lab:

* API health check
* API key authentication test
* Rate limiting test
* SQL Injection blocking test
* XSS blocking test
* Path Traversal blocking test
* ZAP scan

---

# Benefits of Kubernetes Deployment

Kubernetes would provide:

* Better scalability
* Better service discovery
* Automated restarts
* Health checks
* Centralized secrets
* More realistic production architecture
* Easier future cloud deployment

---

# Not Implemented Yet

This Kubernetes deployment is a future enhancement.

The current project has been implemented and validated using Docker Compose only.

No Kubernetes manifests have been fully implemented in the current version.

---

# Summary

Migrating the API Security Observatory to Kubernetes would make the project more production-oriented and closer to real enterprise platform security environments.

This enhancement would be useful for future DevSecOps, cloud security, and platform security improvements.

