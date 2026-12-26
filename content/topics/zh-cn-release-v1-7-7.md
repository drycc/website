+++
title = "Drycc Workflow v1.7.7"
description = "New Drycc Workflow Release v1.7.7"
date = 2024-04-30
+++

## Workflow ## v1.7.6 -> v1.7.7 {#workflow-v1-7-6-v1-7-7}

#### Releases {#releases}

- builder v1.5.1 -> v1.6.0
- controller v1.7.0 -> v1.8.0
- database v1.2.1 -> v1.3.0
- passport v1.2.0 -> v1.3.0
- imagebuilder v1.1.1 -> v1.2.0
- fluentbit v0.0.1 -> v0.0.2
- logger v1.3.3 -> v1.3.4
- storage v0.0.5 -> v0.1.0
- gateway v0.0.2 -> v0.0.3
- monitor v1.4.0 -> v1.4.1
- redis v1.3.2 -> v1.4.0
- timeseries v0.0.2 -> v0.1.0
- prometheus v0.1.1 -> v0.1.2
- rabbitmq v1.2.1 -> v1.3.0
- registry v1.2.2 -> v1.3.0
- registry-proxy v1.2.1 -> v1.2.2
- workflow-cli v1.5.2 -> v1.6.0


#### Features {#features}

- [`6c1cf5e`](https://api.github.com/repos/drycc/builder/git/trees/6c1cf5e514543737c38384596abffca1ac96af44) (builder) - charts: reuses the value from an existing secret and config
- [`65ae63c`](https://api.github.com/repos/drycc/builder/git/trees/65ae63c4d3aaff3354d162718ff07c0509b4e689) (builder) - pipeline: add dryccfile support
- [`bb7b11d`](https://api.github.com/repos/drycc/builder/git/trees/bb7b11de75226c3a1cb9254dfec78a8edda0c864) (builder) - auth: add tokens api
- [`39d022f`](https://api.github.com/repos/drycc/controller/git/trees/39d022fe0a4106c91ea461f73728490560f8d653) (controller) - ps: add pod logs support
- [`86056d0`](https://api.github.com/repos/drycc/controller/git/trees/86056d06d8992172fe02240d7963aa416ec9c754) (controller) - charts: reuses the value from an existing secret and config
- [`4cf005c`](https://api.github.com/repos/drycc/controller/git/trees/4cf005c1cc4b361af80ef96597e291ebe3baec24) (controller) - limits: add limits plan support
- [`bf60e4b`](https://api.github.com/repos/drycc/controller/git/trees/bf60e4bdbebb3f3288e0fbd81566c264dd187faf) (controller) - controller: add init job
- [`98f77a8`](https://api.github.com/repos/drycc/controller/git/trees/98f77a8ceeea6e8a098cd37d79115201c40133e1) (controller) - pipeline: add dryccfile support
- [`8ce9a83`](https://api.github.com/repos/drycc/controller/git/trees/8ce9a83f4bcf46d6039910e052e6ebfa959fd0e8) (controller) - cert-manager: add tls events
- [`7034f5d`](https://api.github.com/repos/drycc/controller/git/trees/7034f5d8347f0c85b40651eaf239a554fd95ae76) (controller) - config: deploy according to procfile_type
- [`5554d8f`](https://api.github.com/repos/drycc/controller/git/trees/5554d8f9f26790783d97d6d6128920ffa9b28713) (controller) - config: add typed_values
- [`2c5bbad`](https://api.github.com/repos/drycc/controller/git/trees/2c5bbad2d74b1c40c61158477aac9103dac2eff4) (controller) - auth: add token api
- [`410d34e`](https://api.github.com/repos/drycc/database/git/trees/410d34e8e639c973557104c3aee14a85324f3c0f) (database) - charts: reuses the value from an existing secret and config
- [`693e4d1`](https://api.github.com/repos/drycc/imagebuilder/git/trees/693e4d199b18342e33c7ec68c3a651d29b7d9ad6) (imagebuilder) - pipeline: add dryccfile support
- [`7d9cc06`](https://api.github.com/repos/drycc/imagebuilder/git/trees/7d9cc0679eac7dd873d8db8f9607e347830b2aa1) (imagebuilder) - config: add typed values
- [`854e171`](https://api.github.com/repos/drycc/passport/git/trees/854e1711180de70bc83d3c65721910df013ef988) (passport) - charts: reuses the value from an existing secret and config
- [`7ac9255`](https://api.github.com/repos/drycc/passport/git/trees/7ac92557670d915c1e568c7297c5ec1b9620f1a1) (passport) - oauth2: add authorization code for any grant type
- [`4517547`](https://api.github.com/repos/drycc/rabbitmq/git/trees/4517547e21983dd7192ae8cc985c974ed2c64b51) (rabbitmq) - charts: reuses the value from an existing secret and config
- [`bccfcb4`](https://api.github.com/repos/drycc/redis/git/trees/bccfcb43cd63e62974b55523a75fa994ed560453) (redis) - charts: reuses the value from an existing secret and config
- [`d887605`](https://api.github.com/repos/drycc/registry/git/trees/d8876055c0732c470d17d9205a5188289fdac1ec) (registry) - charts: reuses the value from an existing secret and config
- [`ff09e5b`](https://api.github.com/repos/drycc/storage/git/trees/ff09e5b8279cd3343370bfa58c3acba234621263) (storage) - charts: reuses the value from an existing secret and config
- [`c6e2ac8`](https://api.github.com/repos/drycc/timeseries/git/trees/c6e2ac82c8adc75687dbc814cb2163b06820311e) (timeseries) - charts: reuses the value from an existing secret and config
- [`22c4c77`](https://api.github.com/repos/drycc/workflow-cli/git/trees/22c4c772e3c9cbfe4f686d2fbe161b6484cdcc12) (workflow-cli) - apps: change drycc run to async
- [`a9e6369`](https://api.github.com/repos/drycc/workflow-cli/git/trees/a9e6369153255a6cc84dc73e3095086a34d25ad1) (workflow-cli) - ps: add pod logs support
- [`2bc31c8`](https://api.github.com/repos/drycc/workflow-cli/git/trees/2bc31c8a2010e147b92827a967238e88dca5b743) (workflow-cli) - limits: add limits plan support
- [`f40398a`](https://api.github.com/repos/drycc/workflow-cli/git/trees/f40398a555e67a942fbe465d29e1076516941d74) (workflow-cli) - pipeline: add dryccfile support
- [`03638ff`](https://api.github.com/repos/drycc/workflow-cli/git/trees/03638ffdaefab5e0c7020f6eb279ddeda99aeded) (workflow-cli) - tls: add tls events
- [`9113627`](https://api.github.com/repos/drycc/workflow-cli/git/trees/91136274d87d2cf9e0d2a1dd313d9b948a5d0a81) (workflow-cli) - config: add typed values
- [`43ee760`](https://api.github.com/repos/drycc/workflow-cli/git/trees/43ee760c4bc93bc5e5402536a09f05dfd6832b7d) (workflow-cli) - auth: add tokens api

#### Fixes {#fixes}

- [`50dfe64`](https://api.github.com/repos/drycc/builder/git/trees/50dfe6449cbf50bfcf55421f34f2195cb8d7e26c) (builder) - woodpecker: CI_SYSTEM_ARCH env removed
- [`ab09b24`](https://api.github.com/repos/drycc/controller/git/trees/ab09b243b8484d8a989327e8e3b41f2a23efa643) (controller) - healthcheck: delete outdated code
- [`52019b5`](https://api.github.com/repos/drycc/controller/git/trees/52019b541aaaca98b2b6692fec1290d1231e21fe) (controller) - services: default PORT change error
- [`f57ae42`](https://api.github.com/repos/drycc/controller/git/trees/f57ae429fa4d9dbd89c7cf81f805fe9127930219) (controller) - certificate: failed to create certificate
- [`30c3f54`](https://api.github.com/repos/drycc/controller/git/trees/30c3f548324dcfa571a86afbed64ba0d38b72e99) (controller) - woodpecker: CI_SYSTEM_ARCH env removed
- [`dbba43a`](https://api.github.com/repos/drycc/controller/git/trees/dbba43ae315644e858eb2330d52cbf636a366a07) (controller) - service: update port error
- [`e0459c5`](https://api.github.com/repos/drycc/controller/git/trees/e0459c5d43a74c2c38aae6ebf3e207ad8cc9f283) (controller) - copy: use deepcopy replace copy
- [`2122479`](https://api.github.com/repos/drycc/controller/git/trees/2122479685d9ce83c986449e20a041de105a2d49) (controller) - charts: failed to call webhook
- [`53d9977`](https://api.github.com/repos/drycc/controller/git/trees/53d99775d66648aca41b88992df4ee203cb8f675) (controller) - signals: config limits handle error
- [`afda287`](https://api.github.com/repos/drycc/controller/git/trees/afda287ead80e94a699b3548c01fdfdbd1a6f5a4) (controller) - limits: always set default
- [`b350cb8`](https://api.github.com/repos/drycc/database/git/trees/b350cb89e4c313d776592e9e4706909ee72550b5) (database) - woodpecker: CI_SYSTEM_ARCH env removed
- [`b48a422`](https://api.github.com/repos/drycc/fluentbit/git/trees/b48a42243e602637fb04f14cb74d23e23096e2e2) (fluentbit) - woodpecker: CI_SYSTEM_ARCH env removed
- [`7cebca2`](https://api.github.com/repos/drycc/gateway/git/trees/7cebca2a2589c839efbe49cbec6becde85149a8e) (gateway) - cert-manager: auto tls error
- [`190c19b`](https://api.github.com/repos/drycc/imagebuilder/git/trees/190c19bbac3386e277bd7918be5b7f7ad5a25566) (imagebuilder) - woodpecker: CI_SYSTEM_ARCH env removed
- [`2c6a6f9`](https://api.github.com/repos/drycc/logger/git/trees/2c6a6f9273a0f5e2c16744f6ac6e77d27a7234a2) (logger) - woodpecker: CI_SYSTEM_ARCH env removed
- [`10bb98d`](https://api.github.com/repos/drycc/monitor/git/trees/10bb98df862bebefcf4142e88c24e8f804e310ba) (monitor) - woodpecker: CI_SYSTEM_ARCH env removed
- [`f8225dc`](https://api.github.com/repos/drycc/passport/git/trees/f8225dca4c4ceae7bc4d613e77ae4c8ebf71838c) (passport) - woodpecker: CI_SYSTEM_ARCH env removed
- [`06db66c`](https://api.github.com/repos/drycc/prometheus/git/trees/06db66c072006f79c10404812ad9f0902cfb52b7) (prometheus) - woodpecker: CI_SYSTEM_ARCH env removed
- [`f4aff72`](https://api.github.com/repos/drycc/rabbitmq/git/trees/f4aff727962b6afe99e89283ce14ebe8d571d9ab) (rabbitmq) - woodpecker: CI_SYSTEM_ARCH env removed
- [`88c18ff`](https://api.github.com/repos/drycc/redis/git/trees/88c18ff452bdd478f49dd88f6595ea096e430f2d) (redis) - woodpecker: CI_SYSTEM_ARCH env removed
- [`5dcc19d`](https://api.github.com/repos/drycc/registry/git/trees/5dcc19d6d47ea30b799ae10e915ebd948b39fc4c) (registry) - woodpecker: CI_SYSTEM_ARCH env removed
- [`092a939`](https://api.github.com/repos/drycc/registry-proxy/git/trees/092a9398243f19e41ac14cc5fb4f76473848c585) (registry-proxy) - woodpecker: CI_SYSTEM_ARCH env removed
- [`3597ac9`](https://api.github.com/repos/drycc/storage/git/trees/3597ac918db548f837b3262a033d836690378972) (storage) - woodpecker: CI_SYSTEM_ARCH env removed
- [`5a49b35`](https://api.github.com/repos/drycc/timeseries/git/trees/5a49b35d2197c957e43a98e94d38ac8a8ebd894b) (timeseries) - woodpecker: CI_SYSTEM_ARCH env removed
- [`0c4a48a`](https://api.github.com/repos/drycc/workflow-cli/git/trees/0c4a48a84b998b8e7f57f09f307930630e8efd74) (workflow-cli) - tls: change issuer options
- [`06a2511`](https://api.github.com/repos/drycc/workflow-cli/git/trees/06a2511195bc1f2a3145a73269428200914b4694) (workflow-cli) - tls: info error

#### Maintenance {#maintenance}

- [`2f7617e`](https://api.github.com/repos/drycc/builder/git/trees/2f7617e164707830b52f2ca39c7f634ca53842ed) (builder) - go: bump controller-sdk-go version
- [`aae2f29`](https://api.github.com/repos/drycc/builder/git/trees/aae2f2911197e4643e7a999944401d2e5acd884d) (builder) - charts: add diagnostic mode
- [`7304980`](https://api.github.com/repos/drycc/builder/git/trees/7304980fb22cd0d56e1fa5b1e573b4795ef2ddd9) (builder) - woodpecker: migrations woodpecker-ci to 2
- [`30b648b`](https://api.github.com/repos/drycc/builder/git/trees/30b648b0d429ba08f89e1d3b49078e40eae2d897) (builder) - charts: change canary app version
- [`2afa006`](https://api.github.com/repos/drycc/builder/git/trees/2afa006867a3d4d4501578f0973ff759d87af87f) (builder) - controller-sdk-go: bump version
- [`d127a90`](https://api.github.com/repos/drycc/builder/git/trees/d127a9070a6dd0be1d96860c719d3b4a71eb7bb9) (builder) - config: add typed values
- [`32fdfd0`](https://api.github.com/repos/drycc/controller/git/trees/32fdfd0e7f54793d3ced05ff42b300173debe866) (controller) - charts: add diagnostic mode
- [`0974942`](https://api.github.com/repos/drycc/controller/git/trees/0974942fb8a70d9165ef6524744850cf72629a0c) (controller) - woodpecker: migrations woodpecker-ci to 2
- [`f401e08`](https://api.github.com/repos/drycc/controller/git/trees/f401e08d3ffbfee5d84410ad8e31c18a3267513e) (controller) - python: bump python 3.12
- [`c565959`](https://api.github.com/repos/drycc/controller/git/trees/c565959af53e6ab7be7245faea09fd1a30972ac7) (controller) - celery: remove retrieve_resource task
- [`47be1a1`](https://api.github.com/repos/drycc/controller/git/trees/47be1a10b03d7522a9bc87b9973c8f126db95478) (controller) - requirements: bump drf 3.15.1
- [`99f7468`](https://api.github.com/repos/drycc/controller/git/trees/99f7468e561d596121bc981294e6ca4baaed2728) (controller) - charts: add config to values.yaml
- [`7d17f5c`](https://api.github.com/repos/drycc/controller/git/trees/7d17f5ca716596ef66046eb5f3606215feb87731) (controller) - scale: prohibit scale when there is a running pipeline
- [`f09e1c9`](https://api.github.com/repos/drycc/controller/git/trees/f09e1c9475e64840ff02e23cee30f5911b507a58) (controller) - resource: sort services and plans
- [`e817505`](https://api.github.com/repos/drycc/controller/git/trees/e817505fc5dc6a2e9b959b9fd7d63c044f17fcf1) (controller) - limits: change default cpu and gpu name
- [`5531b2f`](https://api.github.com/repos/drycc/controller/git/trees/5531b2ff4b15a6b9804cc0b146b69ee7308a1a83) (controller) - auth: add password login
- [`27473f7`](https://api.github.com/repos/drycc/controller/git/trees/27473f72e8b7c1f1b6bb9c56493688f346bbcc9c) (controller) - deps: bump gunicorn from 21.2.0 to 22.0.0 in /rootfs
- [`c1ee1c7`](https://api.github.com/repos/drycc/controller/git/trees/c1ee1c7a3103c938b8b81219da7b14cd30f3eceb) (controller) - deps: bump aiohttp from 3.9.3 to 3.9.4 in /rootfs
- [`affbcb5`](https://api.github.com/repos/drycc/database/git/trees/affbcb587360d7750f3faf4d022e36032f0b3266) (database) - postgres: add patroni and postgres params (#15)
- [`f9e4eda`](https://api.github.com/repos/drycc/database/git/trees/f9e4edaf9a2a22b974a2aced48a7890f767da0c0) (database) - dockerfile: install vi
- [`008b7b6`](https://api.github.com/repos/drycc/database/git/trees/008b7b675c244d2aff9b86947fe907dbb84185f4) (database) - dockerfile: install vim instand of vi
- [`dbbfee1`](https://api.github.com/repos/drycc/database/git/trees/dbbfee12b2fe9c773d32660a6bcf26674ae2cd61) (database) - charts: add diagnostic mode
- [`2e26c33`](https://api.github.com/repos/drycc/database/git/trees/2e26c333df5aa90243cff8c5159a6c3a9b499a00) (database) - woodpecker: migrations woodpecker-ci to 2
- [`a1b81f2`](https://api.github.com/repos/drycc/database/git/trees/a1b81f20f517743d9f69ecda526095a4e9c3ee36) (database) - charts: change canary app version
- [`bc725e8`](https://api.github.com/repos/drycc/fluentbit/git/trees/bc725e8169b25eda4017012f72b5d970147f0d08) (fluentbit) - charts: add diagnostic mode
- [`5d73886`](https://api.github.com/repos/drycc/fluentbit/git/trees/5d738865825bd083561972373a5dd8796a53be6c) (fluentbit) - woodpecker: migrations woodpecker-ci to 2
- [`b85072d`](https://api.github.com/repos/drycc/fluentbit/git/trees/b85072d0177447ac3f05f1f4ccd4c9d7f4a56f99) (fluentbit) - charts: change canary app version
- [`761174d`](https://api.github.com/repos/drycc/gateway/git/trees/761174ddb5bc06643a02c145714587816ea06f8a) (gateway) - gateway: change secrets name
- [`1c304da`](https://api.github.com/repos/drycc/gateway/git/trees/1c304da25eef99568badf3ece29639dd6d8f8564) (gateway) - woodpecker: migrations woodpecker-ci to 2
- [`b919a4c`](https://api.github.com/repos/drycc/gateway/git/trees/b919a4c24b5abb776876df002cc9d4c15cf3d50d) (gateway) - charts: change canary app version
- [`3cea298`](https://api.github.com/repos/drycc/imagebuilder/git/trees/3cea298be74856a2fba40b0a35824e0f3018dcab) (imagebuilder) - charts: allow all dns
- [`653bcbe`](https://api.github.com/repos/drycc/imagebuilder/git/trees/653bcbeec95adcea209299751a3a94f3ebaf2d4f) (imagebuilder) - woodpecker: migrations woodpecker-ci to 2
- [`59daeab`](https://api.github.com/repos/drycc/imagebuilder/git/trees/59daeab055610ce6cc584be73dba3767158b9747) (imagebuilder) - charts: change canary app version
- [`2834a5a`](https://api.github.com/repos/drycc/logger/git/trees/2834a5acb914eecb7708ad3bd3efdcc38243d784) (logger) - charts: add diagnostic mode
- [`6685492`](https://api.github.com/repos/drycc/logger/git/trees/6685492c2a8493bad3b59dedb201576f7508ff86) (logger) - woodpecker: migrations woodpecker-ci to 2
- [`191cdaf`](https://api.github.com/repos/drycc/logger/git/trees/191cdaf001ab5b916b0edf53aaa2a7558ef7f35a) (logger) - charts: change canary app version
- [`b3c3cfa`](https://api.github.com/repos/drycc/monitor/git/trees/b3c3cfa319fe46d30696a2f4637f91636398ffff) (monitor) - charts: add diagnostic mode
- [`796799d`](https://api.github.com/repos/drycc/monitor/git/trees/796799db309de06ea54db56a1c0e5f397c858f47) (monitor) - grafana: add node metrics dashboard
- [`ef2a222`](https://api.github.com/repos/drycc/monitor/git/trees/ef2a2228a27e4eddce1ff3b4b56755ab013c47cd) (monitor) - woodpecker: migrations woodpecker-ci to 2
- [`9c83090`](https://api.github.com/repos/drycc/monitor/git/trees/9c830909640fddca03329d4a72eb91ab1d913c86) (monitor) - charts: change canary app version
- [`1a97c2c`](https://api.github.com/repos/drycc/passport/git/trees/1a97c2cedd3ace5c567bf32dbd057bd215502662) (passport) - charts: add diagnostic mode
- [`353e1ae`](https://api.github.com/repos/drycc/passport/git/trees/353e1ae932ea4dae5112b8f8225ee502695b11ee) (passport) - logger: add oauth2_provider logger config
- [`fe735c0`](https://api.github.com/repos/drycc/passport/git/trees/fe735c0d8c5a2840349b27ceb081d02729ae50bf) (passport) - woodpecker: migrations woodpecker-ci to 2
- [`41d6144`](https://api.github.com/repos/drycc/passport/git/trees/41d6144a20f24461e1a393d4b1957f5be19f4f3a) (passport) - charts: change canary app version
- [`979d474`](https://api.github.com/repos/drycc/passport/git/trees/979d4740bdd50a12f5110144cf413c3972164c90) (passport) - python: bump python 3.12
- [`e9f41a1`](https://api.github.com/repos/drycc/passport/git/trees/e9f41a121e11becd9dcd6b5422dcc6e209cbeedf) (passport) - requirements: bump drf 3.15.1
- [`f479f4d`](https://api.github.com/repos/drycc/passport/git/trees/f479f4d5791ac2917679b70f376ec9bf24fa1fd4) (passport) - charts: add migrate job
- [`ad9abf6`](https://api.github.com/repos/drycc/passport/git/trees/ad9abf64ad7e2b959d565eaa0016066183444cd0) (passport) - passport: migrations add run_before
- [`95ac667`](https://api.github.com/repos/drycc/passport/git/trees/95ac66705669bd4301af9d3ae812e0843eb6a37c) (passport) - passport: optimize the use of master and slave database rules
- [`204f7fc`](https://api.github.com/repos/drycc/passport/git/trees/204f7fc62fd0cdf016cd5e95a4d2fd2e6c841b17) (passport) - deps: bump gunicorn from 21.2.0 to 22.0.0 in /rootfs
- [`90a6410`](https://api.github.com/repos/drycc/prometheus/git/trees/90a6410c0d0864a434b804cf80fe63960afd4493) (prometheus) - woodpecker: migrations woodpecker-ci to 2
- [`2d8eb44`](https://api.github.com/repos/drycc/prometheus/git/trees/2d8eb44ef28deae27ac54247a008a5351212eea0) (prometheus) - charts: change canary app version
- [`9687a17`](https://api.github.com/repos/drycc/rabbitmq/git/trees/9687a175b58aed22d314557d7254a82ff0a6d3dd) (rabbitmq) - charts: add diagnostic mode
- [`35d3d5b`](https://api.github.com/repos/drycc/rabbitmq/git/trees/35d3d5b7e01bebbeeea5442a22f24d40fcbfdd93) (rabbitmq) - woodpecker: migrations woodpecker-ci to 2
- [`6a6564d`](https://api.github.com/repos/drycc/rabbitmq/git/trees/6a6564ddef4f26bc81ea3eb9e965fb8e6180d092) (rabbitmq) - charts: change canary app version
- [`cb6722f`](https://api.github.com/repos/drycc/redis/git/trees/cb6722f0df93fae95d4480e1929b55e1e78a2a3a) (redis) - charts: add diagnostic mode
- [`9553497`](https://api.github.com/repos/drycc/redis/git/trees/9553497d89e358022ab539cb3db658def17bc9cb) (redis) - woodpecker: migrations woodpecker-ci to 2
- [`1c8dc07`](https://api.github.com/repos/drycc/redis/git/trees/1c8dc07b0167126d292e3db45f23db5d6ff111dc) (redis) - charts: change canary app version
- [`9fa2a32`](https://api.github.com/repos/drycc/registry/git/trees/9fa2a32f965d282940cd3f8489ce8959bb2e791f) (registry) - charts: add diagnostic mode
- [`9b09e51`](https://api.github.com/repos/drycc/registry/git/trees/9b09e51c1d548ba4d1c088aff761391092d746e3) (registry) - woodpecker: migrations woodpecker-ci to 2
- [`7dbd390`](https://api.github.com/repos/drycc/registry/git/trees/7dbd3902139c8430c18bfb83e4dbce79a6df16a5) (registry) - charts: change canary app version
- [`e1d2a33`](https://api.github.com/repos/drycc/registry-proxy/git/trees/e1d2a33d8c9f20eddce510d79df050b0fe90a94c) (registry-proxy) - charts: add diagnostic mode
- [`3eabfdd`](https://api.github.com/repos/drycc/registry-proxy/git/trees/3eabfdda5c2a78fc49e73dce382263faad29f5c3) (registry-proxy) - charts: remove default limits
- [`f8754da`](https://api.github.com/repos/drycc/registry-proxy/git/trees/f8754dad5de5f88bb0f20f46d73e1cbab2aff68e) (registry-proxy) - woodpecker: migrations woodpecker-ci to 2
- [`7df7316`](https://api.github.com/repos/drycc/registry-proxy/git/trees/7df73166e6ea521587eb2ba5b8e1626cc334d7f3) (registry-proxy) - charts: change canary app version
- [`861d3b8`](https://api.github.com/repos/drycc/storage/git/trees/861d3b8f5ebc2ee32f11a600b26a14d79e0acdf1) (storage) - filer: modify the default parameters of the filer
- [`5fa08da`](https://api.github.com/repos/drycc/storage/git/trees/5fa08da71087503071fa780ac2469f4d55e7d0c5) (storage) - woodpecker: migrations woodpecker-ci to 2
- [`22c4620`](https://api.github.com/repos/drycc/storage/git/trees/22c4620e0e724b26943260d58d749bb4efd0999b) (storage) - charts: change canary app version
- [`6c1e29c`](https://api.github.com/repos/drycc/timeseries/git/trees/6c1e29c1bf187e2b754d6f683014dba7a4ebe342) (timeseries) - postgres: add patroni params
- [`e280d3f`](https://api.github.com/repos/drycc/timeseries/git/trees/e280d3ff2d799fa1e0738bf6e7585aaba0e72c58) (timeseries) - dockerfile: install vi
- [`5213617`](https://api.github.com/repos/drycc/timeseries/git/trees/5213617c4a5ace9225e1cad8348c736b943c5e25) (timeseries) - dockerfile: install vim instand of vi
- [`a569a57`](https://api.github.com/repos/drycc/timeseries/git/trees/a569a57f06484738d5801651f9e253553347f928) (timeseries) - charts: add diagnostic mode
- [`b93ec70`](https://api.github.com/repos/drycc/timeseries/git/trees/b93ec702dcbd0e2306d0290cde2d104d4c5897f3) (timeseries) - woodpecker: migrations woodpecker-ci to 2
- [`ff3b870`](https://api.github.com/repos/drycc/timeseries/git/trees/ff3b8705e65a56f0da392519b54f9b060894ec8c) (timeseries) - charts: change canary app version
- [`e334f74`](https://api.github.com/repos/drycc/workflow-cli/git/trees/e334f74a71ffbd5f10baa38da43248d92c051322) (workflow-cli) - healthcheck: delete outdated healthcheck style
- [`4f8b960`](https://api.github.com/repos/drycc/workflow-cli/git/trees/4f8b960e9ddcd1351b4567935d0a8d98d2aa843d) (workflow-cli) - auth: add password login
