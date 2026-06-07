# Kubernetes Deployment for TeamPulse App

This directory contains Kubernetes manifests for deploying the Flask-based TeamPulse application.

## Files

- **deployment.yaml** - Deployment manifest with 3 replicas
- **service.yaml** - LoadBalancer service to expose the app
- **configmap.yaml** - Configuration settings for the Flask app

## Prerequisites

1. A Kubernetes cluster (local or cloud-based)
2. The Docker image built and available: `teampulse-app:latest`
3. `kubectl` CLI installed and configured

## Building the Docker Image

Before deploying, build the Docker image:

```bash
docker build -t teampulse-app:latest .
```

If using a container registry (Docker Hub, ECR, GCR, etc.), tag and push:

```bash
docker tag teampulse-app:latest <registry>/teampulse-app:latest
docker push <registry>/teampulse-app:latest
```

Then update the `image` field in `deployment.yaml` to match your registry.

## Deployment Steps

1. **Apply the configuration:**
   ```bash
   kubectl apply -f k8s/configmap.yaml
   ```

2. **Deploy the application:**
   ```bash
   kubectl apply -f k8s/deployment.yaml
   ```

3. **Create the service:**
   ```bash
   kubectl apply -f k8s/service.yaml
   ```

Or deploy all at once:
```bash
kubectl apply -f k8s/
```

## Verification

Check deployment status:
```bash
kubectl get deployments
kubectl get pods
kubectl get svc
```

View pod logs:
```bash
kubectl logs -l app=teampulse-app --all-containers=true
```

## Accessing the Application

Get the external IP/hostname of the LoadBalancer service:
```bash
kubectl get svc teampulse-app-service
```

The app will be accessible at `http://<EXTERNAL-IP>`

## Scaling

To change the number of replicas:
```bash
kubectl scale deployment teampulse-app --replicas=5
```

Or edit the deployment:
```bash
kubectl edit deployment teampulse-app
```

## Cleanup

Remove all resources:
```bash
kubectl delete -f k8s/
```

## Notes

- The deployment uses 3 replicas by default
- Resource requests: 100m CPU, 128Mi memory
- Resource limits: 500m CPU, 256Mi memory
- Includes liveness and readiness probes for health checks
- Uses LoadBalancer service type (change to `ClusterIP` or `NodePort` as needed)
