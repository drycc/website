+++
title = "Drycc Workflow v1.7.12"
description = "New Drycc Workflow Release v1.7.12"
date = 2024-09-14
+++

## Workflow ## v1.7.11 -> v1.7.12 {#workflow-v1-7-11-v1-7-12}

#### Releases {#releases}

- filer v1.0.3 -> v1.0.4
- builder v1.7.1 -> v1.7.2
- controller v1.11.0 -> v1.12.0
- passport v1.3.1 -> v1.3.2
- imagebuilder v1.2.1 -> v1.2.2
- fluentbit v0.0.2 -> v0.0.3
- logger v1.3.5 -> v1.3.6
- storage v0.2.0 -> v0.2.1
- rabbitmq v1.3.1 -> v1.3.2
- workflow-cli v1.8.0 -> v1.9.0


#### Features {#features}

- [`ef9e2ce`](https://api.github.com/repos/drycc/controller/git/trees/ef9e2cecad5cb01272991c446df78ec693cbbad8) (controller) - controller: support autorollback config (#154)
- [`c497a87`](https://api.github.com/repos/drycc/controller/git/trees/c497a87e3f764b1f499dd9b581428c769f58f940) (controller) - release: add deploy release
- [`ba43453`](https://api.github.com/repos/drycc/controller/git/trees/ba4345397ecdab870f8d2f50cad974c70f1c8a19) (controller) - release: add release deploy
- [`80b6f1d`](https://api.github.com/repos/drycc/controller/git/trees/80b6f1de5c8d4e836c1c3eefc1126c10e1d52168) (controller) - perms: refine the permission model
- [`751f5e7`](https://api.github.com/repos/drycc/workflow-cli/git/trees/751f5e78a30e2bf1cc64c92dbf6eca9dc449d6c0) (workflow-cli) - perms: add object user perm
- [`005fe95`](https://api.github.com/repos/drycc/workflow-cli/git/trees/005fe9546b78a50fab3966f423d25d6ec70f0b66) (workflow-cli) - workflow-cli: add autorollback cmd (#58)
- [`c8fa511`](https://api.github.com/repos/drycc/workflow-cli/git/trees/c8fa511a616b44f2f2bf3947749af55d55536037) (workflow-cli) - workflow-cli: add update cmd
- [`a5d440c`](https://api.github.com/repos/drycc/workflow-cli/git/trees/a5d440c42a0a86986d569cda9add85f4a840e0e1) (workflow-cli) - release: add deploy release
- [`4f28426`](https://api.github.com/repos/drycc/workflow-cli/git/trees/4f284265c7d153a953d72a89b8b8b5b8a94a26db) (workflow-cli) - workflow-cli: add autodeploy flag and more (#62)

#### Fixes {#fixes}

- [`ce20b62`](https://api.github.com/repos/drycc/controller/git/trees/ce20b62a139906bad1a1e4cc86e15d6138d1d48d) (controller) - migrations: certificate migrate err
- [`97eff7a`](https://api.github.com/repos/drycc/controller/git/trees/97eff7a4a9eeaa5481219ffdd3cdb05a70e4b015) (controller) - controller: volume can not delete when ptype isn't exist
- [`4076bea`](https://api.github.com/repos/drycc/controller/git/trees/4076bea43e6d12c29953a30703a062a27f50ef2c) (controller) - controller: fix pod unhealthy do not rollback
- [`84c84f9`](https://api.github.com/repos/drycc/controller/git/trees/84c84f9e4ccb19afa9d23bd2e22b48c398f1b0a0) (controller) - migration: cert migrate error
- [`b4201d3`](https://api.github.com/repos/drycc/controller/git/trees/b4201d3b41e0e15160173a36f16777f547b97d05) (controller) - controller: no cert domain do not redirect https (#162)
- [`f26d608`](https://api.github.com/repos/drycc/imagebuilder/git/trees/f26d608a60c53cb26341de0b5c10eca81a41bd4d) (imagebuilder) - podman: permission denied
- [`7d5afe9`](https://api.github.com/repos/drycc/imagebuilder/git/trees/7d5afe9a275208da2f7d07b8bf7506e82f87ebfd) (imagebuilder) - podman: failed to reexec
- [`e766f1d`](https://api.github.com/repos/drycc/workflow-cli/git/trees/e766f1d83ddc4d7659c86e242396966334d694fe) (workflow-cli) - perms: print perm message
- [`06ac7b5`](https://api.github.com/repos/drycc/workflow-cli/git/trees/06ac7b568b19bcf92286517b4caee18fc877d31d) (workflow-cli) - filer: cp file to volume error

#### Maintenance {#maintenance}

- [`52ef190`](https://api.github.com/repos/drycc/builder/git/trees/52ef19061b72da04c03401d2ca708685668a5116) (builder) - controller-sdk-go: bump new version v0.0.0-20240819081928-b589d0b69f71
- [`b65b429`](https://api.github.com/repos/drycc/controller/git/trees/b65b429ae345601f5c90539d1b08ff4aa67bfabe) (controller) - charts: config.defaultMetrics add field (#147)
- [`a9266ec`](https://api.github.com/repos/drycc/controller/git/trees/a9266ecf6af759a2179cf0384f105276415ebffe) (controller) - tests: use latest codecov
- [`a5b4d62`](https://api.github.com/repos/drycc/controller/git/trees/a5b4d624e0b3b51a85f2beb660cdf7b79fbb224f) (controller) - charts: modify grpcroutes role (#148)
- [`ad15c2a`](https://api.github.com/repos/drycc/controller/git/trees/ad15c2a81d2addde7f29b80ba7ff4bb57c195cb4) (controller) - deps: bump django from 4.2.14 to 4.2.15 in /rootfs (#149)
- [`6fd65bd`](https://api.github.com/repos/drycc/controller/git/trees/6fd65bd971f2f3a77009866144a6723cdbb8a955) (controller) - metrics: add prometheus query interval
- [`602105b`](https://api.github.com/repos/drycc/controller/git/trees/602105bb6690c48c08e375092c0851fcae3dadf5) (controller) - deps: bump aiohttp from 3.9.4 to 3.10.2 in /rootfs (#152)
- [`95961ad`](https://api.github.com/repos/drycc/controller/git/trees/95961ad31fae82f691940e8a1fa0c3f7f45ec74b) (controller) - perms: add object perms
- [`f4f409e`](https://api.github.com/repos/drycc/controller/git/trees/f4f409e3d34835048d06f6584dc8e44ccb7c512d) (controller) - controller: merge migrations (#155)
- [`fc6963e`](https://api.github.com/repos/drycc/controller/git/trees/fc6963e8aebab1e2c5e5cdaa3ab244a49bf07d0b) (controller) - gateway: remove unnecessary else
- [`2dd5869`](https://api.github.com/repos/drycc/controller/git/trees/2dd58694fd84572bd6d92938d2e3de6e84847d49) (controller) - perms: destroy perms log err
- [`8804e8f`](https://api.github.com/repos/drycc/controller/git/trees/8804e8f4827cfc36bde75965bf48f26c2d40e95b) (controller) - controller: change process type names to ptypes
- [`5c05c52`](https://api.github.com/repos/drycc/controller/git/trees/5c05c528bcdccf4372bc557c2212649cc6b096e4) (controller) - release: add autodeploy flag
- [`81340aa`](https://api.github.com/repos/drycc/controller/git/trees/81340aa5853ff1765f905d136dad64a0bb6c5974) (controller) - controller: pod failed do not rollback (#159)
- [`13c9a5e`](https://api.github.com/repos/drycc/controller/git/trees/13c9a5e4f6b904da62e30c52704374ac19bf6a8e) (controller) - controller: unified naming convention for ptype
- [`b42b5dd`](https://api.github.com/repos/drycc/controller/git/trees/b42b5dd3eafd959b1e7c31924c76461e47ce34f7) (controller) - pod: modify readiness check
- [`fd36f76`](https://api.github.com/repos/drycc/controller/git/trees/fd36f76cbfd556367d362cc6c22f6c442ed120bd) (controller) - controller: services protocol default is TCP
- [`7cc46bb`](https://api.github.com/repos/drycc/controller/git/trees/7cc46bb2b55c483d2cdffcfe6c8619b9d74d8b40) (controller) - migration: remove unused cert
- [`77cdbeb`](https://api.github.com/repos/drycc/controller/git/trees/77cdbeb1f6bd6ee988ff32181780c23b025e7aa3) (controller) - controller: releases add_condition error (#161)
- [`2ef5b65`](https://api.github.com/repos/drycc/controller/git/trees/2ef5b65051518874849016df027fa29e6fd3b115) (controller) - celery: use quorum queye
- [`70706be`](https://api.github.com/repos/drycc/controller/git/trees/70706be7d96d8c397a0da782c648493dfa1a9f56) (controller) - filer: zero copy upload file
- [`85f799c`](https://api.github.com/repos/drycc/controller/git/trees/85f799cc1e9040b238c90977e4f2e9c8ccbba5bd) (controller) - release: check deploy release ptypes
- [`be5ec67`](https://api.github.com/repos/drycc/filer/git/trees/be5ec6737db1d94072d2966341b8da6d226cb390) (filer) - filer: add timeout for read and write
- [`6d5040e`](https://api.github.com/repos/drycc/fluentbit/git/trees/6d5040ebfffd77e4a0f0e2106ad248d4709c7954) (fluentbit) - plugin: only collect drycc controller logs
- [`a11fbbc`](https://api.github.com/repos/drycc/imagebuilder/git/trees/a11fbbcadc9fc7116b53ba20708920d07edd5d36) (imagebuilder) - imagebuilder: bump stack version
- [`064cc95`](https://api.github.com/repos/drycc/logger/git/trees/064cc951fa0c55e20509553b0f351126965234f8) (logger) - logger: only collect drycc controller logs
- [`c8ed35d`](https://api.github.com/repos/drycc/passport/git/trees/c8ed35ddd2cce6db6a46185c4339b6a1b9cd4e51) (passport) - migrate: use helm hook replace cluster lock
- [`6135c7e`](https://api.github.com/repos/drycc/passport/git/trees/6135c7eeb14321a794301520e774b3878c6243bb) (passport) - passport: use latest codecov cli version
- [`4fbfb84`](https://api.github.com/repos/drycc/rabbitmq/git/trees/4fbfb8417314f817c407a9dfd508382bb8040dce) (rabbitmq) - rabbitmq: add init vhost list
- [`3e179a8`](https://api.github.com/repos/drycc/storage/git/trees/3e179a8031b952c22164c320fbd0df30456e5311) (storage) - csi: remove attach
- [`4918b27`](https://api.github.com/repos/drycc/storage/git/trees/4918b274a23a45f4f8ca57a69919a3c39aa1cc74) (storage) - seaweedfs: bump version to 3.72
- [`54207e3`](https://api.github.com/repos/drycc/storage/git/trees/54207e31360f56e0c032124be3ff60c90aa55292) (storage) - charts: change config order
- [`18bb07d`](https://api.github.com/repos/drycc/storage/git/trees/18bb07df4de31006bc0973c3e8bddd9c72ba2b68) (storage) - seaweedfs: bump version to 3.73
- [`60d8072`](https://api.github.com/repos/drycc/workflow-cli/git/trees/60d80728c0343e130a54eb213a99c9033da07a72) (workflow-cli) - workflow-cli: pts add node selector and ps add status field (#55)
- [`89af759`](https://api.github.com/repos/drycc/workflow-cli/git/trees/89af759091451fef5900e1498ebe22517328412a) (workflow-cli) - route: pretty At time display and add GRPCRoute
- [`71b755d`](https://api.github.com/repos/drycc/workflow-cli/git/trees/71b755d04ffb832fc20283b85ba2c09e618c2620) (workflow-cli) - filer: zero copy upload file
- [`860db96`](https://api.github.com/repos/drycc/workflow-cli/git/trees/860db961d945ab888cf01ef5c3e8bc8c617f9edb) (workflow-cli) - update: dry-run short option
- [`eb9b67a`](https://api.github.com/repos/drycc/workflow-cli/git/trees/eb9b67a2c49beb1f7c219c105f62030637f4c81a) (workflow-cli) - perms: modify cmd describe (#59)
- [`0b98ae6`](https://api.github.com/repos/drycc/workflow-cli/git/trees/0b98ae6c3aa88d83fe84e4155dcc60ea2084431a) (workflow-cli) - perms: remove print (#60)
- [`6d8a5ba`](https://api.github.com/repos/drycc/workflow-cli/git/trees/6d8a5ba1ef7d16651498b788bfd30fa53924223b) (workflow-cli) - volumes: merge dest dir
- [`add212e`](https://api.github.com/repos/drycc/workflow-cli/git/trees/add212e461aed87e304e672118bef0a1955ba06c) (workflow-cli) - releases: add exception field (#61)
- [`6203c2c`](https://api.github.com/repos/drycc/workflow-cli/git/trees/6203c2c0e18214c2bd358fa31c467f195bad8618) (workflow-cli) - services: optimize service command parameters
- [`dc0c875`](https://api.github.com/repos/drycc/workflow-cli/git/trees/dc0c875fa61aa129d54332adc8e1d43c6c43a595) (workflow-cli) - controller-sdk-go: change post file procotol
