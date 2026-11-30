# Hot plug/unplug in Alpine Linux

[[Back]](./README.md)

Even if interface mac address is the same, after plug, interface remains in down and ip-unconfigured state. The way to resolve it

Example

```yaml
        - name: cloudinitdisk
          cloudInitNoCloud:
            userData: |
              #cloud-config
              password: ...
              chpasswd: { expire: False }
              manage_etc_hosts: true
              write_files:
                - path: /etc/udev/rules.d/99-net-hotplug.rules
                  permissions: '0644'
                  owner: root:root
                  content: |
                    ACTION=="add", SUBSYSTEM=="net", KERNEL=="eth*", RUN+="/sbin/ifup -f $name"
              runcmd:
                - udevadm control --reload-rules
            networkData: |
              version: 2
              ethernets:
                eth0:
                  dhcp4: true
                eth1:
                  addresses: [ 64.64.64.152/24 ]
```

[[Back]](./README.md)