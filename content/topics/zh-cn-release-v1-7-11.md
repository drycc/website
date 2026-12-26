+++
title = "Drycc Workflow v1.7.11"
description = "New Drycc Workflow Release v1.7.11"
date = 2024-07-19
+++

## Workflow ## v1.7.10 -> v1.7.11 {#workflow-v1-7-10-v1-7-11}

#### Releases {#releases}

- builder v1.7.0 -> v1.7.1
- controller v1.10.0 -> v1.11.0
- passport v1.3.0 -> v1.3.1
- imagebuilder v1.2.0 -> v1.2.1
- logger v1.3.4 -> v1.3.5
- storage v0.1.0 -> v0.2.0
- monitor v1.4.1 -> v1.4.2
- timeseries v0.1.0 -> v0.1.1
- rabbitmq v1.3.0 -> v1.3.1
- workflow-cli v1.7.0 -> v1.8.0


#### Features {#features}

- [`8875d5f`](https://api.github.com/repos/drycc/controller/git/trees/8875d5f567a812fca6f3e9af1ae7881c6f89d7d1) (controller) - volumes: add volumes client support
- [`98235b9`](https://api.github.com/repos/drycc/controller/git/trees/98235b9a28865d614df1a6a4834aa44654897335) (controller) - canary: remove canary api
- [`d0495c3`](https://api.github.com/repos/drycc/storage/git/trees/d0495c3be6e9cd6e4ad6840ffd103cea8a4fc0fb) (storage) - storage: add csi
- [`725215e`](https://api.github.com/repos/drycc/workflow-cli/git/trees/725215e387c6510e1f7dd605af10ccfb54eb2f3f) (workflow-cli) - ps: add ps describe
- [`97ab7f2`](https://api.github.com/repos/drycc/workflow-cli/git/trees/97ab7f2cd19f5bbe031e2611f7062837f62a5c94) (workflow-cli) - ps: pod list add ready and restarts (#42)
- [`eade475`](https://api.github.com/repos/drycc/workflow-cli/git/trees/eade475193986fa0522fc616a701de4b3c683b16) (workflow-cli) - volumes: add filer client
- [`11f55e1`](https://api.github.com/repos/drycc/workflow-cli/git/trees/11f55e1b187e09420915e0a2bac15d2db1e75857) (workflow-cli) - canary: remove canary api

#### Fixes {#fixes}

- [`59f299b`](https://api.github.com/repos/drycc/controller/git/trees/59f299be473a20853c02a0b4cb66b901d82dc3bc) (controller) - serializer: list type representation error
- [`d6f1e1a`](https://api.github.com/repos/drycc/storage/git/trees/d6f1e1a2e2e56d6965a8a38a9b16421733d66376) (storage) - charts: helm upgrade error
- [`291a42a`](https://api.github.com/repos/drycc/timeseries/git/trees/291a42a70e66241ba6553a290b48e9b47009c7cd) (timeseries) - charts: upgrade err
- [`e685d4b`](https://api.github.com/repos/drycc/workflow-cli/git/trees/e685d4bfbc018acf88c81a7948803f8a7b5abc2c) (workflow-cli) - config: unset typed values (#41)
- [`86c800a`](https://api.github.com/repos/drycc/workflow-cli/git/trees/86c800a83c57f9b286a34d5621c821a3650d9a81) (workflow-cli) - token: parameter unused warning

#### Maintenance {#maintenance}

- [`197686a`](https://api.github.com/repos/drycc/builder/git/trees/197686abb3e395542fc8f56824f70a3b8594cd80) (builder) - controller-sdk-go: bump new version
- [`9cbe813`](https://api.github.com/repos/drycc/controller/git/trees/9cbe813e2ba8a2a83d8d293a08008d6d8502c03b) (controller) - ps:logs: support pod all logs
- [`22794cf`](https://api.github.com/repos/drycc/controller/git/trees/22794cf697aa13ab7224fb89a50953ea6b442829) (controller) - release: pre_release is incorrect
- [`0c1a13e`](https://api.github.com/repos/drycc/controller/git/trees/0c1a13e24194d74bbe3cf4d0b05fac563afa7fd5) (controller) - controller: pipeline and httproute optimization
- [`31d3daf`](https://api.github.com/repos/drycc/controller/git/trees/31d3daf4260d06affd7206f2303e8c17d2708ffd) (controller) - volumes: add add filer delete
- [`141de25`](https://api.github.com/repos/drycc/controller/git/trees/141de25b06a648bec8d6ec7c8593fbdb47eb18f9) (controller) - deps: bump djangorestframework from 3.15.1 to 3.15.2 in /rootfs (#137)
- [`a4296ad`](https://api.github.com/repos/drycc/controller/git/trees/a4296ad699279c34d46a20b515cea62873166a6e) (controller) - migrate: use helm hook replace cluster lock
- [`8b0a162`](https://api.github.com/repos/drycc/imagebuilder/git/trees/8b0a162cac6878c894f4df4950bbf91478ea404d) (imagebuilder) - woodpecker: add cron
- [`bb8350e`](https://api.github.com/repos/drycc/logger/git/trees/bb8350eb1f26452e1c7c0187b0d8bb37b66963be) (logger) - charts: change logsMaximumLines to 3000
- [`f4844ac`](https://api.github.com/repos/drycc/monitor/git/trees/f4844ac41b7355c151dad5bfd1294d58803c0ee3) (monitor) - monitor: add startup_error_behavior
- [`61e0ef6`](https://api.github.com/repos/drycc/monitor/git/trees/61e0ef69ee5ca19e856d9766415410fb5989c3ce) (monitor) - telegraf: bump telegraf 1.31.0
- [`4109d46`](https://api.github.com/repos/drycc/monitor/git/trees/4109d466875636860dcec817445a054a76be3af6) (monitor) - grafana: update kubernetes_deployment_metrics dashboard
- [`e440490`](https://api.github.com/repos/drycc/monitor/git/trees/e440490728199727e90861040451f4bb79a925ac) (monitor) - grafana: update kubernetes_deployment_metrics add container cpu and memory usage
- [`12bcc9a`](https://api.github.com/repos/drycc/passport/git/trees/12bcc9a75f399762817a9dd6951abf5483696870) (passport) - chart: job upgrade add passportLocation condition
- [`c854359`](https://api.github.com/repos/drycc/rabbitmq/git/trees/c8543595edd352889f5095d9a5a66f99b2409f57) (rabbitmq) - rabbitmq: bump rabbitmq 3.13.4
- [`53f1a25`](https://api.github.com/repos/drycc/storage/git/trees/53f1a2504f7738995127993528f03b03b9ee919e) (storage) - storage: remove savepoint
- [`7c64dc4`](https://api.github.com/repos/drycc/workflow-cli/git/trees/7c64dc42fdb5afcf36f8536b0193c20f8e1ebc99) (workflow-cli) - volumes: modify mount path regexp
- [`bf945ee`](https://api.github.com/repos/drycc/workflow-cli/git/trees/bf945eea847274486911a76bcd04f66d70327461) (workflow-cli) - services: add domain display
- [`b1d31a3`](https://api.github.com/repos/drycc/workflow-cli/git/trees/b1d31a34777dd1cd56de3a1b7e13a7bd06354ff0) (workflow-cli) - config: change config key pattern
- [`fea1f71`](https://api.github.com/repos/drycc/workflow-cli/git/trees/fea1f71f8149747dc9c21fd50f24224ecfde6140) (workflow-cli) - ps: restart process types (#43)
- [`40b9ff8`](https://api.github.com/repos/drycc/workflow-cli/git/trees/40b9ff84227bd421e33d51b6ad25938fcdd29ab5) (workflow-cli) - time: format to local time
- [`b22f9a7`](https://api.github.com/repos/drycc/workflow-cli/git/trees/b22f9a7f5bca14b11c63d420de6e26365aa5f407) (workflow-cli) - workflow-cli: remove uuid display
- [`2409220`](https://api.github.com/repos/drycc/workflow-cli/git/trees/2409220ef64a115b40a62453f2ba73b10a5b77b1) (workflow-cli) - volume: mount path allow '-' (#44)
- [`2398647`](https://api.github.com/repos/drycc/workflow-cli/git/trees/239864742468f9385911462fb995e69b2a57c207) (workflow-cli) - ps: optimize usage printing
