+++
title = "Drycc Workflow v1.7.2"
description = "New Drycc Workflow Release v1.7.2"
date = 2024-01-29
+++

These release notes for Drycc Workflow v1.7.2 provide an overview of the release and document the known issues with Drycc Workflow and its flavours. For details of the changes applied since v1.7.1, please refer to the following change summary.


## Workflow ## v1.7.1 -> v1.7.2 {#workflow-v1-7-1-v1-7-2}

#### Releases {#releases}

- controller v1.6.0 -> v1.6.1
- logger v1.3.1 -> v1.3.2
- storage v0.0.1 -> v0.0.2
- timeseries v0.0.1 -> v0.0.2
- prometheus v0.1.0 -> v0.1.1
- workflow-cli v1.5.0 -> v1.5.1


#### Fixes {#fixes}

- [`2fe80a6`](https://api.github.com/repos/drycc/controller/git/trees/2fe80a65e2f564abe94a04a4018af101ca10d55d) (controller) - resources: after resources instance update, could not delete (#111)
- [`a4082ad`](https://api.github.com/repos/drycc/controller/git/trees/a4082ad0c4fca861bc713864ec4539249b707c0e) (controller) - controller: resource status and binding
- [`e9bfccc`](https://api.github.com/repos/drycc/controller/git/trees/e9bfccc307fd9631361eaedd1db0c98fb11f7a9b) (controller) - controller: fix multiple volumes mount at one dir error (#116)
- [`58d2b4c`](https://api.github.com/repos/drycc/logger/git/trees/58d2b4c35020c25e133f46bb48f7b512e41a0f91) (logger) - logger: redis conn error block
- [`7cb2700`](https://api.github.com/repos/drycc/prometheus/git/trees/7cb2700c483040869f3fa5ff1af76cf68d8e8711) (prometheus) - prometheus: prometheus config basic_auth
- [`7838c6b`](https://api.github.com/repos/drycc/storage/git/trees/7838c6b63eec363ec0fccbc8a2b455477edb69db) (storage) - storage: random accesskey secretkey
- [`d9dcdfb`](https://api.github.com/repos/drycc/storage/git/trees/d9dcdfb7350c003a60883c9e70e3afca730d5419) (storage) - storage: pod restart loses data
- [`3cbdd29`](https://api.github.com/repos/drycc/storage/git/trees/3cbdd29c8dd94d7bd046a3fe817dabbb59887225) (storage) - storage: tipd cannot start after deleting pod
- [`be7e11f`](https://api.github.com/repos/drycc/storage/git/trees/be7e11fe5a8a861a976c27b69331779b4edd0a3a) (storage) - storage: jq command not found
- [`878f674`](https://api.github.com/repos/drycc/storage/git/trees/878f674be07b4aee660ec66830a9fe29473bdaba) (storage) - storage: charts updateStrategy error
- [`06cfe56`](https://api.github.com/repos/drycc/timeseries/git/trees/06cfe561e1327690dfcccd7151711053b8126a9a) (timeseries) - timeseries: the data node ip is incorrect

#### Maintenance {#maintenance}

- [`7f29f5a`](https://api.github.com/repos/drycc/controller/git/trees/7f29f5a98049b0c256728dad38cf63026c45910e) (controller) - resources: retrieve resource instance response add message (#112)
- [`4a84dcd`](https://api.github.com/repos/drycc/controller/git/trees/4a84dcdca75a3c1cd037c01777cf410c21c56225) (controller) - controller: add deploy default annotations (#113)
- [`829d7e5`](https://api.github.com/repos/drycc/controller/git/trees/829d7e560317a0ac20081f6bd4c81f53b547aac4) (controller) - controller: modify url match service name (#114)
- [`30abf6d`](https://api.github.com/repos/drycc/controller/git/trees/30abf6dba46d215d7747b4443826e6e3fac1138a) (controller) - controller: transfer app ownership in async
- [`dc6f45e`](https://api.github.com/repos/drycc/controller/git/trees/dc6f45e98ab77a776a620286465da106a8109ba6) (controller) - controller: add channel for pod exec
- [`af4f3a7`](https://api.github.com/repos/drycc/controller/git/trees/af4f3a771d8a7c6f1f99c17acb67704d9f3f921f) (controller) - controller: avoid error when secret no data field (#117)
- [`ca27956`](https://api.github.com/repos/drycc/controller/git/trees/ca27956696aa6bd2e4adefcc6827f840eefd4b34) (controller) - controller: add pod default security
- [`b2e9c64`](https://api.github.com/repos/drycc/prometheus/git/trees/b2e9c647ff2a1e7828946d363b6cfc5bdca2deb7) (prometheus) - charts: node-exporter mount root (#2)
- [`3cdb2b6`](https://api.github.com/repos/drycc/storage/git/trees/3cdb2b62fe9e2d6f7506c5215be9e3e7d27254b3) (storage) - storage: bump seaweedfs 3.61
- [`00dd2fd`](https://api.github.com/repos/drycc/storage/git/trees/00dd2fd331104fd4f7ee58ca35a0906588318d16) (storage) - storage: add csi daemonset updateStrategy
- [`48e763c`](https://api.github.com/repos/drycc/storage/git/trees/48e763cb34c3e9b1004ad222a1e4670739e0b9ba) (storage) - storage: add drycc storage upgrade document
- [`841df90`](https://api.github.com/repos/drycc/storage/git/trees/841df90682a121df819ea11ba8d2dc7843ffcd54) (storage) - storage: bump seaweedfs 3.62
- [`cefd52e`](https://api.github.com/repos/drycc/timeseries/git/trees/cefd52e7b031efc05f305a8d8f456229418556f8) (timeseries) - timeseries: add check data node exists
- [`ad1c46e`](https://api.github.com/repos/drycc/workflow-cli/git/trees/ad1c46e39f392dd676a0f5c8e00b05ed1959cb95) (workflow-cli) - resources: resources instance add message
- [`9f955c2`](https://api.github.com/repos/drycc/workflow-cli/git/trees/9f955c2c97a0a2875f7badadb4f868649cf44b2e) (workflow-cli) - workflow-cli: add short options cpu
- [`65399ef`](https://api.github.com/repos/drycc/workflow-cli/git/trees/65399ef156b9fae2d2fe633cb6b4b63fb6263a1c) (workflow-cli) - workflow-cli: add tty resize support
