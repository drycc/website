+++
title = "配置对象存储"
description = "各种 Drycc Workflow 组件依赖对象存储系统来完成工作，包括存储应用程序构建产物、容器镜像和数据库日志。"
+++

Drycc Workflow 默认附带 [Storage][storage]，它提供集群内 S3 兼容存储。

## 配置集群外对象存储 {#configuring-off-cluster-object-storage}

每个依赖对象存储的组件都使用 S3 API。您需要访问凭据和 S3 兼容的端点；凭据由 chart 存储在 Kubernetes Secret 中。

Drycc Workflow 使用 S3 兼容的对象存储，例如 Amazon S3 或 S3 兼容服务。配置包括每个存储数据的组件的端点、桶、Access Key、Secret Key 和 path-style 设置。

### 步骤 1：创建存储桶 {#step-1-create-storage-buckets}

为 Workflow 子系统创建存储桶：`builder`、`registry`、`database` 和 `quickwit`。请在 chart values 中配置各组件的桶名称；下面的示例使用 `builder` 和 `registry`。

根据您选择的对象存储，您可能需要提供全局唯一的桶名称。如果您使用 S3，请在桶名称中使用连字符而不是句点。在桶名称中使用句点会导致 [S3 的 SSL 证书验证问题][s3-bucket-naming]。

如果您提供对底层存储有足够访问权限的凭据，Workflow 组件将在桶不存在时创建它们。

### 步骤 2：生成存储凭据 {#step-2-generate-storage-credentials}

如果适用，生成对步骤 1 中创建的存储桶具有创建和写入访问权限的凭据。

如果您使用 AWS S3 并且您的 Kubernetes 节点通过 Instance Roles 配置了适当的 [IAM][aws-iam] API 密钥，您不需要创建 API 凭据。但是，请验证 Instance Role 对配置的桶具有适当的权限。

### 步骤 3：配置 Workflow Chart {#step-3-configure-workflow-chart}

操作员应该在运行 `helm install` 之前通过编辑 Helm values 文件来配置对象存储。为此：

* 通过运行 `helm show values oci://registry.drycc.dev/drycc/charts/workflow > values.yaml` 获取 Helm values
* 使用外部存储时，通过 `storage.enabled=false` 禁用集群内 storage 组件。
* 更新 `builder`、`registry`、`database` 和 `quickwit` 的存储参数以引用您使用的平台。
* 提供适当的值，包括端点、桶名称、path style 和访问凭据。
* 保存您的更改。

<aside class="docs-index-note" role="note">

**注意**

假设我们使用一个 S3 兼容的测试服务作为存储，需要注意的是它仅是一个测试服务器，不应在生产环境中使用：

	$ helm upgrade --install drycc oci://registry.drycc.dev/drycc/charts/workflow \
		--namespace drycc \
		--set storage.enabled=false \
		--set global.platformDomain=youdomain.com \
		--set builder.storageBucket=builder \
		--set builder.storageEndpoint=https://s3.example.com \
		--set builder.storageAccesskey=AKIAEXAMPLE \
		--set builder.storageSecretkey=secretkey \
		--set builder.storagePathStyle=auto \
		--set registry.storageBucket=registry \
		--set registry.storageEndpoint=https://s3.example.com \
		--set registry.storageAccesskey=AKIAEXAMPLE \
		--set registry.storageSecretkey=secretkey \
		--set registry.storagePathStyle=auto

</aside>

现在您可以使用所需的集群外对象存储运行 `helm upgrade --install drycc oci://registry.drycc.dev/drycc/charts/workflow --namespace drycc -f values.yaml`。

[storage]: /topics/zh-cn-understanding-workflow-components/#object-storage
[aws-iam]: https://docs.aws.amazon.com/IAM/latest/UserGuide/introduction.html
[s3-bucket-naming]: https://docs.aws.amazon.com/AmazonS3/latest/userguide/bucketnamingrules.html
