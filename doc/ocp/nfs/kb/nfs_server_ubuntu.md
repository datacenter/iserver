# Setup NFS server on Ubuntu

[[Back]](../README.md)

## Install 

Install nfs server

```
$ sudo apt install nfs-kernerl-server -y
```

Prepare share filesystem

```
$ sudo mkdir -p /mnt/my_shares
$ sudo chown nobody:nogroup /mnt/my_shares
$ sudo chmod -R 777 /mnt/my_shares
```

Control access in `/etc/exports`

```
/mnt/my_shares  10.0.0.0/8(rw,sync,no_subtree_check,no_root_squash)
```

Apply changes with `sudo exportfs -a`

Restart server `sudo systemctl restart nfs-kernel-server`

Create test file

```
$ touch /mnt/my_shares/testfile
```

```
$ ls /mnt/my_shares/
testfile
```

## Test

from another host

```
# showmount -e 10.10.10.10
Export list for 10.10.10.10:
/mnt/my_shares 10.0.0.0/8

# mkdir -p /mnt/nfs_share
# mount 10.10.10.10:/mnt/my_shares /mnt/nfs_share
# ls /mnt/nfs_share
testfile

# umount /mnt/nfs_share/
```

[[Back]](../README.md)