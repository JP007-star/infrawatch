from kubernetes import client, config

def get_unhealthy_pods():
    config.load_kube_config()

    v1 = client.CoreV1Api()
    pods = v1.list_pod_for_all_namespaces()

    bad_pods = []

    for pod in pods.items:
        status = pod.status.phase
        if status != "Running":
            bad_pods.append(pod.metadata.name)

    return bad_pods
