+++
title = "Drycc Workflow v1.8.1"
description = "New Drycc Workflow Release v1.8.1"
date = 2025-04-15
+++

## !IMPORTANT {#important}

This version is a major update with the following major changes made:

* Remove timeseries
* Remove telegraf
* Remove rabbitmq
* Replace seaweedfs with minio
* Replace redis with valkey


## Workflow ## v1.7.12 -> v1.8.1 {#workflow-v1-7-12-v1-8-1}

#### Releases {#releases}

- filer v1.0.4 -> v1.0.5
- builder v1.7.2 -> v1.8.0
- controller v1.12.0 -> v1.13.0
- database v1.3.0 -> v1.3.1
- passport v1.3.2 -> v1.3.3
- imagebuilder v1.2.2 -> v1.3.0
- fluentbit v0.0.3 -> v0.0.4
- logger v1.3.6 -> v1.3.7
- gateway v0.0.3 -> v0.1.0
- grafana v1.4.2 -> v1.4.3
- valkey v1.4.0 -> v1.5.0
- prometheus v0.1.2 -> v0.2.0
- registry v1.3.0 -> v1.3.1
- registry-proxy v1.2.2 -> v1.2.3
- workflow-cli v1.9.0 -> v1.10.0


#### Features {#features}

- [`456d64b`](https://api.github.com/repos/drycc/builder/git/trees/456d64b866264039da5bc0aa7b9a7b04518207d5) (builder) - build: change dryccfile to v2
- [`9f6a2f7`](https://api.github.com/repos/drycc/controller/git/trees/9f6a2f7035bec30575d8e82b050909806fe0efc3) (controller) - release: add query release version
- [`d6e35bc`](https://api.github.com/repos/drycc/controller/git/trees/d6e35bcd55b2bbd220a5eeebe581e72d1ed5b513) (controller) - build: add get build api
- [`bce1734`](https://api.github.com/repos/drycc/controller/git/trees/bce173417a6b82a8f3bccdb5df6c532cb8112bec) (controller) - route: support multi backend
- [`2f43e19`](https://api.github.com/repos/drycc/controller/git/trees/2f43e197eb45bd26e736a658a2c8539e86abd0b6) (controller) - release: add ptypes filter
- [`566e31d`](https://api.github.com/repos/drycc/controller/git/trees/566e31d2483f502967161cbe10ecf7a0ce15254a) (controller) - deploy: finer grained ptype locks
- [`c2d2aac`](https://api.github.com/repos/drycc/controller/git/trees/c2d2aac91092e06abe5a5041de4e61b43f669bce) (controller) - config: add config for dryccfile
- [`a337d9c`](https://api.github.com/repos/drycc/controller/git/trees/a337d9cd2b9917c22ec89cc8ccce1752f2f89936) (controller) - limits: add runtime class name to plans
- [`d5aa7c7`](https://api.github.com/repos/drycc/controller/git/trees/d5aa7c70f8eb39b4aaba32d3f1c1790eb23ef058) (controller) - dryccfile: dryccfile support pipeline
- [`ecf84c4`](https://api.github.com/repos/drycc/gateway/git/trees/ecf84c4417fd39367508f5d26c75dad7f0524ea2) (gateway) - charts: add storage console
- [`af3e54b`](https://api.github.com/repos/drycc/imagebuilder/git/trees/af3e54b454f21ef76ef815962b8910c490b48d44) (imagebuilder) - build: add drycc v2 support
- [`3fa1950`](https://api.github.com/repos/drycc/prometheus/git/trees/3fa195054b85fd7c3fbe910da725d0b0890d602c) (prometheus) - prometheus: high availability support
- [`1c37db8`](https://api.github.com/repos/drycc/valkey/git/trees/1c37db886bd599101e18480a9f04c7e020891bb6) (valkey) - valkey: add sentinel
- [`0f57a05`](https://api.github.com/repos/drycc/valkey/git/trees/0f57a05bcfaf75b1fbc7cd7b8c07c957a72e4216) (valkey) - valkey: add valkey sentinel proxy
- [`f8eff51`](https://api.github.com/repos/drycc/workflow-cli/git/trees/f8eff51280baee05a44480d393d487e76656dbbd) (workflow-cli) - release: add query release version
- [`9e7e72e`](https://api.github.com/repos/drycc/workflow-cli/git/trees/9e7e72e14360a9cdfaf76b2c251f2d943af7b127) (workflow-cli) - build: add build info
- [`591560c`](https://api.github.com/repos/drycc/workflow-cli/git/trees/591560c894af31d7783334c064285797301970b6) (workflow-cli) - route: support multi backend
- [`8bc3634`](https://api.github.com/repos/drycc/workflow-cli/git/trees/8bc36349b9bf4a8c6c8966c98e7b61b933edaf55) (workflow-cli) - release: add ptypes filter
- [`3f466b5`](https://api.github.com/repos/drycc/workflow-cli/git/trees/3f466b5daa906ed17ded7e3d2285b2c1625f1c9c) (workflow-cli) - workflow-cli: config add ValuesRefs field (#64)
- [`18a2658`](https://api.github.com/repos/drycc/workflow-cli/git/trees/18a2658c9a6ecb2b01906aabb8776c9cdabc864a) (workflow-cli) - builds: add builds:fetch cmd (#72)
- [`5910bba`](https://api.github.com/repos/drycc/workflow-cli/git/trees/5910bba3a687b4298002be26a079aba11e0d423e) (workflow-cli) - workflow-cli:replace docopt with cobra (#77)

#### Fixes {#fixes}

- [`a10df63`](https://api.github.com/repos/drycc/builder/git/trees/a10df63a70f9f6d807523cb945fbe058dbb666b7) (builder) - wooddpecker: secsets are deprecated
- [`76d35fa`](https://api.github.com/repos/drycc/controller/git/trees/76d35fa6b079137f931dd45faa166a7be30c3894) (controller) - controller: app_settings boolean field cannot be set correctly (#166)
- [`31489d0`](https://api.github.com/repos/drycc/controller/git/trees/31489d0c15244a88c7e99c15630d5864241f22b7) (controller) - controller: scale cover structure (#169)
- [`395eba8`](https://api.github.com/repos/drycc/controller/git/trees/395eba8452ed28c513b042bda591e4da07cc5e89) (controller) - migrate: master-slave database error
- [`c53cc51`](https://api.github.com/repos/drycc/controller/git/trees/c53cc516724c9fe73546b7927178011f8190672e) (controller) - dryccfile: config not set
- [`c4cc1eb`](https://api.github.com/repos/drycc/controller/git/trees/c4cc1ebdc092d09d39ac6f2d09d88895e9a0883b) (controller) - wooddpecker: secsets are deprecated
- [`bcfc0cc`](https://api.github.com/repos/drycc/controller/git/trees/bcfc0cc3bdfc75984cd84fb8022fcd60dddac529) (controller) - charts: indentation error
- [`6a67e65`](https://api.github.com/repos/drycc/controller/git/trees/6a67e6578ee66511914b81f656bfb87db08f7bb8) (controller) - controller: pod CrashLoopBackOff, release should be crash (#178)
- [`19a8d5a`](https://api.github.com/repos/drycc/controller/git/trees/19a8d5a9d1c06a81b8e7aaf5c4ede609a3a698c4) (controller) - controller: migrate error
- [`50c60d3`](https://api.github.com/repos/drycc/controller/git/trees/50c60d351ff6bceec771c95d7c2be185a6be910c) (controller) - controller: secret mistakenly deleted when force deploy (#179)
- [`3d8a51f`](https://api.github.com/repos/drycc/controller/git/trees/3d8a51f5b600b88f60d24c79f5febd42464a29ea) (controller) - migrate: group migrate error
- [`2810d60`](https://api.github.com/repos/drycc/database/git/trees/2810d60993ebd7964cdb0c7c25147d145e85bf68) (database) - wooddpecker: secsets are deprecated
- [`001247e`](https://api.github.com/repos/drycc/filer/git/trees/001247e16307419943f9485db1abdb8699eea7e7) (filer) - wooddpecker: secsets are deprecated
- [`d4f433c`](https://api.github.com/repos/drycc/fluentbit/git/trees/d4f433c7f9ee9eba46b7df50331a6ab6ec0655bd) (fluentbit) - wooddpecker: secsets are deprecated
- [`d459290`](https://api.github.com/repos/drycc/gateway/git/trees/d459290d85bc109fb89fe58f63113cdbace1c64e) (gateway) - wooddpecker: secsets are deprecated
- [`a22e5c6`](https://api.github.com/repos/drycc/grafana/git/trees/a22e5c6c07abfa26e5cc4a8d53cdf38ddd459a81) (grafana) - fluentbit: fluentbit cpu error
- [`738b417`](https://api.github.com/repos/drycc/grafana/git/trees/738b41729a824f40c80fcf7ede7b48151cdc6eba) (grafana) - wooddpecker: secsets are deprecated
- [`6dd9ffe`](https://api.github.com/repos/drycc/grafana/git/trees/6dd9ffe6b1ce84e30aced22693f5acc7201f0320) (grafana) - grafana: cve-2024-45337
- [`ecd662f`](https://api.github.com/repos/drycc/grafana/git/trees/ecd662f281a3ce2c9114095657d8e578a373a440) (grafana) - grafana: cve-2024-45337
- [`5390aad`](https://api.github.com/repos/drycc/imagebuilder/git/trees/5390aad49422d9a7108334142b0e3b95eefd54e7) (imagebuilder) - wooddpecker: secsets are deprecated
- [`16c7a05`](https://api.github.com/repos/drycc/imagebuilder/git/trees/16c7a05d0f0d4f07efb4aeb71f8e755bcb3c757c) (imagebuilder) - woodpecker: cron run error
- [`927452d`](https://api.github.com/repos/drycc/logger/git/trees/927452daeac93ffd1c4fca6774b11081b69107d9) (logger) - wooddpecker: secsets are deprecated
- [`724003b`](https://api.github.com/repos/drycc/passport/git/trees/724003b4de1db379a2d57dc03942aa3f06c74db0) (passport) - wooddpecker: secsets are deprecated
- [`b03cf4c`](https://api.github.com/repos/drycc/prometheus/git/trees/b03cf4c6373fab06e0aa1e519dd079387a8d7ebf) (prometheus) - wooddpecker: secsets are deprecated
- [`59ef8ab`](https://api.github.com/repos/drycc/registry/git/trees/59ef8abce93fdcfb67121174f630a22976479156) (registry) - wooddpecker: secsets are deprecated
- [`ee050d9`](https://api.github.com/repos/drycc/registry/git/trees/ee050d910fc54764113ee124ce8ee0be2edb5090) (registry) - test: s3 api error
- [`261c45a`](https://api.github.com/repos/drycc/registry/git/trees/261c45a81777b8f8d0ddb3c56dae5a0cf11aebbf) (registry) - registry: env REGISTRY_VERSION conflicts
- [`2d741e8`](https://api.github.com/repos/drycc/registry-proxy/git/trees/2d741e889dfe316d4c2afc14833b218ef490b95c) (registry-proxy) - nginx: ignored user conf
- [`03228f3`](https://api.github.com/repos/drycc/registry-proxy/git/trees/03228f3bc264a7547d58d36f5cafd6b31a20f799) (registry-proxy) - wooddpecker: secsets are deprecated
- [`06c574a`](https://api.github.com/repos/drycc/valkey/git/trees/06c574abd38e269bcaec2b4de8b10d6b8dd934df) (valkey) - wooddpecker: secsets are deprecated
- [`652c638`](https://api.github.com/repos/drycc/workflow-cli/git/trees/652c638b6cf29a06204febf485cb1808ba0d0657) (workflow-cli) - filer: progressbar chinese garbled characters
- [`9756ef7`](https://api.github.com/repos/drycc/workflow-cli/git/trees/9756ef7348712d831a458139ce7151fddbb1f8b7) (workflow-cli) - domains: ptype no default error
- [`496f82f`](https://api.github.com/repos/drycc/workflow-cli/git/trees/496f82f37e78353f3c7b590ef543b7e12206db35) (workflow-cli) - routes: command alignment
- [`d20c80d`](https://api.github.com/repos/drycc/workflow-cli/git/trees/d20c80dca7510711c5db06ebc133501d17777705) (workflow-cli) - routes: backend null error
- [`89bd46c`](https://api.github.com/repos/drycc/workflow-cli/git/trees/89bd46c54be6cd1582fd9a82f7e95af06b99c40a) (workflow-cli) - workflow-cli: modify volume type (#63)
- [`6a3736e`](https://api.github.com/repos/drycc/workflow-cli/git/trees/6a3736e28f5908bf95c66e66cd77f1515767574a) (workflow-cli) - build: macos not support
- [`198c760`](https://api.github.com/repos/drycc/workflow-cli/git/trees/198c760db18c0fcaea16b11d9e7f2c6aeacb359a) (workflow-cli) - perms: print indent
- [`b44db0c`](https://api.github.com/repos/drycc/workflow-cli/git/trees/b44db0c6f4f5651207f37012c9e7a8c1743b686f) (workflow-cli) - wooddpecker: secsets are deprecated
- [`4b98ab1`](https://api.github.com/repos/drycc/workflow-cli/git/trees/4b98ab1ea5c7c5acc9d0460cb709e062af81c107) (workflow-cli) - workflow-cli: lint error

#### Docs {#docs}

- [`2d51735`](https://api.github.com/repos/drycc/builder/git/trees/2d5173595b385771af938416fc0d25f88857ba3c) (builder) - readme: remove foss

#### Maintenance {#maintenance}

- [`d6d1c8e`](https://api.github.com/repos/drycc/builder/git/trees/d6d1c8e9d4eb153047e610fe26e64362c88dbdd3) (builder) - controller-sdk-go: bump new version v0.0.0-20241021053012-e5fbff128198
- [`0da2b48`](https://api.github.com/repos/drycc/builder/git/trees/0da2b480140ee6113d940d734b519435e70a914c) (builder) - k8s: bump version v0.31.2
- [`c1d4ff0`](https://api.github.com/repos/drycc/builder/git/trees/c1d4ff0452d823fd266412879fd81086a4aaf0f4) (builder) - builder: update config struct (#23)
- [`4e8f1be`](https://api.github.com/repos/drycc/builder/git/trees/4e8f1be3dd36dedbc6ec2670ef4b3ec0e4b01003) (builder) - builder: modify config struct (#24)
- [`2658a58`](https://api.github.com/repos/drycc/builder/git/trees/2658a589766e6686dd70e00c73e5d141f66a8d5a) (builder) - deps: bump golang.org/x/crypto from 0.28.0 to 0.31.0 (#25)
- [`445508c`](https://api.github.com/repos/drycc/builder/git/trees/445508ccd13cb0475889371c074fafe386bc956a) (builder) - git: add git repo clean
- [`1bf85f3`](https://api.github.com/repos/drycc/builder/git/trees/1bf85f322dafff38a41a4749cd16f3a720f514df) (builder) - distribution: bump version to v3.0.0-rc.3.0
- [`d54e568`](https://api.github.com/repos/drycc/builder/git/trees/d54e56899547dbc8543099f801fb540f952b6b17) (builder) - go: bump version 1.24 (#28)
- [`8d8317c`](https://api.github.com/repos/drycc/builder/git/trees/8d8317cf7b0dfa0b77462b18a6aefbc076606d07) (builder) - deps: bump golang.org/x/net from 0.33.0 to 0.36.0 (#27)
- [`197a87d`](https://api.github.com/repos/drycc/builder/git/trees/197a87da807ad7d35d043c60ee77413592fd6285) (builder) - controller-sdk-go: bump version
- [`78b6d6d`](https://api.github.com/repos/drycc/builder/git/trees/78b6d6d7e0f05d3bebf3c7a32a3ddc6c832c8632) (builder) - builder: bump version
- [`bf53d95`](https://api.github.com/repos/drycc/builder/git/trees/bf53d95453634074bab9162e57909f10250d213d) (builder) - mc: bump mc version to 2025.04.03.17.07.56
- [`9914b4a`](https://api.github.com/repos/drycc/controller/git/trees/9914b4ad6a911f78480215717e479a0d8e486772) (controller) - filer: add pod security context
- [`3865137`](https://api.github.com/repos/drycc/controller/git/trees/386513737e9b35feb5d81d8d52f826bbe1c69c83) (controller) - controller: volume not related release (#164)
- [`4187c02`](https://api.github.com/repos/drycc/controller/git/trees/4187c02a090ce09d3b653dff4ccf61792da13527) (controller) - filer: url quote content disposition
- [`e432d84`](https://api.github.com/repos/drycc/controller/git/trees/e432d849e42c6f6518a5d8fd007f10bbeb4262c9) (controller) - deps: bump django from 4.2.15 to 4.2.16 in /rootfs (#167)
- [`f53758e`](https://api.github.com/repos/drycc/controller/git/trees/f53758e4062cfda316978a89f334801773389d02) (controller) - service: add name field
- [`618ae90`](https://api.github.com/repos/drycc/controller/git/trees/618ae9025dba4240f58870bb5ac72d3a91d8b49d) (controller) - routes: kind is required
- [`794ed58`](https://api.github.com/repos/drycc/controller/git/trees/794ed58a656ed9fa60997db5a8e5094e6031ece3) (controller) - monitor: use memory_working_set_bytes replace memory_usage_bytes
- [`93f5b5f`](https://api.github.com/repos/drycc/controller/git/trees/93f5b5f9e2295aedab117e6cef9e52397383fd26) (controller) - python: upgrade requirements version
- [`6201fa0`](https://api.github.com/repos/drycc/controller/git/trees/6201fa02cdeaf0fba9b106304583141bb87b1d4a) (controller) - migrations: add registry migrate
- [`8d6d70d`](https://api.github.com/repos/drycc/controller/git/trees/8d6d70dd30f9909a434c38df3e00199f06547333) (controller) - monitor: use prometheus replace timeseries
- [`a8cb39f`](https://api.github.com/repos/drycc/controller/git/trees/a8cb39f647e1d8638efb8d8de29654819a4c6e66) (controller) - tests: add empty test case
- [`2917bef`](https://api.github.com/repos/drycc/controller/git/trees/2917befe1af5c0b8871b02ffcb1da29e09211313) (controller) - controller: use valkey replace redis
- [`d2d333f`](https://api.github.com/repos/drycc/controller/git/trees/d2d333f7d429b179498f53f968cc22d0ec3e2097) (controller) - filer: add clean old filer
- [`d4999af`](https://api.github.com/repos/drycc/controller/git/trees/d4999afd88885acfa35e0de649d795e425bbec11) (controller) - ps: support previous pod logs (#171)
- [`c420d58`](https://api.github.com/repos/drycc/controller/git/trees/c420d583a72c135a46cd0d39ec4560194486a185) (controller) - gateway: add parent ref filter
- [`14f17b4`](https://api.github.com/repos/drycc/controller/git/trees/14f17b47078f077c20fd3687c44d635f3daed5d8) (controller) - controller: modify query latest release (#173)
- [`6f2d0f5`](https://api.github.com/repos/drycc/controller/git/trees/6f2d0f5ddbfc2d6f06f3ea6428a5ace21b24cf28) (controller) - deps: bump django from 4.2.16 to 4.2.17 in /rootfs (#172)
- [`59a1e1e`](https://api.github.com/repos/drycc/controller/git/trees/59a1e1ecffc9bb92fee44ac7cdd71af92913b930) (controller) - controller: request check name parameter (#174)
- [`f414624`](https://api.github.com/repos/drycc/controller/git/trees/f414624ff6b46f1f55e4fca11f0bdfa203f65f01) (controller) - deploy: add apply tasks
- [`8b66072`](https://api.github.com/repos/drycc/controller/git/trees/8b660720c94f18f6e8d759055095946c7f051473) (controller) - deps: bump django from 4.2.17 to 4.2.18 in /rootfs (#175)
- [`2819ac9`](https://api.github.com/repos/drycc/controller/git/trees/2819ac993dc7f0c0dd9f94d7e302f94561f66510) (controller) - pts: pts replicas not correct (#176)
- [`9971067`](https://api.github.com/repos/drycc/controller/git/trees/997106748e8535580db17c3430c87e20ef65b7be) (controller) - settings: logger simple format (#177)
- [`68f02a3`](https://api.github.com/repos/drycc/controller/git/trees/68f02a3486dea0f2ae562cb35725540919af913d) (controller) - dryccfile: migrate to dryccfile v2
- [`d893f37`](https://api.github.com/repos/drycc/controller/git/trees/d893f37cd51561710755b1225ec55f10872ada20) (controller) - charts: change upgrade helm hook
- [`4b33f78`](https://api.github.com/repos/drycc/controller/git/trees/4b33f78bee7e89a1e2df93861fc4411dfba23a05) (controller) - deps: bump django from 4.2.18 to 4.2.20 in /rootfs (#180)
- [`d55df43`](https://api.github.com/repos/drycc/controller/git/trees/d55df4363d97e61aee2b0c78df1c530705bccf8d) (controller) - controller: allow re attach to update and some error (#181)
- [`3b0583d`](https://api.github.com/repos/drycc/controller/git/trees/3b0583ddf40d5d23bbfb90a443f62dd439dcf28c) (controller) - controller: add oss mount support
- [`e17c180`](https://api.github.com/repos/drycc/controller/git/trees/e17c180f7d73db22b11840bcc99e2e22bf3ff976) (controller) - controller: bump version
- [`5fb3047`](https://api.github.com/repos/drycc/controller/git/trees/5fb30475e5c771550f794ad81f6a0a8d1c1c5701) (controller) - woodpecker: add cron event
- [`c91c28c`](https://api.github.com/repos/drycc/database/git/trees/c91c28cc148dde43818f1d0c3b42cdd21bb0d82f) (database) - postgres: bump version 15.8
- [`62bb2e3`](https://api.github.com/repos/drycc/database/git/trees/62bb2e3cc13d88416da0891b1c2e5a7386d8133f) (database) - database: remove all database extensions
- [`41a06b1`](https://api.github.com/repos/drycc/database/git/trees/41a06b192c43158dec493b9705101e3d896f263b) (database) - woodpecker: add cron event
- [`9c61805`](https://api.github.com/repos/drycc/filer/git/trees/9c61805c313584bbb425d163d6803ca0c9f7bb00) (filer) - filer: bump go version to 1.24
- [`22c64dd`](https://api.github.com/repos/drycc/filer/git/trees/22c64dd75ec3ca4a0de1ce7f61e60ab9f0af4f7c) (filer) - filer: add cron event
- [`168bd13`](https://api.github.com/repos/drycc/fluentbit/git/trees/168bd13fd331ab5164767cd47646f81f1f206a25) (fluentbit) - charts: remove k8s early compatibility
- [`b96af9d`](https://api.github.com/repos/drycc/fluentbit/git/trees/b96af9d11f488dca6da413d65816dfd66dfa82eb) (fluentbit) - fluentbit: bump go version to 1.23
- [`ff048d5`](https://api.github.com/repos/drycc/fluentbit/git/trees/ff048d53efdb1e6520cc53db7946de5811a3e312) (fluentbit) - fluentbit: bump version 3.1.10
- [`c062f1c`](https://api.github.com/repos/drycc/fluentbit/git/trees/c062f1ce058ef8839f1c2471d222ceef0c76a043) (fluentbit) - fluentbit: use valkey replace redis
- [`6307847`](https://api.github.com/repos/drycc/fluentbit/git/trees/63078470cb69b38a2c28b0afbeb22aed4f3ad33a) (fluentbit) - fluentbit: limit log scope
- [`265a632`](https://api.github.com/repos/drycc/fluentbit/git/trees/265a63277a48b08c02e03ce29d8ee55d6bdc437b) (fluentbit) - deps: bump fluent-bit version to 3.2.3
- [`c444a87`](https://api.github.com/repos/drycc/fluentbit/git/trees/c444a87697f465a9fce395949a68942cdb2673b1) (fluentbit) - go: bump version 1.24
- [`c8c81c4`](https://api.github.com/repos/drycc/fluentbit/git/trees/c8c81c4686a0ed17962bc45c341ff0d0772aa9a1) (fluentbit) - fluentbit: bump fluentbit to 4.0.0
- [`c97cb21`](https://api.github.com/repos/drycc/fluentbit/git/trees/c97cb21878a8e55aaf642d70e2fc7b667a9421b5) (fluentbit) - fluentbit: add cron event
- [`0adf9ec`](https://api.github.com/repos/drycc/gateway/git/trees/0adf9ec2c253d6c3ac7765620df1ef255eeca9d6) (gateway) - charts: change drycc-monitor-grafana to drycc-grafana
- [`9d8fa5b`](https://api.github.com/repos/drycc/grafana/git/trees/9d8fa5b77fa2728ef7c9bf8d47a968b0938f24e2) (grafana) - charts: remove k8s early compatibility
- [`0364f36`](https://api.github.com/repos/drycc/grafana/git/trees/0364f3630853dc742e1e616ca13739beaa461cd5) (grafana) - monitor: bump grafana to 11 and telegraf to 1.32
- [`44dab77`](https://api.github.com/repos/drycc/grafana/git/trees/44dab771b5f586ad6ed60e854de57b7ee3aec612) (grafana) - grafana: add rabbitmq dashboard
- [`c47e009`](https://api.github.com/repos/drycc/grafana/git/trees/c47e0095dd24f54ec1436b9c90a36923165b5289) (grafana) - monitor: remove telegraf
- [`3302a01`](https://api.github.com/repos/drycc/grafana/git/trees/3302a01c2777e4b9cee92ada913b68a71e51ab64) (grafana) - grafana: use valkey replace redis
- [`80fffe5`](https://api.github.com/repos/drycc/grafana/git/trees/80fffe5f57437b64f56cefdabc031c001fca0118) (grafana) - rabbitmq: remove rabbitmq
- [`6badc10`](https://api.github.com/repos/drycc/grafana/git/trees/6badc10c68a8e3533ac64e9bb051dbadbd2e43d2) (grafana) - woodpecker: add cron event
- [`ecd662f`](https://api.github.com/repos/drycc/grafana/git/trees/ecd662f281a3ce2c9114095657d8e578a373a440) (grafana) - grafana: bump grafana version to 11.6.0
- [`fa223c2`](https://api.github.com/repos/drycc/imagebuilder/git/trees/fa223c26cb7007b4a7c4ab5e92b0e409b279c06c) (imagebuilder) - build: change build args format
- [`cc01e47`](https://api.github.com/repos/drycc/imagebuilder/git/trees/cc01e47622c365c5932d95c56c1efcfe48e235f4) (imagebuilder) - deps: bump stack version
- [`a2a6f72`](https://api.github.com/repos/drycc/imagebuilder/git/trees/a2a6f72db40894f9fd01d20b71959a814744a8cf) (imagebuilder) - imagebuilder: podman_publish use dockerfile var (#7)
- [`e9d68da`](https://api.github.com/repos/drycc/imagebuilder/git/trees/e9d68da0657744a7fdc70062ea6717aeedace5f6) (imagebuilder) - imagebuilder: change storage networkpolicy
- [`9bc6edc`](https://api.github.com/repos/drycc/imagebuilder/git/trees/9bc6edcd5744e5c4ace7778a7bc7a6b0e3c2c27e) (imagebuilder) - imagebuilder: bump version
- [`d2a7d77`](https://api.github.com/repos/drycc/imagebuilder/git/trees/d2a7d77c87bcd7a2036bca5e34eee659588bb02a) (imagebuilder) - mc: bump mc version to 2025.04.03.17.07.56
- [`885f267`](https://api.github.com/repos/drycc/imagebuilder/git/trees/885f267029653481cad5c6e8d01bd19e1aef874b) (imagebuilder) - pack: bump pack to 0.37.0
- [`00af0c8`](https://api.github.com/repos/drycc/imagebuilder/git/trees/00af0c800a0372b21b0e4cb5ba66c2c34711b666) (imagebuilder) - podman: bump version to 5.4.2
- [`465ee45`](https://api.github.com/repos/drycc/logger/git/trees/465ee45be19a93fef8e776624e064cfe54004bcb) (logger) - golang: bump version to 1.23
- [`4186f7e`](https://api.github.com/repos/drycc/logger/git/trees/4186f7e3cdfc8b17b5ec8bb4be65c027e533e529) (logger) - logger: use valkey replace redis
- [`933470b`](https://api.github.com/repos/drycc/logger/git/trees/933470bad9a3088a4a7caf36ae0f22544b87a996) (logger) - go: bump version 1.24
- [`effcc11`](https://api.github.com/repos/drycc/logger/git/trees/effcc111c42a232bba35a7f20d1942da0868f514) (logger) - logger: bump go version to 1.24
- [`b916a08`](https://api.github.com/repos/drycc/logger/git/trees/b916a08dc14a379c55b73e287d37e1a98c94f961) (logger) - logger: bump to latest version
- [`05495b6`](https://api.github.com/repos/drycc/passport/git/trees/05495b6630100df5ed4b7736eae233ef8fecc817) (passport) - python: upgrade requirements version
- [`8904f3e`](https://api.github.com/repos/drycc/passport/git/trees/8904f3e016a3bfff7457deb6ce59252179006282) (passport) - charts: change drycc-monitor-grafana to drycc-grafana
- [`95473f0`](https://api.github.com/repos/drycc/passport/git/trees/95473f03849ba7adfe125f2d1b8e82baa154ae6b) (passport) - passport: use valkey replace redis
- [`93a05a6`](https://api.github.com/repos/drycc/passport/git/trees/93a05a654eb1cadc73c9604ab8e7f71a6f91f36c) (passport) - charts: change upgrade helm hook
- [`f2ac617`](https://api.github.com/repos/drycc/passport/git/trees/f2ac617e05235bff9caf9a087b1264ca34b64dd9) (passport) - passport: bump version
- [`cf7c8ed`](https://api.github.com/repos/drycc/prometheus/git/trees/cf7c8eda902b15f73bf38682ced2e7f1091469d2) (prometheus) - prometheus: bump new version
- [`233d2f1`](https://api.github.com/repos/drycc/prometheus/git/trees/233d2f168930c7039019775ae4a8a9c818f878b5) (prometheus) - woodpecker: add cron event
- [`52a1f1b`](https://api.github.com/repos/drycc/registry/git/trees/52a1f1b53523bc61340212e0cccc98f939f578e7) (registry) - mc: bump version to 2024.11.05.11.29.45
- [`aee3d3d`](https://api.github.com/repos/drycc/registry/git/trees/aee3d3de0d3bc4fcb9814a2c435d02306cfe4c82) (registry) - registry: add cron event
- [`7f85c99`](https://api.github.com/repos/drycc/registry/git/trees/7f85c9980f3f345f431f144eb211f2a66f7d663c) (registry) - registry: bump registry to 3.0.0
- [`8b1d7d1`](https://api.github.com/repos/drycc/registry/git/trees/8b1d7d1d7f27abf923aec9dfade294d4d575ef0a) (registry) - mc: bump mc version to 2025.04.03.17.07.56
- [`08707aa`](https://api.github.com/repos/drycc/registry-proxy/git/trees/08707aa722158afec2becf05caed1fbfbe6af186) (registry-proxy) - charts: add probe
- [`881ba2a`](https://api.github.com/repos/drycc/registry-proxy/git/trees/881ba2a1baf95a06b97f23a9e016e5cc430c74cb) (registry-proxy) - charts: remove k8s early compatibility
- [`4d99e30`](https://api.github.com/repos/drycc/registry-proxy/git/trees/4d99e30ad78b6762b9665058c85ba6ab4612b0f5) (registry-proxy) - woodpecker: add cron event
- [`9ce2090`](https://api.github.com/repos/drycc/valkey/git/trees/9ce2090d1d849c13b1a37c222b9be20bcfa6d84e) (valkey) - valkey: use valkey replace redis
- [`d9685dd`](https://api.github.com/repos/drycc/valkey/git/trees/d9685dd726645a30f945b0a7eb6f7acc6890b01f) (valkey) - charts: remove dependencies
- [`77f26f4`](https://api.github.com/repos/drycc/valkey/git/trees/77f26f47165bc6a1219141e8c7f68b53b4229d87) (valkey) - valkey: add cron event
- [`064620a`](https://api.github.com/repos/drycc/workflow-cli/git/trees/064620afabd6907ca71e5c31dfb6e29aa65d27dc) (workflow-cli) - volumes: unified in bytes
- [`c7548de`](https://api.github.com/repos/drycc/workflow-cli/git/trees/c7548de8dd1971d097b306040fd1930bf5a0c737) (workflow-cli) - filer: url quote content disposition
- [`ad1ccb1`](https://api.github.com/repos/drycc/workflow-cli/git/trees/ad1ccb1be8c53bbe3e184bffe7bbbb2cecb4b5a9) (workflow-cli) - volumes: ignore empty file
- [`0f5a5d3`](https://api.github.com/repos/drycc/workflow-cli/git/trees/0f5a5d3a1a1b85ea2983afd524132f1e5ea0fe70) (workflow-cli) - workflow-cli: remove fossa
- [`455c6d6`](https://api.github.com/repos/drycc/workflow-cli/git/trees/455c6d6195336a7b10f22b7127d62fecc81b51d1) (workflow-cli) - routes: remove debug print
- [`a421dfb`](https://api.github.com/repos/drycc/workflow-cli/git/trees/a421dfb35c6a63b18890bb11d0262aedc15c5ab9) (workflow-cli) - routes: change field order
- [`1ae288d`](https://api.github.com/repos/drycc/workflow-cli/git/trees/1ae288d2fa1261c0fafcc120c1260c65fdeef3dc) (workflow-cli) - workflow-cli: optimize drycc output
- [`7a7e1dc`](https://api.github.com/repos/drycc/workflow-cli/git/trees/7a7e1dc2d4050d3a9c1f186d628d22fa39f70c1b) (workflow-cli) - routes: format output
- [`ad2a530`](https://api.github.com/repos/drycc/workflow-cli/git/trees/ad2a530e6a2e624bb837d209fe520f331759d3ee) (workflow-cli) - go.mod: bump version
- [`17cdc53`](https://api.github.com/repos/drycc/workflow-cli/git/trees/17cdc53c1b22d3d28de35568b8976c79150f0663) (workflow-cli) - ps: support previous pod logs (#65)
- [`18f7c81`](https://api.github.com/repos/drycc/workflow-cli/git/trees/18f7c8168f9457a71b508392ebc3f0907607549f) (workflow-cli) - config: modify config groups annotation (#66)
- [`8be9ad3`](https://api.github.com/repos/drycc/workflow-cli/git/trees/8be9ad3e612b9c2c9a1634a7c228d2cf7a8733f6) (workflow-cli) - config: ConfigVar not omitempty (#67)
- [`a7c87f1`](https://api.github.com/repos/drycc/workflow-cli/git/trees/a7c87f150f6a0c8f9ab1e35938969128c432f90b) (workflow-cli) - shortcuts: remove sharding
- [`5a2b689`](https://api.github.com/repos/drycc/workflow-cli/git/trees/5a2b6893ddf7181d4e3f3210e711d96029af4a7c) (workflow-cli) - deps: bump golang.org/x/net from 0.30.0 to 0.33.0 (#68)
- [`5a2b689`](https://api.github.com/repos/drycc/workflow-cli/git/trees/5a2b6893ddf7181d4e3f3210e711d96029af4a7c) (workflow-cli) - deps: bump golang.org/x/crypto from 0.28.0 to 0.31.0 (#69)
- [`9793539`](https://api.github.com/repos/drycc/workflow-cli/git/trees/9793539abc9e32e43d0e6efd32addb84369102ec) (workflow-cli) - workflow: compatible with the latest dryccfile format
- [`f3374b6`](https://api.github.com/repos/drycc/workflow-cli/git/trees/f3374b6820464d0c2cea8aa5af0d24fcf992d04f) (workflow-cli) - workflow-cli: default dryccpath (#70)
- [`7809a37`](https://api.github.com/repos/drycc/workflow-cli/git/trees/7809a3724f6fb51fafb194ea3d6cb9e30cbb60d2) (workflow-cli) - config: display ptype refs (#71)
- [`684210e`](https://api.github.com/repos/drycc/workflow-cli/git/trees/684210e3c4a9c4313b0f749cab5b19aaa5cdcce1) (workflow-cli) - builds: fetch support preview and save to local (#73)
- [`3ff8c50`](https://api.github.com/repos/drycc/workflow-cli/git/trees/3ff8c5090d6847761844e44e18873db653a9aac8) (workflow-cli) - workflow-cli: format builds config print, optimize shortcut exec logs (#74)
- [`5aae652`](https://api.github.com/repos/drycc/workflow-cli/git/trees/5aae652068078d680a2408f29e307b447d94f507) (workflow-cli) - workflow-cli: upgrade controller-sdk-go
- [`cdf857d`](https://api.github.com/repos/drycc/workflow-cli/git/trees/cdf857d5c3de1d9b7a824ff773acc094cca7d112) (workflow-cli) - workflow-cli: bump version
- [`1da6773`](https://api.github.com/repos/drycc/workflow-cli/git/trees/1da6773148e3778ccf89ec167a379b782de5225b) (workflow-cli) - workflow-cli: modify prompt info (#81)
- [`30e72b3`](https://api.github.com/repos/drycc/workflow-cli/git/trees/30e72b3241c9890cd97af22fc07fe0070554a17d) (workflow-cli) - workflow-cli: Optimize command flags (#82)
- [`036d053`](https://api.github.com/repos/drycc/workflow-cli/git/trees/036d053c66fd28114edcf19f9fad6a4c048f2fbb) (workflow-cli) - volume: change client use subcommand
