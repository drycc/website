+++
title = "Drycc Workflow v1.7.5"
description = "New Drycc Workflow Release v1.7.5"
date = 2024-02-27
+++

These release notes for Drycc Workflow v1.7.5 provide an overview of the release and document the known issues with Drycc Workflow and its flavours. For details of the changes applied since v1.7.4, please refer to the following change summary.

## Workflow ## v1.7.4 -> v1.7.5 {#workflow-v1-7-4-v1-7-5}

#### Releases {#releases}

- builder v1.5.0 -> v1.5.1
- controller v1.6.3 -> v1.7.0
- logger v1.3.2 -> v1.3.3
- storage v0.0.3 -> v0.0.4
- redis v1.3.1 -> v1.3.2
- rabbitmq v1.2.0 -> v1.2.1
- registry v1.2.1 -> v1.2.2
- workflow-cli v1.5.1 -> v1.5.2


#### Features {#features}

- [`95d130a`](https://api.github.com/repos/drycc/controller/git/trees/95d130a19f63544defbf415d63ea44b650d07da7) (controller) - controller: volume support nfs

#### Fixes {#fixes}

- [`ee2ee15`](https://api.github.com/repos/drycc/controller/git/trees/ee2ee15992331922728aabcf03420fbad7b76a1d) (controller) - controller: container entrypoint error
- [`03ea4f8`](https://api.github.com/repos/drycc/controller/git/trees/03ea4f87b58f2e3f12505ff0ba43ab655fdf0528) (controller) - controller: class property have been deprecated in python 3.11
- [`5f04d17`](https://api.github.com/repos/drycc/controller/git/trees/5f04d177fa399a7859d4f0d8e13b58e77983c2e9) (controller) - controller: miss err msg
- [`27972a3`](https://api.github.com/repos/drycc/controller/git/trees/27972a3a48f5fb67283c50b95e58da7b7ef05458) (controller) - controller: load_db_state_to_k8s err
- [`a005d62`](https://api.github.com/repos/drycc/controller/git/trees/a005d629bbdd9a5d68f5bb4c480fd9e6b51300c7) (controller) - controller: volume repeat path no error
- [`c7a5ba6`](https://api.github.com/repos/drycc/rabbitmq/git/trees/c7a5ba62b8e513f43aad8143e507d23885558834) (rabbitmq) - rabbitmq: cpu usage to high
- [`45c2077`](https://api.github.com/repos/drycc/workflow-cli/git/trees/45c20770d8203ae475c127fe82b00bd04334507d) (workflow-cli) - workflow-cli: miss err msg
- [`bc738bd`](https://api.github.com/repos/drycc/workflow-cli/git/trees/bc738bd6ef19fa222e675058bc0af79b75026308) (workflow-cli) - workflow-cli: volumes list format

#### Maintenance {#maintenance}

- [`35e1c06`](https://api.github.com/repos/drycc/builder/git/trees/35e1c063c5f40fc97f60ab2a0b9f66de37eef383) (builder) - builder: bump golang 1.22
- [`26caa36`](https://api.github.com/repos/drycc/controller/git/trees/26caa36c197b968909da1a584dff686cd6bcd651) (controller) - deps: bump aiohttp from 3.9.0 to 3.9.2 in /rootfs (#118)
- [`3d938c4`](https://api.github.com/repos/drycc/controller/git/trees/3d938c4f00b4a972abe948dc814b2cbf41ea2b3b) (controller) - deps: bump django from 4.2.7 to 4.2.10
- [`e625c2f`](https://api.github.com/repos/drycc/logger/git/trees/e625c2f86176c0acff331f58f84da15d96041f21) (logger) - logger: bump golang 1.22
- [`bfa500d`](https://api.github.com/repos/drycc/redis/git/trees/bfa500dc9271bf0a475c50feb8e6be8574953bcd) (redis) - redis: headless svc does not require ports
- [`330209a`](https://api.github.com/repos/drycc/registry/git/trees/330209a5c329c0f34b47a07812e7282ad7890208) (registry) - registry: headless svc does not require ports
- [`48c42eb`](https://api.github.com/repos/drycc/storage/git/trees/48c42eb3d6ef09471d26a65c88f5cd88cd6684e8) (storage) - storage: change volume index to leveldb
- [`f4fde9d`](https://api.github.com/repos/drycc/storage/git/trees/f4fde9d2c871162c14ecf0e993093211f49e7c66) (storage) - storage: add volume size limit
- [`33e3684`](https://api.github.com/repos/drycc/workflow-cli/git/trees/33e3684ec520a83bccdf7623d4b3d1317c10e9a0) (workflow-cli) - workflow-cli: volume support nfs
- [`48d5950`](https://api.github.com/repos/drycc/workflow-cli/git/trees/48d59507ab5f40e8a8cea9875b230e9e1b97644d) (workflow-cli) - workflow-cli: bump golang 1.22
