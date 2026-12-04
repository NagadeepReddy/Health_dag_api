patches:
  - patch: |
      apiVersion: apps/v1
      kind: Deployment
      metadata:
        name: rt-abandoned-cart-leads-v1
      spec:
        template:
          spec:
            volumes:
              - name: tmp
                emptyDir: {}
            containers:
              - name: rt-abandoned-cart-leads-v1
                securityContext:
                  allowPrivilegeEscalation: false
                  readOnlyRootFilesystem: false
                  runAsNonRoot: true
                  runAsUser: 65532
                  capabilities:
                    drop:
                      - ALL
                volumeMounts:
                  - name: tmp
                    mountPath: /tmp
            initContainers:
              - name: download-models
                image: ienv-docker-np.oneartifactoryci.verizon.com/jarvis/seldonv2/tfy-model-downloader:0.1.18
                securityContext:
                  allowPrivilegeEscalation: false
                  readOnlyRootFilesystem: true
                  runAsNonRoot: true
                  runAsUser: 65532
                  capabilities:
                    drop:
                      - ALL
                volumeMounts:
                  - name: tmp
                    mountPath: /tmp
    target:
      kind: Deployment
      name: rt-abandoned-cart-leads-v1
      group: apps
      version: v1
