# Troubleshooting empty dashboard

[[Back]](../README.md)

## Metric mismatch

Experienced with OpenShift 4.22. The entire setup has been created using iserver, resulting with empty dashboard. It turns out that the dashboard.json [source](https://raw.githubusercontent.com/NVIDIA/dcgm-exporter/main/grafana/dcgm-exporter-dashboard.json) expects different metrics than exposed by nvidia-dcgm-exported pod.

Example from dashboard

```
      "targets": [
        {
          "expr": "avg(DCGM_FI_DEV_GPU_TEMP_CELSIUS{instance=~\"$instance\", gpu=~\"$gpu\"})",
          "interval": "",
          "legendFormat": "",
          "refId": "A"
        }
      ],
```

While the actual metrics

```
$ curl http://10.128.1.141:9400/metrics
# HELP DCGM_FI_DEV_CORRECTABLE_REMAPPED_ROWS Number of remapped rows for correctable errors
# TYPE DCGM_FI_DEV_CORRECTABLE_REMAPPED_ROWS counter
DCGM_FI_DEV_CORRECTABLE_REMAPPED_ROWS{gpu="0",UUID="GPU-a7fea0bf-9915-9aa8-4000-573a2d40af95",pci_bus_id="00000000:C1:00.0",device="nvidia0",modelName="NVIDIA A100-PCIE-40GB",hostname="teccld2576",DCGM_FI_DRIVER_VERSION="595.91.07"} 0
# HELP DCGM_FI_DEV_DEC_UTIL Decoder utilization (in %).
# TYPE DCGM_FI_DEV_DEC_UTIL gauge
DCGM_FI_DEV_DEC_UTIL{gpu="0",UUID="GPU-a7fea0bf-9915-9aa8-4000-573a2d40af95",pci_bus_id="00000000:C1:00.0",device="nvidia0",modelName="NVIDIA A100-PCIE-40GB",hostname="teccld2576",DCGM_FI_DRIVER_VERSION="595.91.07"} 0
# HELP DCGM_FI_DEV_ENC_UTIL Encoder utilization (in %).
# TYPE DCGM_FI_DEV_ENC_UTIL gauge
DCGM_FI_DEV_ENC_UTIL{gpu="0",UUID="GPU-a7fea0bf-9915-9aa8-4000-573a2d40af95",pci_bus_id="00000000:C1:00.0",device="nvidia0",modelName="NVIDIA A100-PCIE-40GB",hostname="teccld2576",DCGM_FI_DRIVER_VERSION="595.91.07"} 0
# HELP DCGM_FI_DEV_FB_FREE Framebuffer memory free (in MiB).
# TYPE DCGM_FI_DEV_FB_FREE gauge
DCGM_FI_DEV_FB_FREE{gpu="0",UUID="GPU-a7fea0bf-9915-9aa8-4000-573a2d40af95",pci_bus_id="00000000:C1:00.0",device="nvidia0",modelName="NVIDIA A100-PCIE-40GB",hostname="teccld2576",DCGM_FI_DRIVER_VERSION="595.91.07"} 40441
# HELP DCGM_FI_DEV_FB_RESERVED Framebuffer memory reserved (in MiB).
# TYPE DCGM_FI_DEV_FB_RESERVED gauge
DCGM_FI_DEV_FB_RESERVED{gpu="0",UUID="GPU-a7fea0bf-9915-9aa8-4000-573a2d40af95",pci_bus_id="00000000:C1:00.0",device="nvidia0",modelName="NVIDIA A100-PCIE-40GB",hostname="teccld2576",DCGM_FI_DRIVER_VERSION="595.91.07"} 518
# HELP DCGM_FI_DEV_FB_USED Framebuffer memory used (in MiB).
# TYPE DCGM_FI_DEV_FB_USED gauge
DCGM_FI_DEV_FB_USED{gpu="0",UUID="GPU-a7fea0bf-9915-9aa8-4000-573a2d40af95",pci_bus_id="00000000:C1:00.0",device="nvidia0",modelName="NVIDIA A100-PCIE-40GB",hostname="teccld2576",DCGM_FI_DRIVER_VERSION="595.91.07"} 0
# HELP DCGM_FI_DEV_GPU_TEMP GPU temperature (in C).
# TYPE DCGM_FI_DEV_GPU_TEMP gauge
DCGM_FI_DEV_GPU_TEMP{gpu="0",UUID="GPU-a7fea0bf-9915-9aa8-4000-573a2d40af95",pci_bus_id="00000000:C1:00.0",device="nvidia0",modelName="NVIDIA A100-PCIE-40GB",hostname="teccld2576",DCGM_FI_DRIVER_VERSION="595.91.07"} 36
# HELP DCGM_FI_DEV_GPU_UTIL GPU utilization (in %).
# TYPE DCGM_FI_DEV_GPU_UTIL gauge
DCGM_FI_DEV_GPU_UTIL{gpu="0",UUID="GPU-a7fea0bf-9915-9aa8-4000-573a2d40af95",pci_bus_id="00000000:C1:00.0",device="nvidia0",modelName="NVIDIA A100-PCIE-40GB",hostname="teccld2576",DCGM_FI_DRIVER_VERSION="595.91.07"} 0
# HELP DCGM_FI_DEV_MEMORY_TEMP Memory temperature (in C).
# TYPE DCGM_FI_DEV_MEMORY_TEMP gauge
DCGM_FI_DEV_MEMORY_TEMP{gpu="0",UUID="GPU-a7fea0bf-9915-9aa8-4000-573a2d40af95",pci_bus_id="00000000:C1:00.0",device="nvidia0",modelName="NVIDIA A100-PCIE-40GB",hostname="teccld2576",DCGM_FI_DRIVER_VERSION="595.91.07"} 34
# HELP DCGM_FI_DEV_MEM_CLOCK Memory clock frequency (in MHz).
# TYPE DCGM_FI_DEV_MEM_CLOCK gauge
DCGM_FI_DEV_MEM_CLOCK{gpu="0",UUID="GPU-a7fea0bf-9915-9aa8-4000-573a2d40af95",pci_bus_id="00000000:C1:00.0",device="nvidia0",modelName="NVIDIA A100-PCIE-40GB",hostname="teccld2576",DCGM_FI_DRIVER_VERSION="595.91.07"} 1215
# HELP DCGM_FI_DEV_MEM_COPY_UTIL Memory utilization (in %).
# TYPE DCGM_FI_DEV_MEM_COPY_UTIL gauge
DCGM_FI_DEV_MEM_COPY_UTIL{gpu="0",UUID="GPU-a7fea0bf-9915-9aa8-4000-573a2d40af95",pci_bus_id="00000000:C1:00.0",device="nvidia0",modelName="NVIDIA A100-PCIE-40GB",hostname="teccld2576",DCGM_FI_DRIVER_VERSION="595.91.07"} 0
# HELP DCGM_FI_DEV_PCIE_REPLAY_COUNTER Total number of PCIe retries.
# TYPE DCGM_FI_DEV_PCIE_REPLAY_COUNTER counter
DCGM_FI_DEV_PCIE_REPLAY_COUNTER{gpu="0",UUID="GPU-a7fea0bf-9915-9aa8-4000-573a2d40af95",pci_bus_id="00000000:C1:00.0",device="nvidia0",modelName="NVIDIA A100-PCIE-40GB",hostname="teccld2576",DCGM_FI_DRIVER_VERSION="595.91.07"} 0
# HELP DCGM_FI_DEV_POWER_USAGE Power draw (in W).
# TYPE DCGM_FI_DEV_POWER_USAGE gauge
DCGM_FI_DEV_POWER_USAGE{gpu="0",UUID="GPU-a7fea0bf-9915-9aa8-4000-573a2d40af95",pci_bus_id="00000000:C1:00.0",device="nvidia0",modelName="NVIDIA A100-PCIE-40GB",hostname="teccld2576",DCGM_FI_DRIVER_VERSION="595.91.07"} 90.709
# HELP DCGM_FI_DEV_ROW_REMAP_FAILURE Whether remapping of rows has failed
# TYPE DCGM_FI_DEV_ROW_REMAP_FAILURE gauge
DCGM_FI_DEV_ROW_REMAP_FAILURE{gpu="0",UUID="GPU-a7fea0bf-9915-9aa8-4000-573a2d40af95",pci_bus_id="00000000:C1:00.0",device="nvidia0",modelName="NVIDIA A100-PCIE-40GB",hostname="teccld2576",DCGM_FI_DRIVER_VERSION="595.91.07"} 0
# HELP DCGM_FI_DEV_SM_CLOCK SM clock frequency (in MHz).
# TYPE DCGM_FI_DEV_SM_CLOCK gauge
DCGM_FI_DEV_SM_CLOCK{gpu="0",UUID="GPU-a7fea0bf-9915-9aa8-4000-573a2d40af95",pci_bus_id="00000000:C1:00.0",device="nvidia0",modelName="NVIDIA A100-PCIE-40GB",hostname="teccld2576",DCGM_FI_DRIVER_VERSION="595.91.07"} 1410
# HELP DCGM_FI_DEV_TOTAL_ENERGY_CONSUMPTION Total energy consumption since the driver was last reloaded (in mJ).
# TYPE DCGM_FI_DEV_TOTAL_ENERGY_CONSUMPTION counter
DCGM_FI_DEV_TOTAL_ENERGY_CONSUMPTION{gpu="0",UUID="GPU-a7fea0bf-9915-9aa8-4000-573a2d40af95",pci_bus_id="00000000:C1:00.0",device="nvidia0",modelName="NVIDIA A100-PCIE-40GB",hostname="teccld2576",DCGM_FI_DRIVER_VERSION="595.91.07"} 1.8143763e+07
# HELP DCGM_FI_DEV_UNCORRECTABLE_REMAPPED_ROWS Number of remapped rows for uncorrectable errors
# TYPE DCGM_FI_DEV_UNCORRECTABLE_REMAPPED_ROWS counter
DCGM_FI_DEV_UNCORRECTABLE_REMAPPED_ROWS{gpu="0",UUID="GPU-a7fea0bf-9915-9aa8-4000-573a2d40af95",pci_bus_id="00000000:C1:00.0",device="nvidia0",modelName="NVIDIA A100-PCIE-40GB",hostname="teccld2576",DCGM_FI_DRIVER_VERSION="595.91.07"} 0
# HELP DCGM_FI_DEV_VGPU_LICENSE_STATUS vGPU License status
# TYPE DCGM_FI_DEV_VGPU_LICENSE_STATUS gauge
DCGM_FI_DEV_VGPU_LICENSE_STATUS{gpu="0",UUID="GPU-a7fea0bf-9915-9aa8-4000-573a2d40af95",pci_bus_id="00000000:C1:00.0",device="nvidia0",modelName="NVIDIA A100-PCIE-40GB",hostname="teccld2576",DCGM_FI_DRIVER_VERSION="595.91.07"} 0
# HELP DCGM_FI_PROF_DRAM_ACTIVE Ratio of cycles the device memory interface is active sending or receiving data.
# TYPE DCGM_FI_PROF_DRAM_ACTIVE gauge
DCGM_FI_PROF_DRAM_ACTIVE{gpu="0",UUID="GPU-a7fea0bf-9915-9aa8-4000-573a2d40af95",pci_bus_id="00000000:C1:00.0",device="nvidia0",modelName="NVIDIA A100-PCIE-40GB",hostname="teccld2576",DCGM_FI_DRIVER_VERSION="595.91.07"} 0
# HELP DCGM_FI_PROF_GR_ENGINE_ACTIVE Ratio of time the graphics engine is active.
# TYPE DCGM_FI_PROF_GR_ENGINE_ACTIVE gauge
DCGM_FI_PROF_GR_ENGINE_ACTIVE{gpu="0",UUID="GPU-a7fea0bf-9915-9aa8-4000-573a2d40af95",pci_bus_id="00000000:C1:00.0",device="nvidia0",modelName="NVIDIA A100-PCIE-40GB",hostname="teccld2576",DCGM_FI_DRIVER_VERSION="595.91.07"} 0
# HELP DCGM_FI_PROF_PCIE_RX_BYTES The rate of data received over the PCIe bus - including both protocol headers and data payloads - in bytes per second.
# TYPE DCGM_FI_PROF_PCIE_RX_BYTES gauge
DCGM_FI_PROF_PCIE_RX_BYTES{gpu="0",UUID="GPU-a7fea0bf-9915-9aa8-4000-573a2d40af95",pci_bus_id="00000000:C1:00.0",device="nvidia0",modelName="NVIDIA A100-PCIE-40GB",hostname="teccld2576",DCGM_FI_DRIVER_VERSION="595.91.07"} 151702
# HELP DCGM_FI_PROF_PCIE_TX_BYTES The rate of data transmitted over the PCIe bus - including both protocol headers and data payloads - in bytes per second.
# TYPE DCGM_FI_PROF_PCIE_TX_BYTES gauge
DCGM_FI_PROF_PCIE_TX_BYTES{gpu="0",UUID="GPU-a7fea0bf-9915-9aa8-4000-573a2d40af95",pci_bus_id="00000000:C1:00.0",device="nvidia0",modelName="NVIDIA A100-PCIE-40GB",hostname="teccld2576",DCGM_FI_DRIVER_VERSION="595.91.07"} 477173
# HELP DCGM_FI_PROF_PIPE_TENSOR_ACTIVE Ratio of cycles the tensor (HMMA) pipe is active.
# TYPE DCGM_FI_PROF_PIPE_TENSOR_ACTIVE gauge
DCGM_FI_PROF_PIPE_TENSOR_ACTIVE{gpu="0",UUID="GPU-a7fea0bf-9915-9aa8-4000-573a2d40af95",pci_bus_id="00000000:C1:00.0",device="nvidia0",modelName="NVIDIA A100-PCIE-40GB",hostname="teccld2576",DCGM_FI_DRIVER_VERSION="595.91.07"} 0
```

So for example dashboard expects DCGM_FI_DEV_GPU_TEMP_CELSIUS while DCGM_FI_DEV_GPU_TEMP metric exists. The way to fix the problem is `PrometheusRule` e.g.,

```yaml
apiVersion: monitoring.coreos.com/v1
kind: PrometheusRule
metadata:
  name: nvidia-dcgm-dashboard-bridge
  namespace: nvidia-gpu-operator
  labels:
    role: alert-rules
spec:
  groups:
  - name: nvidia-dashboard-mapping
    rules:
    - record: DCGM_FI_DEV_GPU_TEMP_CELSIUS
      expr: label_replace(DCGM_FI_DEV_GPU_TEMP, "instance", "$1", "hostname", "(.*)")
    - record: DCGM_FI_DEV_BOARD_POWER_WATTS
      expr: label_replace(DCGM_FI_DEV_POWER_USAGE, "instance", "$1", "hostname", "(.*)")
    - record: DCGM_FI_DEV_SM_CLOCK_HERTZ
      expr: label_replace(DCGM_FI_DEV_SM_CLOCK, "instance", "$1", "hostname", "(.*)")
    - record: DCGM_FI_DEV_GPU_UTIL_RATIO
      expr: label_replace(DCGM_FI_DEV_GPU_UTIL, "instance", "$1", "hostname", "(.*)")
    - record: DCGM_FI_DEV_FB_USED_BYTES
      expr: label_replace(DCGM_FI_DEV_FB_USED, "instance", "$1", "hostname", "(.*)")
    - record: DCGM_FI_PROF_TENSOR_UTIL_RATIO
      expr: label_replace(DCGM_FI_PROF_PIPE_TENSOR_ACTIVE, "instance", "$1", "hostname", "(.*)")
```

[[Back]](../README.md)