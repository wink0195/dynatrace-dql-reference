# 05-dql-field-reference.md

**Scope of this file:** Semantic Dictionary: the field names and types you can reference in a query, by namespace and by data model.

One of six files forming the Dynatrace DQL reference, assembled 2026-07-24 from docs.dynatrace.com. The others are:

- `00-dql-overview-and-index.md` - Start here: what DQL is, a one-page cheat sheet, and the index of every command and function.
- `01-dql-language-fundamentals.md` - Grail storage model, query syntax, data types and operators.
- `02-dql-commands-reference.md` - All 31 DQL commands (the pipeline stages: fetch, filter, summarize, join and the rest) with syntax, parameters and examples.
- `03-dql-functions-reference.md` - All 217 DQL functions (string, time, math, aggregation, casting and the rest) with syntax, parameters and examples.
- `04-dql-cookbook-and-best-practices.md` - Query performance practice, lookup data, worked example queries for logs, metrics, Davis problems, business events and security data, migration from SQL and Splunk, and the list of common mistakes.

---

# Part 7 - Field reference (Semantic Dictionary)

Field names are what makes a generated query actually run. Grail fields are either global (stable meaning everywhere) or defined by a data model.

## About the Semantic Dictionary

*Source: https://docs.dynatrace.com/docs/platform/semantic-dictionary*

The Semantic Dictionary defines standardized field names that are used across all types of monitoring data, such as logs, events, spans, metrics, and entities, as well as the different domain-specific data models that use these field names. This is a prerequisite for stable and robust applications and automations.

In Grail, data is organized into records, each comprising a list of fields. Fields in Grail are categorized into two main types: global and domain-specific.

Global fields maintain consistent semantics across the entire Grail product, offering standardized data references. The `Global field reference` contains this list.

Data models represent a group of fields that are tailored to distinct use cases and domains. The [Data models](https://docs.dynatrace.com/docs/semantic-dictionary/model) section contains a list of all data models that are used in Grail.

Data models can require additional fields that are unique to specific data models or problem domains and cannot be defined globally. These fields are not part of the Global field reference. Instead, they are only defined within the data model reference.

#### Stability levels

The Semantic Dictionary also employs stability levels to indicate the reliability and permanence of fields. Each documented field needs to be assigned to one of the following levels:

- (experimental) : fields that are in a testing phase and subject to potential changes or removal.
- (stable) : fields that have a confirmed and reliable status, providing a consistent foundation for data management.
- (deprecated) : fields that are no longer recommended for use and may be phased out in future releases.

These stability levels help users make informed decisions about field selection and usage, ensuring data consistency and longevity within the Grail ecosystem.

#### Contents

## Global field reference (core namespaces)

*Source: https://docs.dynatrace.com/docs/semantic-dictionary/fields*

The global reference defines 140 namespaces. The 40 namespaces below are the ones a typical query touches; the vendor and technology specific remainder (Adobe, AWS, Azure, CICS, z/OS, WebLogic and so on) is omitted. See https://docs.dynatrace.com/docs/semantic-dictionary/fields for the complete list.

The following reference contains a list of global fields that have a well defined semantic meaning in Dynatrace and can be used across different monitoring types. The fields are organized in namespaces that are separated with dots.

### Base fields

The top level fields contain generally relevant information for all events and data points.

| Attribute | Type | Description | Examples |
| --- | --- | --- | --- |
| `timestamp` | timestamp | (stable) The time (UNIX Epoch time in nanoseconds) when the event originated, typically when the source created it. If no original timestamp is available, it will be populated at ingest time and required for all events. In the case of a correlated event (for example, ITIL events), this time could be different from the event.start time, as this time represents the actual timestamp when the "update" for the event was created. | `1649822520123123123` |
| `timeframe` | record[] | (stable) The timeframe represented by a timeseries record. | |
| `start_time` | timestamp | (stable) Start time of a data point. Value is a UNIX Epoch time in nanoseconds and less than or equal to the `end_time`. | `1649822520123123123` |
| `end_time` | timestamp | (stable) End time of a data point. Value is a UNIX Epoch time in nanoseconds and greater than or equal to the `start_time`. | `1649822520123123165` |
| `duration` | duration | (stable) The difference between `start_time` and `end_time` in nanoseconds. | `42` |
| `interval` | string | (stable) Denotes the timeframe of represented by individual timeseries measurements returned by a timeseries record. | `1 min` |

### Browser

The browser namespace contains information on the browser running an application.

#### Browser fields

| Attribute | Type | Description | Examples |
| --- | --- | --- | --- |
| `browser.frame.instance_id` | uid | (experimental) A unique ID generated by RUM JavaScript to identify the browser frame. The `browser.frame.instance_id` is an 8-byte ID and hex-encoded if shown as a string. | `f76281848bd8288c` |
| `browser.frame.parent_instance_id` | uid | (experimental) A unique ID generated by RUM JavaScript to identify the browser's next-higher frame (if that frame exists and is reachable). The `browser.frame.parent_instance_id` is an 8-byte ID and hex-encoded if shown as a string. | `f76281848bd8288c` |
| `browser.tab.instance_id` | uid | (experimental) A unique ID generated by RUM JavaScript to identify the browser tab. The `browser.tab.instance_id` is an 8-byte ID and hex-encoded if shown as a string. | `f76281848bd8288c` |
| `browser.window.device_pixel_ratio` | double | (experimental) The ratio of the resolution in physical pixels to the resolution in CSS pixels for the current display device. | `1.0` |
| `browser.window.height` | long | (experimental) The browser window's inner height, in pixels. | `384` |
| `browser.window.width` | long | (experimental) The browser window's inner width, in pixels. | `2048` |

#### Browser resource fields

| Attribute | Type | Description | Examples |
| --- | --- | --- | --- |
| `browser.is_webdriver` | boolean | (resource) (experimental) If set to `true`, WebDriver controls the browser according to the `navigator.webdriver` property. | `true` |
| `browser.name` | string | (resource) (stable) The browser name. | `Chrome` |
| `browser.type` | string | (resource) (stable) The browser type. | `desktop`; `mobile`; `tablet`; `robot`; `other` |
| `browser.user_agent` | string | (resource) (stable) The full user agent string as provided by the browser in the HTTP `User-Agent` request header. | `Chrome/Version 142.0.7444.176 (Official Build) (arm64)` |
| `browser.version` | string | (resource) (stable) The browser version. | `Version 142.0.7444.176` |

### Client

The client namespace contains information on the initiator of a network connection.
When observered from the server side, and when communicating through an intermediary,
`client.ip` and `client.port` typically represent the client information behind any intermediaries (such as proxies) if it's available.

#### Client fields

| Attribute | Type | Description | Examples |
| --- | --- | --- | --- |
| `client.address` | string | (experimental) Client address - domain name if available without reverse DNS lookup; otherwise, IP address or Unix domain socket name. | `client.example.com`; `10.1.2.80`; `[local]` |
| `client.app.name` | string | (experimental) The name of the client application used to perform the request. | `MS Outlook` |
| `client.ip` | ipAddress | (experimental) The IP address of the client that makes the request. This can be IPv4 or IPv6. Tags: `sensitive-spans` `sensitive-user-events` | `194.232.104.141`; `2a01:468:1000:9::140` |
| `client.ip.is_public` | boolean | (experimental) Indicates whether IP is a public IP. | `true` |
| `client.isp` | string | (experimental) The name of the Internet Service Provider (ISP) associated with the client's IP address. | `Internet Service Provider Name` |
| `client.port` | long | (stable) Client port number. | `65123`; `80` |

### Cloud

Fields related to cloud deployments that can be used across different providers.

#### Cloud fields

Fields related to cloud deployments that can be used across different providers.

| Attribute | Type | Description | Examples |
| --- | --- | --- | --- |
| `cloud.account.id` | string | (resource) (deprecated) Deprecated in favor of cloud specific fields, such as aws.account.id, azure.subscription, gcp.project.id, etc. | `111111111111`; `opentelemetry` |
| `cloud.availability_zone` | string | (resource) (deprecated) Deprecated in favor of cloud specific fields, such as aws.availability_zone, azure.availability_zones, gcp.zone, etc. | `us-east-1a` |
| `cloud.platform` | string | (resource) (deprecated) Deprecated, no replacement available.  | `alibaba_cloud_ecs` |
| `cloud.provider` | string | (resource) (stable) Name of the cloud provider. | `alibaba_cloud` |
| `cloud.region` | string | (resource) (deprecated) Deprecated in favor of cloud specific fields, such as aws.region, azure.location, gcp.region, etc. | `us-east-1` |
| `cloud.resource_id` | string | (resource) (deprecated) Deprecated in favor of cloud specific fields, such as aws.arn, azure.resource.id, gcp.resource.name, etc. | `arn:aws:lambda:REGION:ACCOUNT_ID:function:my-function`; `//run.googleapis.com/projects/PROJECT_ID/locations/LOCATION_ID/services/SERVICE_ID`; `/subscriptions/<SUBSCIPTION_GUID>/resourceGroups/<RG>/providers/Microsoft.Web/sites/<FUNCAPP>/functions/<FUNC>` |

1The prefix of the service matches the one specified in `cloud.provider`.

`cloud.platform` MUST be one of the following:

| Value | Description | Display name |
| --- | --- | --- |
| `alibaba_cloud_ecs` | Alibaba Cloud Elastic Compute Service | Alibaba Cloud ECS |
| `alibaba_cloud_fc` | Alibaba Cloud Function Compute | Alibaba Cloud FC |
| `alibaba_cloud_openshift` | Red Hat OpenShift on Alibaba Cloud | Alibaba Cloud OpenShift |
| `aws_app_runner` | AWS App Runner | AWS App Runner |
| `aws_ec2` | AWS Elastic Compute Cloud | AWS EC2 |
| `aws_ecs` | AWS Elastic Container Service | AWS ECS |
| `aws_eks` | AWS Elastic Kubernetes Service | AWS EKS |
| `aws_elastic_beanstalk` | AWS Elastic Beanstalk | AWS Elastic Beanstalk |
| `aws_lambda` | AWS Lambda | AWS Lambda |
| `aws_openshift` | Red Hat OpenShift on AWS (ROSA) | AWS OpenShift |
| `azure_aks` | Azure Kubernetes Service | Azure AKS |
| `azure_app_service` | Azure App Service | Azure App Service |
| `azure_container_instances` | Azure Container Instances | Azure Container Instances |
| `azure_functions` | Azure Functions | Azure Functions |
| `azure_openshift` | Azure Red Hat OpenShift | Azure OpenShift |
| `azure_vm` | Azure Virtual Machines | Azure VMs |
| `gcp_app_engine` | Google Cloud App Engine (GAE) | GCP App Engine |
| `gcp_cloud_functions` | Google Cloud Functions (GCF) | GCP Cloud Functions |
| `gcp_cloud_run` | Google Cloud Run | GCP Cloud Run |
| `gcp_compute_engine` | Google Cloud Compute Engine (GCE) | GCP Compute Engine |
| `gcp_kubernetes_engine` | Google Cloud Kubernetes Engine (GKE) | GCP GKE |
| `gcp_openshift` | Red Hat OpenShift on Google Cloud | GCP OpenShift |
| `ibm_cloud_openshift` | Red Hat OpenShift on IBM Cloud | IBM Cloud OpenShift |
| `tencent_cloud_cvm` | Tencent Cloud Cloud Virtual Machine (CVM) | Tencent Cloud CVM |
| `tencent_cloud_eks` | Tencent Cloud Elastic Kubernetes Service (EKS) | Tencent Cloud EKS |
| `tencent_cloud_scf` | Tencent Cloud Serverless Cloud Function (SCF) | Tencent Cloud SCF |

`cloud.provider` has the following list of well-known values. If one of them applies, then the respective value MUST be used, otherwise a custom value MAY be used.

| Value | Description | Display name |
| --- | --- | --- |
| `alibaba_cloud` | Alibaba Cloud | Alibaba Cloud |
| `aws` | Amazon Web Services | AWS |
| `azure` | Microsoft Azure | Azure |
| `gcp` | Google Cloud Platform | GCP |
| `heroku` | Heroku Platform as a Service | Heroku |
| `ibm_cloud` | IBM Cloud | IBM Cloud |
| `tencent_cloud` | Tencent Cloud | Tencent Cloud |

#### Cloud target span fields

The `cloud.target` group provides information on the entity targeted by outgoing requests.

| Attribute | Type | Description | Examples |
| --- | --- | --- | --- |
| `cloud.target.account.id` | string | (experimental) The cloud account ID used to access a cloud resource. | `111111111111`; `984398786124` |
| `cloud.target.provider` | string | (experimental) Name of the cloud provider. | `alibaba_cloud` |
| `cloud.target.region` | string | (experimental) Identifier of the cloud vendor's data center geographic region. | `us-east-1` |
| `cloud.target.resource_id` | string | (experimental) Cloud provider-specific native identifier of the accessed cloud resource (for example, an ARN on AWS, a fully qualified resource ID on Azure, or a complete resource name on GCP). If the value is not directly extractable for instrumentation, it can be constructed from its components. | `arn:aws:lambda:REGION:ACCOUNT_ID:function:my-function`; `//run.googleapis.com/projects/PROJECT_ID/locations/LOCATION_ID/services/SERVICE_ID`; `/subscriptions/<SUBSCIPTION_GUID>/resourceGroups/<RG>/providers/Microsoft.Web/sites/<FUNCAPP>/functions/<FUNC>` |

`cloud.target.provider` has the following list of well-known values. If one of them applies, then the respective value MUST be used, otherwise a custom value MAY be used.

| Value | Description | Display name |
| --- | --- | --- |
| `alibaba_cloud` | Alibaba Cloud | Alibaba Cloud |
| `aws` | Amazon Web Services | AWS |
| `azure` | Microsoft Azure | Azure |
| `gcp` | Google Cloud Platform | GCP |
| `heroku` | Heroku Platform as a Service | Heroku |
| `ibm_cloud` | IBM Cloud | IBM Cloud |
| `tencent_cloud` | Tencent Cloud | Tencent Cloud |

#### Cloud origin span fields

The `cloud.origin` group provides information on the entity from which incoming requests originate.

| Attribute | Type | Description | Examples |
| --- | --- | --- | --- |
| `cloud.origin.account.id` | string | (experimental) The cloud account ID used to access a cloud resource. | `111111111111`; `984398786124` |
| `cloud.origin.provider` | string | (experimental) Name of the cloud provider. | `alibaba_cloud` |
| `cloud.origin.region` | string | (experimental) Identifier of the cloud vendor's data center geographic region. | `us-east-1` |
| `cloud.origin.resource_id` | string | (experimental) Cloud provider-specific native identifier of the accessed cloud resource (for example, an ARN on AWS, a fully qualified resource ID on Azure, or a complete resource name on GCP). If the value is not directly extractable for instrumentation, it can be constructed from its components. | `arn:aws:lambda:REGION:ACCOUNT_ID:function:my-function`; `//run.googleapis.com/projects/PROJECT_ID/locations/LOCATION_ID/services/SERVICE_ID`; `/subscriptions/<SUBSCIPTION_GUID>/resourceGroups/<RG>/providers/Microsoft.Web/sites/<FUNCAPP>/functions/<FUNC>` |

`cloud.origin.provider` has the following list of well-known values. If one of them applies, then the respective value MUST be used, otherwise a custom value MAY be used.

| Value | Description | Display name |
| --- | --- | --- |
| `alibaba_cloud` | Alibaba Cloud | Alibaba Cloud |
| `aws` | Amazon Web Services | AWS |
| `azure` | Microsoft Azure | Azure |
| `gcp` | Google Cloud Platform | GCP |
| `heroku` | Heroku Platform as a Service | Heroku |
| `ibm_cloud` | IBM Cloud | IBM Cloud |
| `tencent_cloud` | Tencent Cloud | Tencent Cloud |

### Container

#### Container fields

| Attribute | Type | Description | Examples |
| --- | --- | --- | --- |
| `container.id` | string | (resource) (experimental) Container ID. Usually a UUID, as for example used to [identify Docker containers﻿](https://docs.docker.com/engine/containers/run/#container-identification). The UUID might be abbreviated. | `a3bf90e006b2` |
| `container.image.digest` | string | (resource) (experimental) Immutable SHA‑256 hash of an image that uniquely identifies the exact image content in a registry. | `sha256:aa1ed41571fa937da61b5bcd7cf842981c7f026b516c18655bc2f3a9362b1fa5` |
| `container.image.name` | string | (resource) (experimental) Name of the image the container was built on. | `gcr.io/opentelemetry/operator` |
| `container.image.version` | string | (resource) (experimental) | `0.1` |
| `container.name` | string | (resource) (experimental) Container name used by container runtime. | `opentelemetry-autoconf` |
| `container.runtime.name` | string | (resource) (experimental) Runtime used to run the container. | `cri-o` |

### Database

#### Database fields

| Attribute | Type | Description | Examples |
| --- | --- | --- | --- |
| `db.affected_item_count` | long | (experimental) The number of items (rows, documents,…) affected. | `32` |
| `db.collection.name` | string | (stable) The name of a collection (table, container) within the database. | `customers`; `public.users` |
| `db.connection_string` | string | (experimental) The connection string for a database connection. Tags: `sensitive-spans` | `jdbc:dynamodb:Access Key=XXX;Secret Key=XXX;Domain=amazonaws.com;Region` |
| `db.cosmosdb.request_charge` | double | (experimental) The cost of the request in [Azure Cosmos DB request units (RU)﻿](https://learn.microsoft.com/en-us/azure/cosmos-db/request-units). | `4.95`; `2.0` |
| `db.dynamodb.table_names` | string[] | (experimental) The list of tables the request targets. | `['Cats', 'Dogs']` |
| `db.namespace` | string | (stable) The name of the database, fully qualified within the server address and port. | `customers`; `test.users` |
| `db.operation.name` | string | (stable) The name of the operation or command executed, for example the MongoDB command name, SQL keyword, Redis command name,…  | `drop`; `findAndModify`; `SELECT`; `PREPARE`; `GetItem`; `set`; `LPUSH`; `mutateIn`; `ReadItems` |
| `db.query.parameters` | record[] | (experimental) The query parameters used in db.query.text represented as a key and value map. For database systems without named keys, the map key is the string representation of the index starting with 0. Several database requests may get aggregated into a single span. Each entry in the array holds the bind parameters for one database request. Tags: `sensitive-spans` | `[{'name': 'paul', 'age': '23'}, {'name': 'mary', 'age': '32'}]`; `[{'0': 'paul', '1': '23'}, {'0': 'mary', '1': '32'}]` |
| `db.query.text` | string | (stable) The database query being executed.  | `SELECT * FROM wuser_table`; `SET mykey "WuValue"` |
| `db.result.duration_max` | duration | (experimental) The maximum duration in nanoseconds used for fetching the result. | `345` |
| `db.result.duration_min` | duration | (experimental) The minimum duration in nanoseconds used for fetching the result. | `123` |
| `db.result.duration_sum` | duration | (experimental) The total duration in nanoseconds used for fetching the result. | `234` |
| `db.result.exception_count` | long | (experimental) The number of exceptions encountered while fetching the result. | `2` |
| `db.result.execution_count` | long | (experimental) The number of operations executed on the result (for example, fetches from SQL result set, MongoDB cursor operations). | `12` |
| `db.result.fetch_size` | long | (experimental) The number of items requested in fetching query results. | `12` |
| `db.result.roundtrip_count` | long | (experimental) The number of round-trips triggered by fetching the result. | `2` |
| `db.system` | string | (experimental) An identifier for the database management system (DBMS) product being used. See below for a list of well-known identifiers. | `mongodb`; `mysql` |

1Depending on the data provided on ingest, this attribute may be derived by e.g., parsing `db.query.text`. Parsing might fail, or the result might be inaccurate.

2The value may be sanitized to exclude sensitive information.

`db.system` has the following list of well-known values. If one of them applies, then the respective value MUST be used, otherwise a custom value MAY be used.

| Value | Description | Display name |
| --- | --- | --- |
| `adabas` | Adabas (Adaptable Database System) | Adabas |
| `amazon-documentdb` | Amazon DocumentDB | DocumentDB |
| `aurora-mysql` | Amazon Aurora MySQL | Aurora MySQL |
| `aurora-postgresql` | Amazon Aurora PostgreSQL | Aurora PostgreSQL |
| `cache` | InterSystems Caché | InterSystems Caché |
| `cassandra` | Apache Cassandra | Cassandra |
| `clickhouse` | ClickHouse | ClickHouse |
| `cloudscape` | Cloudscape | Cloudscape |
| `cockroachdb` | CockroachDB | CockroachDB |
| `coldfusion` | ColdFusion IMQ | ColdFusion IMQ |
| `cosmosdb` | Microsoft Azure Cosmos DB | Cosmos DB |
| `couchbase` | Couchbase | Couchbase |
| `couchdb` | CouchDB | CouchDB |
| `databricks` | Databricks Data Platform | Databricks Data Platform |
| `db2` | IBM Db2 | IBM Db2 |
| `derby` | Apache Derby | Derby |
| `dl/i` | IBM DL/I | IBM DL/I |
| `dynamodb` | Amazon DynamoDB | DynamoDB |
| `edb` | EnterpriseDB | EnterpriseDB |
| `elasticsearch` | Elasticsearch | Elasticsearch |
| `filemaker` | FileMaker | FileMaker |
| `firebird` | Firebird | Firebird |
| `firstsql` | FirstSQL | FirstSQL |
| `geode` | Apache Geode | Geode |
| `h2` | H2 | H2 |
| `hanadb` | SAP HANA | SAP HANA |
| `hbase` | Apache HBase | HBase |
| `hive` | Apache Hive | Hive |
| `hsqldb` | HyperSQL DataBase | HSQLDB |
| `informix` | Informix | Informix |
| `ingres` | Ingres | Ingres |
| `instantdb` | InstantDB | InstantDB |
| `interbase` | InterBase | InterBase |
| `keyspaces-cassandra` | Amazon Keyspaces for Apache Cassandra | Keyspaces |
| `mariadb` | MariaDB | MariaDB |
| `maxdb` | SAP MaxDB | SAP MaxDB |
| `memcached` | Memcached | Memcached |
| `mongodb` | MongoDB | MongoDB |
| `mssql` | Microsoft SQL Server | SQL Server |
| `mssqlcompact` | Microsoft SQL Server Compact | SQL Server Compact |
| `mysql` | MySQL | MySQL |
| `neo4j` | Neo4j | Neo4j |
| `neptune` | Amazon Neptune | Neptune |
| `netezza` | Netezza | Netezza |
| `opensearch` | OpenSearch | OpenSearch |
| `oracle` | Oracle Database | Oracle |
| `other_sql` | Some other SQL database. Fallback only. See notes. | Other SQL |
| `pervasive` | Pervasive PSQL | Pervasive PSQL |
| `phoenix` | Apache Phoenix | Apache Phoenix |
| `pointbase` | PointBase | PointBase |
| `postgresql` | PostgreSQL | PostgreSQL |
| `progress` | Progress Database | Progress |
| `redis` | Redis | Redis |
| `redshift` | Amazon Redshift | Redshift |
| `snowflake` | Snowflake Data Platform | Snowflake Data Platform |
| `spanner` | Cloud Spanner | Cloud Spanner |
| `sqlite` | SQLite | SQLite |
| `sybase` | Sybase | Sybase |
| `teradata` | Teradata | Teradata |
| `valkey` | Valkey | Valkey |
| `vertica` | Vertica | Vertica |

### Device

The device namespace contains information on the device running an application. This should only be used for end-user devices or devices outside of a private infrastructure. In line with the naming conventions and guidelines, we are in this case adhering to the emerging Open Telemetry convention around this, with some additions.

#### Device fields

| Attribute | Type | Description | Examples |
| --- | --- | --- | --- |
| `device.battery.level` | long | (experimental) The device's battery level in the range 0% (discharged) to 100% (fully charged). | `100` |
| `device.orientation` | string | (experimental) The device orientation. | `landscape` |

`device.orientation` MUST be one of the following:

| Value | Description | Display name |
| --- | --- | --- |
| `landscape` | The device was in landscape mode. | Landscape |
| `portrait` | The device was in portrait mode. | Portrait |

#### Device resource fields

| Attribute | Type | Description | Examples |
| --- | --- | --- | --- |
| `device.is_rooted` | boolean | (resource) (experimental) If set to `true`, the device is rooted or jailbroken. | `false` |
| `device.manufacturer` | string | (resource) (experimental) The device manufacturer. | `Apple` |
| `device.model.identifier` | string | (resource) (experimental) The device model identifier. | `iPhone 17 Max Pro` |
| `device.screen.height` | long | (resource) (experimental) The device's screen height in its natural orientation. | `1152` |
| `device.screen.width` | long | (resource) (experimental) The device's screen width in its natural orientation. | `2048` |

### Dynatrace OneAgent metadata

#### Dynatrace OneAgent metadata fields

Metadata of the OneAgent module that reported a signal. These attributes are what one would also see in [OneAgent Health](https://docs.dynatrace.com/docs/ingest-from/dynatrace-oneagent/oneagent-health).

| Attribute | Type | Description | Examples |
| --- | --- | --- | --- |
| `dt.agent.installer_version` | string | (resource) (experimental) OneAgent installer version. | `1.333.0.20260126-132010` |
| `dt.agent.live_debugger.enabled` | boolean | (resource) (experimental) Indicates whether live debugging is enabled on this OneAgent. | `false` |
| `dt.agent.module.deployment.__key__` | string | (resource) (experimental) Deployment properties of the OneAgent module. `__key__` is populated with the deployment property name, for example, `dt.agent.module.deployment.orchestration_tech`. | `Operator-activegate`; `Operator-classic_fullstack`; `Operator-cloud_native_fullstack` |
| `dt.agent.module.deployment.fips` | boolean | (resource) (experimental) True if FIPS deployment mode is enabled for the OneAgent module. | `false` |
| `dt.agent.module.deployment.standalone` | boolean | (resource) (experimental) Indicates whether the OneAgent module is running in standalone deployment mode, without a full-stack OS-layer OneAgent present on the underlying host. When true, the OneAgent module is operating independently of a host-level OneAgent. | `false` |
| `dt.agent.module.first_seen` | timestamp | (resource) (experimental) Timestamp when the OneAgent module first made contact and was registered. | `1771494246779`; `1771844752` |
| `dt.agent.module.health` | string | (resource) (experimental) Health status of the OneAgent module. | `CRITICAL` |
| `dt.agent.module.id` | uid | (resource) (stable) OneAgent module ID. | `031f613871fab0b4`; `fc3cd1bb276f0bed` |
| `dt.agent.module.injection_mode` | string | (resource) (experimental) Injection Mode of the OneAgent module. | `INJECTION_MODE_AUTO_INJECTED` |
| `dt.agent.module.issues` | record[] | (resource) (experimental) List of issue objects detected for the OneAgent module. Each object contains the issue and severity level (CRITICAL, WARNING, or INFO). | `[{'issue': 'QUOTA_OS_EXCEEDED', 'severity': 'CRITICAL'}, {'issue': 'OSI_ID_CLASH', 'severity': 'CRITICAL'}]`; `[{'issue': 'VERSION_TOO_OLD', 'severity': 'WARNING'}, {'issue': 'INSTALLER_VERSION_BAD', 'severity': 'WARNING'}]`; `[{'issue': 'AGENT_OUTDATED', 'severity': 'INFO'}]` |
| `dt.agent.module.name` | string | (resource) (experimental) Name of a specific OneAgent module. | `oneagentloganalytics`; `java-agent1-WebService-6-IG-48` |
| `dt.agent.module.parent_id` | uid | (resource) (stable) OneAgent parent module ID, in case this is a so-called sub-agent. | `ea89eef5db8b85a9` |
| `dt.agent.module.startup_timestamp` | timestamp | (resource) (experimental) Timestamp when the OneAgent module was started up. Note that this is not necessarily the same as `dt.agent.module.first_seen` (for example, if the agent is unable to register for some time). | `1771494246779`; `1771844752` |
| `dt.agent.module.type` | string | (resource) (stable) OneAgent module type. | `apache` |
| `dt.agent.module.version` | string | (resource) (stable) OneAgent full module version. | `1.269.17.20221117-132428` |
| `dt.agent.module.version_short` | string | (resource) (experimental) OneAgent short module version, to be expected only on record types where `dt.agent.module.version`'s cardinality would be a problem. | `1.269` |
| `dt.agent.monitoring_mode` | string | (resource) (experimental) Monitoring Mode in which the OneAgent module operates. | `DISCOVERY` |

`dt.agent.module.health` MUST be one of the following:

| Value | Description | Display name |
| --- | --- | --- |
| `CRITICAL` | The OneAgent module has critical issues that need immediate attention to ensure proper functionality. | Critical |
| `HEALTHY` | The OneAgent module is functioning properly without any detected issues. | Healthy |
| `INFO` | The OneAgent module has informational messages that may require attention. | Info |
| `WARNING` | The OneAgent module has warnings that indicate potential issues that should be investigated. | Warning |

`dt.agent.module.injection_mode` MUST be one of the following:

| Value | Description | Display name |
| --- | --- | --- |
| `INJECTION_MODE_AUTO_INJECTED` | The OneAgent module was automatically injected into the application/process. | Auto |
| `INJECTION_MODE_MANUALLY_INJECTED` | The OneAgent module was manually injected or installed, requiring explicit user configuration or deployment. | Manual |
| `INJECTION_MODE_UNKNOWN` | The injection mode is not known or not determined yet. This is the default/fallback value. | Unknown |

`dt.agent.module.type` has the following list of well-known values. If one of them applies, then the respective value MUST be used, otherwise a custom value MAY be used.

| Value | Description | Display name |
| --- | --- | --- |
| `apache` | apache | Apache |
| `dotnet` | dotnet | .NET |
| `dumpproc` | dumpproc | Dump Process |
| `extensions` | extensions | Extensions |
| `go` | go | Go |
| `iis` | iis | IIS |
| `java` | java | Java |
| `log_analytics` | log_analytics | Log Analytics |
| `net` | net | .NET Framework |
| `nettracer` | nettracer | Network Tracer |
| `nginx` | nginx | NGINX |
| `nodejs` | nodejs | Node.js |
| `opentracingnative` | opentracingnative | OpenTracing Native |
| `os` | os | OS |
| `php` | php | PHP |
| `plugin` | plugin | Plugin |
| `process` | process | Process |
| `python` | python | Python |
| `remote_plugin` | remote_plugin | Remote Plugin |
| `ruby` | ruby | Ruby |
| `sdk` | sdk | SDK |
| `support` | support | Support |
| `updater` | updater | Updater |
| `varnish` | varnish | Varnish |
| `wsmb` | wsmb | WSMB |
| `z` | z_ | z/OS |

`dt.agent.monitoring_mode` MUST be one of the following:

| Value | Description | Display name |
| --- | --- | --- |
| `DISCOVERY` | Discovery monitoring mode provides basic metrics enabling you to discover your hosts and processes and learn the potential to extend your monitoring. | Discovery |
| `FULL_STACK` | Full stack monitoring mode includes application performance, user experience data, code-level visbility and PurePath insights, as well as everything that is included in Infrastructure monitoring mode. | Full Stack |
| `INFRASTRUCTURE` | Infrastructure monitoring mode includes topology discovery, detailed health and performance monitoring of your host, and enables Network monitoring, Log monitoring and Extensions. | Infrastructure |

### Davis metadata

Some attributes are used in the context of the Davis engine.

#### Davis metadata fields

These fields can be set by Davis routines.

| Attribute | Type | Description | Examples |
| --- | --- | --- | --- |
| `dt.davis.anomaly_detection.alert` | long | (stable) Boolean time series of 0 and 1 showing whether a single timespan was alerted due to continuous violations. | |
| `dt.davis.anomaly_detection.anomaly` | long | (stable) Boolean timeseries of 0 and 1 showing whether a single timespan is outside the normal value range and therefore considered as abnormal. | |
| `dt.davis.anomaly_detection.lower` | long | (stable) The lower value range limit where any value below this point is considered abnormal. | |
| `dt.davis.anomaly_detection.upper` | long | (stable) The upper value range limit where any value above this point is considered abnormal. | |
| `dt.davis.forecast.lower` | long | (stable) The lower bound of the prediction interval of a given metric forecast. | |
| `dt.davis.forecast.point` | long | (stable) The point value of a metric forecast. | |
| `dt.davis.forecast.upper` | long | (stable) The upper bound of the prediction interval of a given metric forecast. | |

### Dynatrace enrichment

The `dt.enrichment` namespace contains fields related to Dynatrace apps and app functions that are used for security intelligence enrichment execution.

#### Dynatrace enrichment fields

| Attribute | Type | Description | Examples |
| --- | --- | --- | --- |
| `dt.enrichment.duration` | duration | (experimental) The duration of the enrichment execution in nanoseconds. | `4000000000` |
| `dt.enrichment.integration.connection.id` | string | (experimental) The identifier of the connection settings object used to execute the enrichment. The connection settings object ID refers to the connection in the settings section of the integration app. | `vu9U3hXa3q0AAAABACNhcHA6ZHluYXRyYWNlLmFidXNlaXBkYjpjb25uZWN0aW9ucwAGdGVuYW50AAZ0ZW5hbnQAJDA0NzY2OTJhLTIzMDItMzdhOS05MTk5LTc1ZWI3M2MzNjYwMr7vVN4V2t6t` |
| `dt.enrichment.integration.id` | string | (experimental) The unique application identifier of the integration app that provided the enrichment functionality. Dynatrace apps are prefixed with 'dynatrace.', custom apps are prefixed with 'my.'. | `dynatrace.abuseipdb`; `dynatrace.virustotal` |
| `dt.enrichment.integration.method.id` | string | (experimental) The integration method ID of the integration app used to execute the enrichment. | `check-ip`; `enrich-observable` |
| `dt.enrichment.result.is_cached` | boolean | (experimental) Indicates whether the enrichment execution result was retrieved from the cache. | `true`; `false` |

### Dynatrace Entity ID

The Dynatrace OneAgent associates monitoring data with a so called Monitored Entity ID (ME ID). On OneAgent monitored environments,
whenever ME IDs are accessible within the monitored system they should be used to enrich monitoring data to facilitate correlations with
data primarily addressed through ME IDs coming from other channels.

The structure for keys that signify entity IDs is `dt.entity.{type of entity}`.
The value associated with such a key must be valid Dynatrace entity identifier
(see [Monitored entities API](https://docs.dynatrace.com/docs/dynatrace-api/environment-api/entity-v2)).

To allow linking Entity IDs across various different monitoring artifacts (logs, metrics, etc.), all string representations of Entity IDs are required to follow a canonical form, which for all current entities is defined as `PREFIX-0123456789ABCDEF`.

Consumers should treat the token as an opaque value and must not infer any semantics on the ID itself.
Producers need to match the Entity ID that is being returned by Dynatrace Entity API verbatim.

Producers of string representation must treat the string as if it was parsed case-sensitively, even though some parts of the product may be more lenient.
The structure of the entity ID is currently as follows: `<ID-NAMESPACE>-<16-digit-hex-string>`. The `<ID-NAMESPACE>` is type specific but cannot be used to determine the actual entity type reliably, especially in cases of `CUSTOM_DEVICE`. The `<16-digit-hex-string>` needs to be zero-padded (prefix) to a length of 16 digits and must use upper case letters `A-F`.

Current entity IDs in cannonical form can be represented structurally with the following regular expression: `[A-Z][A-Z_]*-[0-9A-F]{16}`.

Additional characters or changes in the format may happen in the future but will not invalidate existing IDs or ID generation rules.

When adding a name to an entity ID via the Grail function `entityName`, by default, the name of the respective entity will be represented as `dt.entity.{type of entity}.name`. Similarly, further entity attributes can be added via the Grail function `entityAttr`, resulting in additional field(s) following the naming convention `dt.entity.{type of entity}.{name of attribute}`.

Fields enriched with signal data containing entity IDs that refer to classic entities are deprecated and will be removed in the future; use `Smartscape IDs` instead.

#### Dynatrace Entity ID fields

| Attribute | Type | Description | Examples |
| --- | --- | --- | --- |
| `dt.entity.application` | string | (resource) **(deprecated) This field is deprecated and will be removed in the future. Use `dt.smartscape.frontend` instead.**The ME ID of a web application. Tags: `entity-id` | `APPLICATION-DC92E74A7A844E6E` |
| `dt.entity.aws_availability_zone` | string | (resource) **(deprecated) This field is deprecated and will be removed in the future. Use `dt.smartscape.aws_availability_zone` instead.**An entity ID of an entity of type AWS_AVAILABILITY_ZONE Tags: `entity-id` | `AWS_AVAILABILITY_ZONE-6000A4E2BD2AB971` |
| `dt.entity.azure_region` | string | (resource) **(deprecated) This field is deprecated and will be removed in the future. Use `dt.smartscape.microsoft_resources_locations` instead.**An entity ID of an entity of type AZURE_REGION Tags: `entity-id` | `AZURE_REGION-0DD5C79E4034F0AA` |
| `dt.entity.azure_vm` | string | (resource) **(deprecated) This field is deprecated and will be removed in the future. Use `dt.smartscape.microsoft_compute_virtualmachines` instead.**An entity ID of an entity of type AZURE_VM Tags: `entity-id` | `AZURE_VM-326478B733D6CFB0` |
| `dt.entity.cloud_application` | string | (resource) **(deprecated) This field is deprecated and will be removed in the future. Use `dt.smartscape.k8s_deployment` instead.**An entity ID of an entity of type CLOUD_APPLICATION. Tags: `entity-id` | `CLOUD_APPLICATION-3AB5BBF3E09A7942` |
| `dt.entity.cloud_application_instance` | string | (resource) **(deprecated) This field is deprecated and will be removed in the future. Use `dt.smartscape.k8s_pod` instead.**An entity ID of an entity of type CLOUD_APPLICATION_INSTANCE. Tags: `entity-id` | `CLOUD_APPLICATION_INSTANCE-E0D8F94D9065F24F` |
| `dt.entity.cloud_application_namespace` | string | (resource) **(deprecated) This field is deprecated and will be removed in the future. Use `dt.smartscape.k8s_namespace` instead.**An entity ID of an entity of type CLOUD_APPLICATION_NAMESPACE. A CLOUD_APPLICATION_NAMESPACE is a Kubernetes namespace. Tags: `entity-id` | `CLOUD_APPLICATION_NAMESPACE-C61324AA70F57BCB` |
| `dt.entity.container_group` | string | (resource) **(deprecated) This field is deprecated and will be removed in the future. Note that there is no replacement for container groups in Smartscape.**An entity ID of an entity of type CONTAINER_GROUP. Tags: `entity-id` | `CONTAINER_GROUP-7C2B1C24FFB288CB` |
| `dt.entity.container_group_instance` | string | (resource) **(deprecated) This field is deprecated and will be removed in the future. Use `dt.smartscape.container` instead.**An entity ID of an entity of type CONTAINER_GROUP_INSTANCE. Tags: `entity-id` | `CONTAINER_GROUP_INSTANCE-F4A1347110826781` |
| `dt.entity.custom_application` | string | (resource) **(deprecated) This field is deprecated and will be removed in the future. Use `dt.smartscape.frontend` instead.**The ME ID of a custom application. Tags: `entity-id` | `CUSTOM_APPLICATION-343A92501A51F286` |
| `dt.entity.custom_device` | string | (resource) **(deprecated) This field is deprecated and will be removed in the future. Use `dt.smartscape.custom_<type>` or `dt.smartscape.ext_<type>` instead. Note that `<type>` represents the type of the custom device.**An entity ID of an entity of type CUSTOM_DEVICE. Tags: `entity-id` | `CUSTOM_DEVICE-E0D8F94D9065F24F` |
| `dt.entity.device_application` | string | (resource) **(deprecated) This field is deprecated and will be removed in the future. Use `dt.smartscape.frontend` instead.**The ME ID of a device application. | `DEVICE_APPLICATION-EA8A8751A60D5BCE8` |
| `dt.entity.disk` | string | (resource) **(deprecated) This field is deprecated and will be removed in the future. Use `dt.smartscape.disk` instead.**An entity ID of an entity of type DISK Tags: `entity-id` | `DISK-5472CBC1ED0981D6` |
| `dt.entity.ec2_instance` | string | (resource) **(deprecated) This field is deprecated and will be removed in the future. Use `dt.smartscape.aws_ec2_instance` instead.**An entity ID of an entity of type EC2_INSTANCE Tags: `entity-id` | `EC2_INSTANCE-0004DD30F142D18C` |
| `dt.entity.external_synthetic_test` | string | (resource) **(deprecated) This field is deprecated and will be removed in the future.**An entity ID of an entity of type EXTERNAL_SYNTHETIC_TEST. Tags: `entity-id` | `EXTERNAL_SYNTHETIC_TEST-A140F3B85BCCBD1A` |
| `dt.entity.external_synthetic_test_step` | string | (resource) **(deprecated) This field is deprecated and will be removed in the future.**An entity ID of an entity of type EXTERNAL_SYNTHETIC_TEST_STEP. Tags: `entity-id` | `EXTERNAL_SYNTHETIC_TEST_STEP-A140F3B85BCCBD1A` |
| `dt.entity.gcp_zone` | string | (resource) **(deprecated) This field is deprecated and will be removed in the future. Use `dt.smartscape.gcp_zone` instead.**An entity ID of an entity of type GCP_ZONE Tags: `entity-id` | `GCP_ZONE-3699CB75E19C8505` |
| `dt.entity.host` | string | (resource) **(deprecated) This field is deprecated and will be removed in the future. Use `dt.smartscape.host` instead.**An entity ID of an entity of type HOST. Tags: `entity-id` | `HOST-E0D8F94D9065F24F` |
| `dt.entity.host_group` | string | (resource) **(deprecated) This field is deprecated and will be removed in the future. Use `dt.host_group.id` instead. Note that `dt.host_group.id` represents the host group name, not the entity ID, as there is no entity of type HOST_GROUP in Smartscape.**An entity ID of an entity of type HOST_GROUP. Tags: `entity-id` | `HOST_GROUP-E7FBBCF7B1467174` |
| `dt.entity.http_check` | string | (resource) **(deprecated) This field is deprecated and will be removed in the future. Use `dt.smartscape.http_monitor` instead.**An entity ID of an entity of type HTTP_CHECK. Tags: `entity-id` | `HTTP_CHECK-A140F3B85BCCBD1A` |
| `dt.entity.http_check_step` | string | (resource) **(deprecated) This field is deprecated and will be removed in the future. Use `dt.smartscape.http_monitor_step` instead.**An entity ID of an entity of type HTTP_CHECK_STEP. Tags: `entity-id` | `HTTP_CHECK_STEP-A140F3B85BCCBD1A` |
| `dt.entity.kubernetes_cluster` | string | (resource) **(deprecated) This field is deprecated and will be removed in the future. Use `dt.smartscape.k8s_cluster` instead.**An entity ID of an entity of type KUBERNETES_CLUSTER. Tags: `entity-id` | `KUBERNETES_CLUSTER-E0D8F94D9065F24F` |
| `dt.entity.kubernetes_node` | string | (resource) **(deprecated) This field is deprecated and will be removed in the future. Use `dt.smartscape.k8s_node` instead.**An entity ID of an entity of type KUBERNETES_NODE. Tags: `entity-id` | `KUBERNETES_NODE-874C66B68CE15070` |
| `dt.entity.kubernetes_service` | string | (resource) **(deprecated) This field is deprecated and will be removed in the future. Use `dt.smartscape.k8s_service` instead.**An entity ID of an entity of type KUBERNETES_SERVICE. Tags: `entity-id` | `KUBERNETES_SERVICE-FE6E75BB9DF02347` |
| `dt.entity.mobile_application` | string | (resource) **(deprecated) This field is deprecated and will be removed in the future. Use `dt.smartscape.frontend` instead.**The ME ID of a mobile application. Tags: `entity-id` | `MOBILE_APPLICATION-E8A8751A60D5BCE8` |
| `dt.entity.multiprotocol_monitor` | string | (resource) **(deprecated) This field is deprecated and will be removed in the future. Use `dt.smartscape.network_availability_monitor` instead.**An entity ID of an entity of type MULTIPROTOCOL_MONITOR. Tags: `entity-id` | `MULTIPROTOCOL_MONITOR-A140F3B85BCCBD1A` |
| `dt.entity.network_interface` | string | (resource) **(deprecated) This field is deprecated and will be removed in the future. Use `dt.smartscape.network_interface` instead.**An entity ID of an entity of type NETWORK_INTERFACE Tags: `entity-id` | `NETWORK_INTERFACE-FC7B4A5937FC125C` |
| `dt.entity.process_group` | string | (resource) **(deprecated) This field is deprecated and will be removed in the future. Use `dt.process_group.id` or `dt.process_group.detected_name` instead. Note that there is no entity type PROCESS_GROUP in Smartscape, so `dt.process_group.id` exists only for compatibility. Preferably use `dt.process_group.detected_name` to identify process groups.**An entity ID of an entity of type PROCESS_GROUP. Tags: `entity-id` | `PROCESS_GROUP-E0D8F94D9065F24F` |
| `dt.entity.process_group_instance` | string | (resource) **(deprecated) This field is deprecated and will be removed in the future. Use `dt.smartscape.process` instead.**An entity ID of an entity of type PROCESS_GROUP_INSTANCE. Tags: `entity-id` | `PROCESS_GROUP_INSTANCE-E0D8F94D9065F24F` |
| `dt.entity.service` | string | (resource) **(deprecated) This field is deprecated and will be removed in the future. Use `dt.smartscape.service` instead.**An entity ID of an entity of type SERVICE. Tags: `entity-id` | `SERVICE-57EC3CFC1FE72449` |
| `dt.entity.service_method` | string | (resource) **(deprecated) This field is deprecated and will be removed in the future. Note that there is no replacement for service methods in Smartscape.**An entity ID of an entity of type SERVICE_METHOD. Tags: `entity-id` | `SERVICE_METHOD-659B35CA9AAC96C1` |
| `dt.entity.service_method_group` | string | (resource) **(deprecated) This field is deprecated and will be removed in the future. Note that there is no replacement for service method groups in Smartscape.**An entity ID of an entity of type SERVICE_METHOD_GROUP. Tags: `entity-id` | `SERVICE_METHOD_GROUP-02000E1DB1CDAF9F` |
| `dt.entity.software_component` | string | (resource) **(deprecated) This field is deprecated and will be removed in the future.**An entity ID of an entity of type SOFTWARE_COMPONENT. Tags: `entity-id` | `SOFTWARE_COMPONENT-4700CB75E19C8506` |
| `dt.entity.synthetic_location` | string | (resource) **(deprecated) This field is deprecated and will be removed in the future. Use `dt.smartscape.synthetic_location` instead.**An entity ID of an entity of type SYNTHETIC_LOCATION. Tags: `entity-id` | `SYNTHETIC_LOCATION-D140F3B85BCCBD1A` |
| `dt.entity.synthetic_test` | string | (resource) **(deprecated) This field is deprecated and will be removed in the future. Use `dt.smartscape.browser_monitor` instead.**An entity ID of an entity of type SYNTHETIC_TEST. Tags: `entity-id` | `SYNTHETIC_TEST-A140F3B85BCCBD1A` |
| `dt.entity.synthetic_test_step` | string | (resource) **(deprecated) This field is deprecated and will be removed in the future. Use `dt.smartscape.browser_monitor_step` instead.**An entity ID of an entity of type SYNTHETIC_TEST_STEP. Tags: `entity-id` | `SYNTHETIC_TEST_STEP-A140F3B85BCCBD1A` |

### Dynatrace ingest

Attributes defined in this namespace are used by Dynatrace to describe different aspects of the ingested data.

#### Dynatrace ingest fields

| Attribute | Type | Description | Examples |
| --- | --- | --- | --- |
| `dt.ingest.debug_messages` | string[] | (experimental) An array of strings that represent debug messages that provide a detailed debugging information. That could include even variable parts, like which attribute was modified, or which processing rules were applied. | `['MyATTribute mapped to myAttribute']` |
| `dt.ingest.format` | string | (experimental) The format of the data ingested in Dynatrace via the various ingest channels. E.g., Generic log ingest, OTLP logs ingest | `dtapi/json`; `otlp/protobuf` |
| `dt.ingest.origin` | string | (experimental) Origin of the data ingested in Dynatrace. | `splunk`; `cribl` |
| `dt.ingest.size` | long | (stable) The size of the ingested data point in bytes. | `2005` |
| `dt.ingest.warnings` | string[] | (experimental) An array of strings representing markers of unexpected situations that might affect the correctness or completeness of incoming data points. It might be, for instance, limits applied or a processing rule failing. It should not be a detailed log of what happened, just the high-level class of the issue that occurred. | `['attr_count_trimmed', 'content_trimmed']` |

`dt.ingest.format` MUST be one of the following:

| Value | Description | Display name |
| --- | --- | --- |
| `dtapi/json` | JSON data ingested via the Dynatrace APIs or via EEC (Extension Execution Controller) | DT API JSON |
| `dtapi/plaintext` | (deprecated: use "plaintext") Plain text data ingested via the Dynatrace API | DT API Plaintext |
| `journald` | Journald data ingested via OneAgent | Journald |
| `otlp/json` | OpenTelemetry Protocol (OTLP) JSON data ingested via the Dynatrace APIs | OTLP JSON |
| `otlp/protobuf` | OpenTelemetry Protocol (OTLP) Protobuf data ingested via the Dynatrace APIs or via EEC (Extension Execution Controller) | OTLP Protobuf |
| `plaintext` | Plain text data ingested via the Dynatrace APIs, EEC (Extension Execution Controller) or OneAgent | Plaintext |
| `syslog` | Syslog data ingested via OneAgent or via EEC (Extension Execution Controller) | Syslog |
| `unknown` | The data format was not recognized (only for metrics dimension) | Unknown |
| `windowseventlog` | Windows event log data ingested via OneAgent | Windows Event Log |

`dt.ingest.warnings` MUST contain only values from the following list:

| Value | Description |
| --- | --- |
| `content_trimmed` | The content was trimmed, right after receiving it by Cluster/ActiveGate, because it exceeded the event content max byte size limit. |
| `content_trimmed_pipe` | The content was trimmed in post-processing (after applying processing rules) because it exceeded the event content max byte size limit |
| `attr_count_trimmed` | The number of attributes was trimmed, right after receiving it by Cluster/ActiveGate, because it exceeded the max number of attributes limit. |
| `attr_count_trimmed_pipe` | The number of attributes was trimmed in post-processing (after applying processing rules) because it exceeded the max number of attributes limit. |
| `attr_key_case_mismatch` | The attribute key is detected that matches the custom attribute key or the semantic attribute key, but there is the attribute key case mismatch. |
| `attr_key_trimmed` | The attribute key was trimmed, right after receiving it by Cluster/ActiveGate, because it exceeded the max key length limit. |
| `attr_val_count_trimmed` | At least one multi-value attribute had values number trimmed, right after receiving it by Cluster/ActiveGate, because it exceeded the max number of attributes limit. |
| `attr_val_count_trimmed_pipe` | After applying processing rules, at least one multi-value attribute had its values number trimmed (after using processing rules) because it exceeded the maximum number of attributes limit. |
| `attr_val_size_trimmed` | At least one attribute had its value size trimmed, right after receiving it by Cluster/ActiveGate, because it exceeded the max value size in bytes limit. |
| `attr_val_size_trimmed_pipe` | At least one attribute had its value size trimmed (after applying processing rules) because it exceeded the max value size in bytes limit. |
| `timestamp_corrected` | Timestamp was too far in the future and was corrected to current time. |
| `common_attr_corrected` | STATUS, LOG_LEVEL or EVENT_TYPE attribute was corrected. |
| `processing_batch_timeout` | Batch timeout occurred during processing pipeline. |
| `processing_transformer_timeout` | Execution timeout in one of processing transformers occurred during processing pipeline. |
| `processing_transformer_error` | Execution error in one of processing transformers occurred during processing pipeline. |
| `processing_transformer_throttled` | Execution throttled in one of processing transformers during processing pipeline. |
| `processing_output_record_conversion_error` | Output conversion error occurred for some record during processing pipeline. |
| `processing_prepare_input_error` | Prepare input error occurred in one of enabled processing pipeline rules. |

### Dynatrace

#### Dynatrace resource fields

| Attribute | Type | Description | Examples |
| --- | --- | --- | --- |
| `dt.cost.costcenter` | string | (resource) (stable) Can be used to assign usage to a Cost Center. | `Team A` |
| `dt.cost.product` | string | (resource) (stable) Can be used to assign usage to a Product or Application ID. | `Product A` |
| `dt.host_group.id` | string | (resource) (stable) See [Organize your environment using host groups](https://docs.dynatrace.com/docs/observe/infrastructure-observability/hosts/configuration/organize-your-environment-using-host-groups). Note that host groups are identified by their name, not by the entity ID of the host group entity. For details on the entity ID, see `dt.entity.host_group`. Tags: `permission` `primary-field` | `myHostGroup` |
| `dt.metrics.source` | string | (resource) (experimental) The source from which metrics are ingested.  | `telegraf`; `com.dynatrace.extension.sql-oracle` |
| `dt.network_zone.id` | string | (resource) (experimental) The ID of the network zone. See [Dynatrace Documentation](https://docs.dynatrace.com/docs/dynatrace-api/environment-api/network-zones/get-network-zone) | `vpc-123` |
| `dt.openpipeline.forwarding.config_id` | string | (resource) (experimental) ID of the forwarding configuration in OpenPipeline. | `v00zu89AAABADJidWlsdGluOmh5cGVyc2NhbGVyLWF1dGhlbnRpY2F0aW9uLmNvpb25zLmF3cwAGdGVuYW50AGZ7ZW5hbnQAJDNlOTM1YmE3LTkzODUtMzczZS1hMWJiLW9uioQwNDFmNzIyMb7vVN4V2t6t` |
| `dt.openpipeline.forwarding.datatype` | string | (resource) (experimental) Forwarded datatype | `Logs` |
| `dt.pg_detection.cluster.id` | string | (resource) (experimental) `DT_CLUSTER_ID` environment variable; also see [Process group detection](https://docs.dynatrace.com/docs/observe/infrastructure-observability/process-groups/configuration/pg-detection) | |
| `dt.pg_detection.custom_entry` | string | (resource) (experimental) also see [Define metadata via environment variables](https://docs.dynatrace.com/docs/observe/infrastructure-observability/process-groups/configuration/define-your-own-process-group-metadata#variables) | |
| `dt.pg_detection.declarative.id` | string | (resource) (experimental) | |
| `dt.pg_detection.environment.id` | string | (resource) (experimental) `DT_ENVIRONMENT_ID` environment variable | |
| `dt.pg_detection.node.id` | string | (resource) (experimental) `DT_NODE_ID` environment variable; also see [Process group detection](https://docs.dynatrace.com/docs/observe/infrastructure-observability/process-groups/configuration/pg-detection) | |
| `dt.process_group.detected_name` | string | (resource) (stable) The name of the process group as it was detect by the agent. | `Apache Web Server httpd`; `Redis unguard-redis-* redis`; `Linux System` |
| `dt.process_group.id` | string | (resource) (stable) The identifier shared by all entities belonging to a given process group. | `PROCESS_GROUP-1234` |
| `dt.security_context` | string | (resource) (stable) The security context is used in access permissions to limit the visibility. Learn more about the `Dynatrace permission model`Tags: `permission` | |
| `dt.smartscape_source.id` | smartscapeId | (resource) (stable) The ID of the entity considered the source of the signal. The string represents an entity ID of an entity that is stored in the Smartscape storage. Tags: `smartscape-id` | `K8S_CLUSTER-E0D8F94D9065F24F`; `AWS_LAMBDA_FUNCTION-E0D8F94D9065F24F` |
| `dt.source_entity` | string | (resource) **(deprecated) This field is deprecated and will be removed in the future. Use `dt.smartscape_source.id` instead.**The ID of the entity considered the source of the signal. The string represents an entity ID of an entity that is stored in the classic entity storage. Tags: `entity-id` | `HOST-E0D8F94D9065F24F`; `PROCESS_GROUP_INSTANCE-E0D8F94D9065F24F` |
| `dt.source_entity.type` | string | (resource) **(deprecated) This field is deprecated and will be removed in the future. Use `dt.smartscape_source.type` instead.**The entity type of the entity whose identifier is held in dt.source_entity. The value must be a valid entity type and consistent with `dt.source_entity`. Note, however, that the type identifiers are expected to be lowercased in alignment with suffixes of dt.entity.* keys. | `host`; `process_group_instance`; `cloud:azure:resource_group` |

1This is the framework used for capturing, processing and forwarding metrics, *not* the emitting monitored entity. Exemplary custom value: name of an extension sending metrics.

2The value of this field will be based on the value of one of the `dt.smartscape.<type>` fields. That means that the `dt.smartscape_source.id` and `dt.smartscape.<type>` fields will both be set to the same ID.

3The value of this field will be based on the value of one of the `dt.entity.<type>` fields. This means that the `dt.source_entity` and `dt.entity.<type>` fields will both be set to the same ID.

`dt.metrics.source` has the following list of well-known values. If one of them applies, then the respective value MUST be used, otherwise a custom value MAY be used.

| Value | Description | Display name |
| --- | --- | --- |
| `dynatrace_codemodule` | dynatrace_codemodule | Dynatrace Code Module |
| `dynatrace_ingest` | dynatrace_ingest | Dynatrace Ingest |
| `dynatrace_osagent` | OsAgent | Dynatrace OS Agent |
| `micrometer` | Micrometer | Micrometer |
| `oneagent_metric_api` | OneAgentMetricAPI | OneAgent Metric API |
| `opentelemetry` | OpenTelemetry | OpenTelemetry |
| `statsd` | StatsD | StatsD |
| `telegraf` | Telegraf | Telegraf |

#### Dynatrace fields

| Attribute | Type | Description | Examples |
| --- | --- | --- | --- |
| `dt.container.uid` | long | (experimental) A stable identifier for a container that survives container restarts and crash loops. A new ID is only assigned when the underlying scheduling unit is replaced—such as when a Kubernetes Pod is recreated (for example, after a pod eviction or an image change). Used in Container Application Monitoring to count distinct billable units. | `5765169529530274912` |
| `dt.has_container_application_monitoring` | boolean | (experimental) Indicates that the underlying container of the data point should be considered in Container Application Monitoring license. Set to `true` for the opt-in of Container Application Monitoring. Setting to `false` is not supported by the backend and has no effect. | `true`; `false` |
| `dt.maintenance_window_ids` | array | (experimental) UUIDs of maintenance windows. | `c715d677-eb1b-3e1b-8dbc-db06cad5b8eb` |
| `dt.query` | string | (experimental) A query in the DQL format, see [Dynatrace Query Langauge](https://docs.dynatrace.com/docs/platform/grail/dynatrace-query-language). | `timeseries avg(dt.host.cpu.idle)`; `fetch logs` |
| `dt.raw_data` | string | (experimental) The complete content of the record as it was originally accepted by Dynatrace, stored as a string in JSON format. This field captures the unaltered data for reference, debugging, or auditing purposes | `{"content": "example record content"}` |

### Dynatrace OS service

#### Dynatrace OS service fields

| Attribute | Type | Description | Examples |
| --- | --- | --- | --- |
| `dt.osservice.alerting` | boolean | **(deprecated) Available only for 2nd gen clusters. Replaced with `os_service.alerting`.**Boolean attribute deciding whether the service status triggers alerts or not. | |
| `dt.osservice.status` | string | **(deprecated) Available only for 2nd gen clusters. Replaced with `os_service.status`.**Current running state. | `activating` |

`dt.osservice.status` MUST be one of the following:

| Value | Description | Display name |
| --- | --- | --- |
| `activating` | Service is activating. | Activating |
| `active` | Service is active. | Active |
| `continue_pending` | Service continues pending. | Continue Pending |
| `deactivating` | Service is deactivating. | Deactivating |
| `failed` | Service failed to start. | Failed |
| `inactive` | Service is inactive. | Inactive |
| `pause_pending` | Service paused pending. | Pause Pending |
| `paused` | Service is currently paused. | Paused |
| `reloading` | Service is reloading. | Reloading |
| `running` | Service is currently running. | Running |
| `start_pending` | Service started pending. | Start Pending |
| `stop_pending` | Service stopped pending. | Stop Pending |
| `stopped` | Service is currently stopped. | Stopped |

#### Dynatrace OS service resource fields

| Attribute | Type | Description | Examples |
| --- | --- | --- | --- |
| `dt.osservice.display_name` | string | (resource) **(deprecated) Available only for 2nd gen clusters. Replaced with `os_service.display_name`.**On Linux based systems this value ought to be the same as in the name attribute. On Windows it will be a prettier version of the name attribute. | `My OS Service` |
| `dt.osservice.manufacturer` | string | (resource) **(deprecated) Available only for 2nd gen clusters. Replaced with `os_service.manufacturer`.**Manufacturer of the service. On Linux based systems, the value will always be `-`, meaning empty. | `-`; `SSH Corp.` |
| `dt.osservice.name` | string | (resource) **(deprecated) Available only for 2nd gen clusters. Replaced with `os_service.name`.**Unique OS service name. | `myosservice` |
| `dt.osservice.path` | string | (resource) **(deprecated) Available only for 2nd gen clusters. Replaced with `os_service.path`.**The full path to the process executable. On Linux based systems, this can be set to the target of `proc/[pid]/exe`. On Windows, it can be set to the result of `GetProcessImageFileNameW`. | `/usr/bin/cmd/otelcol` |
| `dt.osservice.startup_type` | string | (resource) **(deprecated) Available only for 2nd gen clusters. Replaced with `os_service.startup_type`.**Current startup type. | `auto` |

`dt.osservice.startup_type` MUST be one of the following:

| Value | Description | Display name |
| --- | --- | --- |
| `auto` | Windows specific. Automatic: The service starts at system logon. | Auto |
| `auto_delay` | Windows specific. Automatic (Delayed Start): The service starts a short while after the system has finished starting up. | Auto Delay |
| `auto_delay_trigger` | Windows specific. Automatic (Delayed Start, Trigger Start) | Auto Delay Trigger |
| `auto_trigger` | Windows specific. Automatic (Trigger Start): This service will start automatically at boot. | Auto Trigger |
| `disabled` | Linux specific. Service is configured to not start when the system boots, but can be started manually, or as a dependency of another service. | Disabled |
| `enabled` | Linux specific. Service is marked for starting up on boot. | Enabled |
| `enabled-runtime` | Linux specific. Service is marked for starting up on boot. | Enabled Runtime |
| `indirect` | Linux specific. Service is not enabled directly but can be activated via dependencies or aliases. | |
| `linked` | Linux specific. Service unit file is symlinked into systemd from an external location persistently. | |
| `linked-runtime` | Linux specific. Service unit file is temporarily symlinked into systemd for the current runtime only. | |
| `manual` | Windows specific. Manual: The service starts only when explicitly summoned. | Manual |
| `manual_trigger` | Windows specific. Manual (Trigger Start): This service will not start automatically at boot. | Manual Trigger |
| `static` | Linux specific. Service is not enabled and can only start when pulled in by dependencies or started manually. | Static |

### Dynatrace RUM

The `dt.rum` namespace contains Dynatrace RUM specific fields.

#### Dynatrace RUM fields

| Attribute | Type | Description | Examples |
| --- | --- | --- | --- |
| `dt.rum.application.entity` | string | (experimental) An entity ID of an entity of type APPLICATION or MOBILE_APPLICATION. Tags: `entity-id` | `APPLICATION-DC92E74A7A844E6E`; `MOBILE_APPLICATION-E8A8751A60D5BCE8` |
| `dt.rum.application.id` | string | (stable) The Dynatrace RUM application ID. For mobile applications, a UUID is used. For web applications, an 8-byte HEX string is used. | `ea7c4b59f27d43eb`; `89b1a1e7-fe89-4151-81e9-410fa0235f0d` |
| `dt.rum.browser.session_id` | string | (experimental) A browser session identifier set and read by Dynatrace RUM. Used to correlate RUM Classic user actions with PurePaths during ingest. | `4D3133F359A76AB05AAF39691696858A` |
| `dt.rum.is_linking_candidate` | boolean | (experimental) If set to 'true', it indicates that Dynatrace RUM captured a user event that can be linked to this trace. | `true` |
| `dt.rum.session.id` | string | (stable) A unique identifier for a user session. Use this field to join user events with user sessions in DQL queries. | `HOPCPWKILUKHFHWRRQGBHHPAFLUJUOSH-0`; `23626166142035610_1-0` |
| `rum_link` | record | **(deprecated) Replaced with `frontend.link`.**A RUM link provides backend to frontend linking information from traces to Dynatrace RUM. Unlike span links which reference other spans, the RUM link connects a span to a user event and/or user session. | |

#### Dynatrace RUM resource fields

| Attribute | Type | Description | Examples |
| --- | --- | --- | --- |
| `dt.rum.agent.type` | string | (resource) (experimental) The Dynatrace RUM agent type. | `android` |
| `dt.rum.agent.version` | string | (resource) (experimental) The version of the Dynatrace RUM agent. It is provided in the format major.minor.patch.build. The build number is optional. | `8.263.1`; `9.293.2.1`; `1.313.0.20250402-172634` |
| `dt.rum.event.source.type` | string | (resource) (experimental) The Dynatrace RUM source technology that produced this event. Only used by cross-platform implementations, otherwise the field is omitted. | `flutter` |
| `dt.rum.instance.id` | string | (resource) (stable) A persistent pseudonymous identifier representing the same device (browser user agent or mobile app installation) across multiple user sessions. Used to analyze returning users and long-term journeys. Formerly known as "Visitor ID" or "internal user ID." For information on the real user identity, see `user.identifier`. | `3735928559`; `1742973444821E7E6Q3E3SG28ATQPAGTT6T8HU92VFRFQ` |
| `dt.rum.schema_version` | string | (resource) (stable) The Dynatrace RUM enrichment version. | `0.1` |
| `dt.rum.user_type` | string | (resource) (experimental) The RUM user type. | `real_user` |

`dt.rum.agent.type` MUST be one of the following:

| Value | Description | Display name |
| --- | --- | --- |
| `android` | OneAgent for Android | Android |
| `ios` | OneAgent for iOS | iOS |
| `javascript` | RUM JavaScript | JavaScript |

`dt.rum.event.source.type` MUST be one of the following:

| Value | Description | Display name |
| --- | --- | --- |
| `flutter` | Flutter | Flutter |
| `react_native` | React Native auto-instrumentation | React Native |

`dt.rum.user_type` MUST be one of the following:

| Value | Description | Display name |
| --- | --- | --- |
| `real_user` | The user event was produced by a real user. | Real User |
| `robot` | The user event was produced by a bot user. | Robot |
| `synthetic` | The user event was produced by a synthetic test. | Synthetic |

##### Invalid fields

The `dt.rum.invalid` namespace is used for fields that are removed because of user event ingest validation.
For example, if the calculated `web_vitals.largest_contentful_paint` value would be less than 0, the value is copied over to `dt.rum.invalid.web_vitals.largest_contentful_paint` and `web_vitals.largest_contentful_paint` is removed.

### Dynatrace service

#### Dynatrace service fields

| Attribute | Type | Description | Examples |
| --- | --- | --- | --- |
| `dt.service.name` | string | (resource) (stable) The Dynatrace service name derived from service detection rules. It is equal to the Smartscape service node name. | `OrderProcessingService`; `payment-api` |
| `dt.service.sdv1_type` | string | (resource) (stable) The SDv1 service type. This field is available only if `dt.service_detection.version` is `1`. | `BACKGROUND_ACTIVITY`; `CUSTOM_SERVICE`; `RMI_SERVICE`; `RPC_SERVICE`; `SPAN`; `WEB_REQUEST_SERVICE`; `WEB_SERVICE` |

`dt.service.sdv1_type` MUST be one of the following:

| Value | Description |
| --- | --- |
| `BACKGROUND_ACTIVITY` | Background activity (process) service |
| `CICS_INTERACTION_SERVICE` | IBM CICS interaction service |
| `CICS_SERVICE` | IBM CICS service |
| `CUSTOM_APPLICATION` | Custom application service |
| `CUSTOM_SERVICE` | Custom (method-based) service |
| `DATABASE_SERVICE` | Database service |
| `ENTERPRISE_SERVICE_BUS_SERVICE` | Enterprise service bus (ESB) service |
| `IMS_INTERACTION_SERVICE` | IBM IMS interaction service |
| `IMS_SERVICE` | IBM IMS service |
| `MESSAGING_SERVICE` | Messaging service |
| `MOBILE_SERVICE` | Mobile service |
| `QUEUE_LISTENER_SERVICE` | Queue listener service |
| `RMI_SERVICE` | Java RMI service |
| `RPC_SERVICE` | Remote procedure call service |
| `SAAS_VENDOR` | SaaS vendor service |
| `SPAN` | Span-based service |
| `UNKNOWN` | Unknown service type |
| `WEBSITE` | Website |
| `WEB_REQUEST_SERVICE` | Web request service |
| `WEB_SERVICE` | Web service endpoint |
| `ZOS_CONNECT` | z/OS Connect service |

### Smartscape ID

This namespace contains all field names that contain entitiy IDs that are stored in Smartscape on Grail. To ensure we can distinguish between classic entity IDs and Smartscape IDs, we use the dt.smartscape.* namespace to enrich entity IDs in signal data.

#### Smartscape ID resource fields

| Attribute | Type | Description | Examples |
| --- | --- | --- | --- |
| `dt.smartscape.__type__` | smartscapeId | (resource) (stable) A Smartscape ID that can be used to query entities from the Smartscape storage. `__type__` is a placeholder for any Smartscape type. Tags: `smartscape-id` | `K8S_CLUSTER-E0D8F94D9065F24F` |
| `dt.smartscape.activegate` | smartscapeId | (resource) (experimental) Smartscape ID referencing an ActiveGate installation entity. Tags: `smartscape-id` | `ACTIVEGATE-0000000003B41C6E` |
| `dt.smartscape.aws_account` | smartscapeId | (resource) (stable) Smartscape ID referencing an AWS Account entity. Tags: `smartscape-id` | `AWS_ACCOUNT-5566FFEE77889900` |
| `dt.smartscape.aws_availability_zone` | smartscapeId | (resource) (stable) Smartscape ID referencing an AWS Availability Zone. Tags: `smartscape-id` | `AWS_AVAILABILITY_ZONE-6677001122334455` |
| `dt.smartscape.aws_ec2_eip` | smartscapeId | (resource) (stable) Smartscape ID referencing an AWS Elastic IP. Tags: `smartscape-id` | `AWS_EC2_EIP-7788112233445566` |
| `dt.smartscape.aws_ec2_instance` | smartscapeId | (resource) (stable) Smartscape ID referencing an AWS EC2 Instance. Tags: `smartscape-id` | `AWS_EC2_INSTANCE-8899223344556677` |
| `dt.smartscape.aws_ec2_networkinterface` | smartscapeId | (resource) (stable) Smartscape ID referencing an EC2 Network Interface. Tags: `smartscape-id` | `AWS_EC2_NETWORKINTERFACE-99AA334455667788` |
| `dt.smartscape.aws_ec2_securitygroup` | smartscapeId | (resource) (stable) Smartscape ID referencing an EC2 Security Group. Tags: `smartscape-id` | `AWS_EC2_SECURITYGROUP-AABB334455667788` |
| `dt.smartscape.aws_lambda_alias` | smartscapeId | (resource) (stable) Smartscape ID referencing an AWS Lambda Alias. Tags: `smartscape-id` | `AWS_LAMBDA_ALIAS-BBCC334455667799` |
| `dt.smartscape.aws_lambda_function` | smartscapeId | (resource) (stable) Smartscape ID referencing an AWS Lambda Function. Tags: `smartscape-id` | `AWS_LAMBDA_FUNCTION-DDEEFF2233445566` |
| `dt.smartscape.aws_rds_dbcluster` | smartscapeId | (resource) (stable) Smartscape ID referencing an AWS RDS DB Cluster. Tags: `smartscape-id` | `AWS_RDS_DB_CLUSTER-EEFF334455667788` |
| `dt.smartscape.aws_rds_dbclustersnapshot` | smartscapeId | (resource) (stable) Smartscape ID referencing an RDS DB Cluster Snapshot. Tags: `smartscape-id` | `AWS_RDS_DB_CLUSTER_SNAPSHOT-FF00112233445566` |
| `dt.smartscape.aws_rds_dbinstance` | smartscapeId | (resource) (stable) Smartscape ID referencing an RDS DB Instance. Tags: `smartscape-id` | `AWS_RDS_DB_INSTANCE-0011FF2233445566` |
| `dt.smartscape.aws_rds_dbsnapshot` | smartscapeId | (resource) (stable) Smartscape ID referencing an RDS DB Snapshot. Tags: `smartscape-id` | `AWS_RDS_DB_SNAPSHOT-2233FF4455667788` |
| `dt.smartscape.aws_rds_dbsubnetgroup` | smartscapeId | (resource) (stable) Smartscape ID referencing an RDS Subnet Group. Tags: `smartscape-id` | `AWS_RDS_DB_SUBNET_GROUP-3344FF5566778899` |
| `dt.smartscape.aws_region` | smartscapeId | (resource) (stable) Smartscape ID referencing an AWS Region entity. Tags: `smartscape-id` | `AWS_REGION-4455FF66778899AA` |
| `dt.smartscape.azure_microsoft_web_sites_functionapp` | smartscapeId | (resource) (stable) Smartscape ID referencing an Azure Function App. Tags: `smartscape-id` | `AZURE_MICROSOFT_WEB_SITES_FUNCTIONAPP-8899DD00BBCCDDEE` |
| `dt.smartscape.biz_flow` | smartscapeId | (resource) (stable) Smartscape ID referencing a Business Analytics / BizFlow entity. Tags: `smartscape-id` | `BIZFLOW-AABBCCDDEEFF0011` |
| `dt.smartscape.browser_monitor` | smartscapeId | (resource) (stable) Smartscape ID referencing a Browser Monitor entity. Tags: `smartscape-id` | `BROWSER_MONITOR-A140F3B85BCCBD1A` |
| `dt.smartscape.browser_monitor_step` | smartscapeId | (resource) (stable) Smartscape ID referencing a Browser Monitor Step entity. Tags: `smartscape-id` | `BROWSER_MONITOR_STEP-A140F3B85BCCBD1A` |
| `dt.smartscape.container` | smartscapeId | (resource) (stable) Smartscape ID referencing a Container entity. Tags: `smartscape-id` | `CONTAINER-0F1E2D3C4B5A6978` |
| `dt.smartscape.disk` | smartscapeId | (resource) (stable) Smartscape ID referencing a Disk entity. Tags: `smartscape-id` | `DISK-5472CBC1ED0981D6` |
| `dt.smartscape.frontend` | smartscapeId | (resource) (stable) The frontend Smartscape ID. Tags: `smartscape-id` | `FRONTEND-E0D8F94D9065F24F` |
| `dt.smartscape.gcp_zone` | smartscapeId | (resource) (stable) Smartscape ID referencing a GCP Zone entity. Tags: `smartscape-id` | `GCP_ZONE-3699CB75E19C8505` |
| `dt.smartscape.host` | smartscapeId | (resource) (stable) Smartscape ID referencing a Host entity. Tags: `smartscape-id` | `HOST-A1B2C3D4E5F67890` |
| `dt.smartscape.http_monitor` | smartscapeId | (resource) (stable) Smartscape ID referencing an HTTP Check entity. Tags: `smartscape-id` | `HTTP_CHECK-A140F3B85BCCBD1A` |
| `dt.smartscape.http_monitor_step` | smartscapeId | (resource) (stable) Smartscape ID referencing an HTTP Check Step entity. Tags: `smartscape-id` | `HTTP_CHECK_STEP-A140F3B85BCCBD1A` |
| `dt.smartscape.k8s_cluster` | smartscapeId | (resource) (stable) A Smartscape ID that can be used to query Kubernetes cluster entities from the Smartscape storage. Tags: `smartscape-id` | `K8S_CLUSTER-0123456789ABCDEF` |
| `dt.smartscape.k8s_configmap` | smartscapeId | (resource) (stable) Smartscape ID referencing a Kubernetes ConfigMap. Tags: `smartscape-id` | `K8S_CONFIGMAP-AABBCCDDEEFF0011` |
| `dt.smartscape.k8s_cronjob` | smartscapeId | (resource) (stable) Smartscape ID referencing a Kubernetes CronJob. Tags: `smartscape-id` | `K8S_CRONJOB-2233445566778899` |
| `dt.smartscape.k8s_customresourcedefinition` | smartscapeId | (resource) (stable) Smartscape ID referencing a Kubernetes CustomResourceDefinition. Tags: `smartscape-id` | `K8S_CUSTOMRESOURCEDEF-33445566778899AA` |
| `dt.smartscape.k8s_daemonset` | smartscapeId | (resource) (stable) Smartscape ID referencing a Kubernetes DaemonSet. Tags: `smartscape-id` | `K8S_DAEMONSET-BBCCDDEEFF001122` |
| `dt.smartscape.k8s_deployment` | smartscapeId | (resource) (stable) Smartscape ID referencing a Kubernetes Deployment. Tags: `smartscape-id` | `K8S_DEPLOYMENT-445566778899AABB` |
| `dt.smartscape.k8s_deploymentconfig` | smartscapeId | (resource) (stable) Smartscape ID referencing an OpenShift DeploymentConfig. Tags: `smartscape-id` | `K8S_DEPLOYMENTCONFIG-5566778899AABBCC` |
| `dt.smartscape.k8s_dynakube` | smartscapeId | (resource) (stable) Smartscape ID referencing a Dynatrace DynaKube Kubernetes resource. Tags: `smartscape-id` | `K8S_DYNAKUBE-66778899AABBCCDD` |
| `dt.smartscape.k8s_edgeconnect` | smartscapeId | (resource) (stable) Smartscape ID referencing an EdgeConnect Kubernetes resource. Tags: `smartscape-id` | `K8S_EDGECONNECT-778899AABBCCDDEE` |
| `dt.smartscape.k8s_horizontalpodautoscaler` | smartscapeId | (resource) (stable) Smartscape ID referencing a Kubernetes HorizontalPodAutoscaler. Tags: `smartscape-id` | `K8S_HORIZONTALPODAUTOSCALER-91C6CADBB052EB09` |
| `dt.smartscape.k8s_ingress` | smartscapeId | (resource) (stable) Smartscape ID referencing a Kubernetes Ingress resource. Tags: `smartscape-id` | `K8S_INGRESS-8899AABBCCDDEEFF` |
| `dt.smartscape.k8s_job` | smartscapeId | (resource) (stable) Smartscape ID referencing a Kubernetes Job. Tags: `smartscape-id` | `K8S_JOB-99AABBCCDDEEFF00` |
| `dt.smartscape.k8s_namespace` | smartscapeId | (resource) (stable) Smartscape ID referencing a Kubernetes Namespace. Tags: `smartscape-id` | `K8S_NAMESPACE-AABBCCDDEEFF0011` |
| `dt.smartscape.k8s_networkpolicy` | smartscapeId | (resource) (stable) Smartscape ID referencing a Kubernetes NetworkPolicy. Tags: `smartscape-id` | `K8S_NETWORKPOLICY-BBCCDDEEFF112233` |
| `dt.smartscape.k8s_node` | smartscapeId | (resource) (stable) Smartscape ID referencing a Kubernetes Node. Tags: `smartscape-id` | `K8S_NODE-CCDDEEFF11223344` |
| `dt.smartscape.k8s_persistentvolume` | smartscapeId | (resource) (stable) Smartscape ID referencing a Kubernetes PersistentVolume. Tags: `smartscape-id` | `K8S_PERSISTENTVOLUME-DDEEFF1122334455` |
| `dt.smartscape.k8s_persistentvolumeclaim` | smartscapeId | (resource) (stable) Smartscape ID referencing a PersistentVolumeClaim. Tags: `smartscape-id` | `K8S_PERSISTENTVOLUMECLAIM-EEFF112233445566` |
| `dt.smartscape.k8s_pod` | smartscapeId | (resource) (stable) Smartscape ID referencing a Kubernetes Pod. Tags: `smartscape-id` | `K8S_POD-FF11223344556677` |
| `dt.smartscape.k8s_replicaset` | smartscapeId | (resource) (stable) Smartscape ID referencing a Kubernetes ReplicaSet. Tags: `smartscape-id` | `K8S_REPLICASET-0011AABBCCDD2233` |
| `dt.smartscape.k8s_replicationcontroller` | smartscapeId | (resource) (stable) Smartscape ID referencing a Kubernetes ReplicationController. Tags: `smartscape-id` | `K8S_REPLICATIONCONTROLLER-1122BBCCDDEEFF33` |
| `dt.smartscape.k8s_secret` | smartscapeId | (resource) (stable) Smartscape ID referencing a Kubernetes Secret. Tags: `smartscape-id` | `K8S_SECRET-2233CCDDEEFF4455` |
| `dt.smartscape.k8s_service` | smartscapeId | (resource) (stable) Smartscape ID referencing a Kubernetes Service. Tags: `smartscape-id` | `K8S_SERVICE-3344DDEEFF556677` |
| `dt.smartscape.k8s_statefulset` | smartscapeId | (resource) (stable) Smartscape ID referencing a Kubernetes StatefulSet. Tags: `smartscape-id` | `K8S_STATEFULSET-4455EEFF66778899` |
| `dt.smartscape.microsoft_compute_virtualmachines` | smartscapeId | (resource) (stable) Smartscape ID referencing an Azure Virtual Machine resource. Tags: `smartscape-id` | `AZURE_MICROSOFT_COMPUTE_VIRTUALMACHINES-7788CC9900AABBCC` |
| `dt.smartscape.microsoft_resources_locations` | smartscapeId | (resource) (stable) Smartscape ID referencing an Azure Microsoft.Resources locations entity. Tags: `smartscape-id` | `AZURE_MICROSOFT_RESOURCES_LOCATIONS-0DD5C79E4034F0AA` |
| `dt.smartscape.microsoft_resources_locations_availabilityzones` | smartscapeId | (resource) (stable) Smartscape ID referencing an Azure Availability Zone. Tags: `smartscape-id` | `AZURE_AVAILABILITY_ZONE-5566AA77889900BB` |
| `dt.smartscape.microsoft_resources_subscriptions` | smartscapeId | (resource) (stable) Smartscape ID referencing an Azure Subscription. Tags: `smartscape-id` | `AZURE_SUBSCRIPTION-99AABB00CCDDEEFF` |
| `dt.smartscape.network_availability_monitor` | smartscapeId | (resource) (experimental) The Smartscape ID of a Synthetic Network Availability Monitor entity. Tags: `smartscape-id` | `NETWORK_AVAILABILITY_MONITOR-0123456789ABCDEF` |
| `dt.smartscape.network_interface` | smartscapeId | (resource) (stable) Smartscape ID referencing a Network Interface entity. Tags: `smartscape-id` | `NETWORK_INTERFACE-FC7B4A5937FC125C` |
| `dt.smartscape.oneagent` | smartscapeId | (resource) (stable) Smartscape ID referencing a OneAgent installation entity. Tags: `smartscape-id` | `ONEAGENT-1234567890ABCDEF` |
| `dt.smartscape.process` | smartscapeId | (resource) (stable) Smartscape ID referencing a Process entity. Tags: `smartscape-id` | `PROCESS-1234567890ABCDEF` |
| `dt.smartscape.service` | smartscapeId | (resource) (stable) Smartscape ID referencing a Service entity. Tags: `smartscape-id` | `SERVICE-0011223344556677` |
| `dt.smartscape.synthetic_location` | smartscapeId | (resource) (stable) Smartscape ID referencing a Synthetic Location entity. Tags: `smartscape-id` | `SYNTHETIC_LOCATION-D140F3B85BCCBD1A` |

### Dynatrace system

The namespace `dt.system` is reserved for Grail. These fields cannot be ingested but instead will be set by Grail directly. Every record that is fetched from Grail provides these fields, but by default they are hidden. You can display them by using the `fieldsAdd` command.

Example query:

```dql
// display the bucket for each log record
fetch logs
| fieldsAdd dt.system.bucket
```

#### Dynatrace system fields

| Attribute | Type | Description | Examples |
| --- | --- | --- | --- |
| `dt.system.bucket` | string | (stable) The Grail bucket that the record is stored in. | `default_logs`; `default_spans`; `default_bizevents` |
| `dt.system.environment` | string | (stable) The Dynatrace environment that the record belongs to. | `wkf10640` |
| `dt.system.monitoring_source` | string | (stable) Identifies the license under which the source is running. | `fullstack_host`; `infrastructure` |
| `dt.system.sampling_ratio` | long | (stable) The selected sampling ratio. | `1` |
| `dt.system.segment_id` | string | (stable) The segment that the record belongs to. | `5d97c09e-7337-443e-bab5-2f0474804687` |
| `dt.system.storage_interval` | string | (stable) Identifies the timeframe represented by individual data structures stored under a metric key. | `1 min` |
| `dt.system.table` | string | (stable) The table that the record belongs to. | `logs`; `bizevents` |

`dt.system.monitoring_source` MUST be one of the following:

| Value | Description | Display name |
| --- | --- | --- |
| `container_application_monitoring` | The source is running under the Container Application Monitoring license. | Container App Monitoring |
| `discovery` | The source is running under the discovery license. | Discovery |
| `fullstack_container` | The source is running under the full-stack container license. | Full-Stack Container |
| `fullstack_host` | The source is running under the full-stack host license. | Full-Stack Host |
| `infrastructure` | The source is running under the infrastructure license. | Infrastructure |
| `mainframe` | The source is running under the mainframe license. | Mainframe |

`dt.system.storage_interval` MUST be one of the following:

| Value | Description | Display name |
| --- | --- | --- |
| `1 min` | The timeframe represented by individual measurements of a metrics record in storage. | One Minute |

### Dynatrace tracing

Fields defined in this namespace are used by Dynatrace to describe different aspects of the context propagation between spans.

#### Dynatrace tracing fields

| Attribute | Type | Description | Examples |
| --- | --- | --- | --- |
| `dt.tracing.custom_link.id` | uid | (experimental) The custom link ID to identify spans calling each other. The ID is derived from the custom link bytes. | `736bd2684696c4a8` |
| `dt.tracing.custom_link.original_bytes` | binary | (experimental) The original binary data of the custom link. | `ycXlxUBAQEDee9lm8pBcA8nF5cVAQEBA3nvZZvKQXAPee9lm8s4SAQ==` |
| `dt.tracing.custom_link.transformed_bytes` | binary | (experimental) The transformed binary data of the custom link. Only available if a mapping was applied. | `ycXlxUBAQEDee9lm8pBcA8nF5cVAQEBA3nvZZvKQXAPee9lm8s4SAQ==` |
| `dt.tracing.custom_link.type` | string | (experimental) The type of the custom link defines if a mapping of the `dt.tracing.custom_link.original_bytes` to the `dt.tracing.custom_link.transformed_bytes` was applied. | `generic` |
| `dt.tracing.foreign_link.bytes` | binary | (experimental) An incoming foreign link (cross-environment or cross-product). | `00000004000000010000000200000003000000040000002300000001` |
| `dt.tracing.foreign_link.text` | string | (experimental) An incoming foreign link (cross-environment or cross-product). | `FW4;129;12;-2023406815;4539717;0;17;66;c511;2h02;3h12345678;4h676767`; `FW1;129;4711;59959450;-1859959450;3;17;0` |
| `dt.tracing.link.direction` | string | (experimental) The direction of the span link to define the correct order between spans. | `outgoing` |
| `dt.tracing.link.id` | uid | (experimental) Unique identifier for a Dynatrace link. | |
| `dt.tracing.link.is_sync` | boolean | (experimental) `true` indicates that the caller waits on the response. Only available on span links with `dt.tracing.link.direction` set to `outgoing`. | |
| `dt.tracing.response.headers` | record | (experimental) A collection of key-value pairs containing received response headers related to tracing from an outgoing call. There may be multiple values for each header. Used for cross-environment linking. | `{'traceresponse': ['00-7b9e3e4068167838398f50017bfad358-d4ffc7e33530967a-01'], 'x-dt-tracestate': ['9651e1a8-19506b7c@dt']}` |

`dt.tracing.custom_link.type` MUST be one of the following:

| Value | Description | Display name |
| --- | --- | --- |
| `generic` | The `dt.tracing.custom_link.original_bytes` have no special meaning. | Generic |
| `ibm_mq` | The `dt.tracing.custom_link.original_bytes` are an IBM MQ custom link. | IBM MQ |
| `ibm_mq_ignore_qname` | The `dt.tracing.custom_link.original_bytes` are an IBM MQ custom link, but the qname part should be ignored in mapping. | IBM MQ Ignore Queue Name |

`dt.tracing.link.direction` MUST be one of the following:

| Value | Description | Display name |
| --- | --- | --- |
| `incoming` | Indicates that the link represents an incoming call (the child in a parent-child relationship). | Incoming |
| `outgoing` | Indicates that the link represents an outgoing call (the parent in a parent-child relationship). | Outgoing |

### Error

The error namespace contains general information on errors.

#### Error fields

| Attribute | Type | Description | Examples |
| --- | --- | --- | --- |
| `error.code` | long | (experimental) The code of the error. Set for iOS (NSError and Swift Error) and custom errors for C-based languages. | `-1`; `3072` |
| `error.count` | long | (experimental) The total number of errors that are observed. | `1` |
| `error.csp_violation_count` | long | (experimental) The number of CSP rule violations. | `1` |
| `error.dropped_exception_count` | long | (experimental) The number of exceptions that are observed, but which are not captured due to error capture limits. | `1` |
| `error.exception_count` | long | (experimental) The total number of exceptions that are observed, including exceptions that are not captured. | `1` |
| `error.has_custom_name` | boolean | (experimental) If set to `true`, the `error.name` was reported via the Dynatrace API. | `true` |
| `error.http_4xx_count` | long | (experimental) The number of HTTP request errors with an `http.response.status_code` of 400-499. | `1` |
| `error.http_5xx_count` | long | (experimental) The number of HTTP request errors with an `http.response.status_code` of 500-599. | `1` |
| `error.http_other_count` | long | (experimental) The number of HTTP request errors with an `http.response.status_code` of 0-99 or 600+ (undefined errors). | `1` |
| `error.id` | uid | (experimental) A unique identifier for error grouping. The `error.id` is a 16-byte ID and hex-encoded if shown as a string. | `357bf70f3c617cb34584b31bd4616af8` |
| `error.is_fatal` | boolean | (experimental) If set to `true`, the error resulted in a fatal exit (for example, an unhandled exception). | `true` |
| `error.name` | string | (experimental) A human-readable version of `error.id`. | `500: foo.bar/path/file`; `path/file:1:5` |
| `error.reason` | string | (experimental) The error reason. RUM JavaScript reports a pre-defined set of values. OneAgent for iOS reports `nserror.domain`. | `no_network` |
| `error.request_other_count` | long | (experimental) The number of errors not related to HTTP status codes—for example, timeout or connectivity errors (Android) or other failed-request errors such as WebSocket failures (iOS). | `1` |
| `error.source` | string | (experimental) The error source. | `fetch`; `console` |
| `error.type` | string | (experimental) The main error type. This information is determined by Dynatrace RUM error grouping. | `request` |

`error.reason` has the following list of well-known values. If one of them applies, then the respective value MUST be used, otherwise a custom value MAY be used.

| Value | Description | Display name |
| --- | --- | --- |
| `abort` | The request was aborted by the user. | Abort |
| `csp` | The request failed due to a Content Security Policy (CSP) violation. | CSP |
| `no_network` | The request failed because of no connectivity. | No network |
| `timeout` | The request timed out. | Timeout |

`error.source` has the following list of well-known values. If one of them applies, then the respective value MUST be used, otherwise a custom value MAY be used.

| Value | Description | Display name |
| --- | --- | --- |
| `console` | console | Console |
| `document_request` | document_request | Document request |
| `exception` | exception | Exception |
| `fetch` | fetch | Fetch |
| `promise_rejection` | promise_rejection | Promise rejection |
| `xhr` | xhr | XHR |

`error.type` MUST be one of the following:

| Value | Description | Display name |
| --- | --- | --- |
| `anr` | Application Not Responding (ANR) | Application not responding |
| `crash` | Crash | Crash |
| `csp` | Content Security Policy (CSP) violation | CSP |
| `exception` | Exception | Exception |
| `reported` | Custom reported error | Reported |
| `request` | Failed request | Request |

### Event

The event namespace contains common identification, categorization and context on events in Dynatrace.

#### Event fields

| Attribute | Type | Description | Examples |
| --- | --- | --- | --- |
| `event.category` | string | (stable) Standard categorization based on the significance of an event (similar to the severity level in the previous Dynatrace). | `Availability` |
| `event.description` | string | (stable) Human-readable description of an event. | `The current response time (11 s) exceeds the auto-detected baseline (767 ms) by 1,336 %` |
| `event.end` | string | (stable) The event end timestamp in UTC (given in Grail preferred Linux timestamp nano precision format). | `16481073970000` |
| `event.group_label` | string | (experimental) Group label of an event. | `Availability` |
| `event.id` | string | (stable) Unique identifier string of an event; is stable across multiple refreshes and updates. | `5547782627070661074_1647601320000` |
| `event.kind` | string | (stable) Gives high-level information about what kind of information the event contains without being specific about the contents of the event. It helps to determine the record type of a raw event. Tags: `permission` | `INFRASTRUCTURE_EVENT`; `DAVIS_EVENT`; `BIZ_EVENT`; `RUM_EVENT`; `AUDIT_EVENT`; `BILLING_USAGE_EVENT` |
| `event.name` | string | (stable) The human readable display name of an event type. | `Process crashed`; `CPU Saturation` |
| `event.original_content` | string | (experimental) The original raw data of the event as received from the source. | `{"severity_id": 3,"state_id": 1,"time": "2024-06-26T07:15:06.139000Z","state": "New","type_uid": 200101}` |
| `event.outcome` | string | (stable) Denotes whether the event represents a success or a failure from the perspective of the entity that produced the event (for example an HTTP response code). | `200`; `success`; `failure` |
| `event.parent_id` | string | (experimental) Unique identifier string of a parent event to link parent and child events. | `5547782627070661074_1647601319999` |
| `event.provider` | string | (stable) Source of the event, for example, the name of the component or system that generated the event. Tags: `permission` | `OneAgent`; `K8S`; `Davis`; `VMWare`; `GCP`; `AWS`; `LIMA_USAGE_STREAM` |
| `event.reason` | string | (stable) Describes why a certain event.outcome was set. Typically, this is some form of error description in the case of a failure. | `user is missing permission "logs.read"` |
| `event.severity` | long | (experimental) Incident severity on a scale of 1 to 5 (1 = most severe, 5 = least severe), aligned with ITIL severity levels. | `1`; `2`; `3`; `4`; `5` |
| `event.start` | string | (stable) The event start timestamp in UTC (given in Grail preferred Linux timestamp nano precision format). | `16481073970000` |
| `event.status` | string | (stable) Status of an event as being either Active or Closed. | `Active` |
| `event.status_transition` | string | (experimental) An enum that shows the transition of the above event state. | `Recovered` |
| `event.type` | string | (stable) The unique type identifier of a given event. Tags: `permission` | `ESXI_HOST_MEMORY_SATURATION`; `PROCESS_RESTART`; `CPU_SATURATION`; `MEMORY_SATURATION`; `Automation Workflow`; `AppEngine Functions - Small` |
| `event.version` | string | (stable) Describes the version of the event. | `1.0.0` |

#### Values

Values are either in title-case or screaming snake case.

`event.category` SHOULD be one of the following:

| Value | Description |
| --- | --- |
| `Availability` | availability |
| `Error` | error |
| `Slowdown` | slowdown |
| `Resource contention` | resource_contention |
| `Warning` | warning |
| `Info` | info |
| `Vulnerability management` | vulnerability_management |

`event.status` SHOULD be one of the following:

| Value | Description |
| --- | --- |
| `Active` | active |
| `Closed` | closed |

`event.status_transition` SHOULD be one of the following:

| Value | Description |
| --- | --- |
| `Created` | created |
| `Updated` | updated |
| `Refreshed` | refreshed |
| `Resolved` | resolved |
| `Recovered` | recovered |
| `Closed` | closed |
| `Timed out` | timed out |
| `Reopened` | reopened |

### Exception

#### Exception fields

| Attribute | Type | Description | Examples |
| --- | --- | --- | --- |
| `exception.caused_by_id` | uid | (stable) The `exception.id` of the exception the current exception was caused by. | |
| `exception.column_number` | long | (experimental) The column number where the exception happened. | `12304` |
| `exception.escaped` | boolean | (stable) `true` indicates that the exception was recorded at a point where it is known that the exception escaped the scope of the span. | |
| `exception.file.domain` | string | (experimental) The URI domain component. This is extracted from `exception.file.full`. | `www.foo.bar` |
| `exception.file.full` | string | (experimental) The full file location when the exception happened. This is either an absolute URL or a filename. | `https://www.foo.bar/path/main.js`; `main.js` |
| `exception.file.path` | string | (experimental) The URI path component. This is extracted from `exception.file.full`. | `/path/main.js` |
| `exception.id` | uid | (stable) The identifier of an exception. It should be unique within a list of exceptions of a span. The identifier is used to reference the exception. | |
| `exception.is_caused_by_root` | boolean | (stable) Is set to `true` if the exception is the first exception caused by the chain. | |
| `exception.line_number` | long | (experimental) The line number where the exception happened. | `1401` |
| `exception.line_offsets` | string | (experimental) The line offset mapping for source lines shifted by instrumentation. | `{"generationTime":"2025-12-08 13:20:55","instrumentorVersion":"8.329","mappings":[{"ContentView.swift":{"1":3,"18":8,"25":13,"26":18,"27":23}},{"InstrDemoApp.swift":{"1":3,"13":4}}],"project":"Testproject.xcproject"}` |
| `exception.message` | string | (stable) A message that describes the exception. | `Division by zero` |
| `exception.stack_trace` | string | (experimental) The stack trace of the exception. The format depends on the technology and source. While OneAgent formats stack traces to unify them across technologies, stack traces from an OpenTelemetry source are in the format they were sent to Dynatrace. | `@https://www.foo.bar/path/main.js:59:26 e@https://www.foo.bar/path/lib/1.1/lib.js:2:30315` |
| `exception.type` | string | (stable) The type of the exception, for example, its fully-qualified class name. | `java.net.ConnectException`; `OSError` |

### Geolocation

The geo namespace contains geo location information. This section only holds all currently agreed upon fields in the Dynatrace Semantic Dictionary. Aligned closely to the ECS, with some adaptions around field groupings

#### Geolocation fields

| Attribute | Type | Description | Examples |
| --- | --- | --- | --- |
| `geo.city.name` | string | (resource) (stable) English name of the city. | `Montreal` |
| `geo.continent.code` | string | (resource) (experimental) Two-letter code representing the name of the continent. | `NA` |
| `geo.continent.name` | string | (resource) (stable) English name of the continent. | `North America` |
| `geo.country.iso_code` | string | (resource) (experimental) The two-letter country code. The format complies with ISO 3166-1 alpha-2. | `CA`; `GB` |
| `geo.country.name` | string | (resource) (stable) English name of the country. | `Canada` |
| `geo.location.accuracy_radius` | long | (resource) (experimental) The accuracy radius in kilometers. | `20` |
| `geo.location.latitude` | double | (resource) (experimental) The approximate latitude. The format complies with WGS 84. Tags: `sensitive-user-events` | `45.505918` |
| `geo.location.longitude` | double | (resource) (experimental) The approximate longitude. The format complies with WGS 84. Tags: `sensitive-user-events` | `-73.61483` |
| `geo.region.iso_code` | string | (resource) (experimental) ISO 3166-2 region code. In case a country has multiple subdivision categories, the field contains the subdivision category preferred by Dynatrace. | `CA-QC`; `GB-CAM` |
| `geo.region.name` | string | (resource) (stable) English name of the region. | `Quebec` |

### Host

#### Host naming

Dynatrace aims to use the best fitting name for the field `host.name`. See below, how Dynatrace determines the host name in an ordered by precedence fashion:

##### 1. Customized host name

Dynatrace supports customizing the `host.name` property. A custom set host name takes precedence over the auto detection mechanisms described further down.

- Place a configuration file containing the desired name in a specific directory as described in this [Documentation](https://docs.dynatrace.com/docs/observe/infrastructure-observability/hosts/configuration/set-custom-host-names-in-dynamic-environments#config-file)
- Alternatively, the `oneagentctl` tool can be used to set a custom host name. See [Documentation](https://docs.dynatrace.com/docs/observe/infrastructure-observability/hosts/configuration/set-custom-host-names-in-dynamic-environments#oneagentctl) for details.

##### 2. Kubernetes node name

If no customized name is set locally, the OneAgent attempts to determine if we're deployed by Dynatrace Operator in Kubernetes or OpenShift and sets `host.name` to the name of the Node.

##### 3. Cloud vendor metadata

If the Kubernetes isn't present, the OneAgent attempts to determine the `host.name` value by accessing cloud metadata where applicable.

- AWS EC2:

	- If access to EC2 tags was granted (see [AWS Documentation﻿](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/Using_Tags.html#allow-access-to-tags-in-IMDS)) and a tag with a key `name` (case insensitive) is found, the tag's value is used as the `host.name`.
- Azure VM:

	- The VM's `name` (case insensitive) instance metadata property is used. See [Microsoft Azure documentation﻿](https://learn.microsoft.com/en-us/azure/virtual-machines/instance-metadata-service#instance-metadata)
- Google Compute Engine:

	- The VM's `hostname` instance metadata property is used. See [Google Cloud documentation﻿](https://cloud.google.com/compute/docs/metadata/predefined-metadata-keys#instance-metadata).

##### 4a. Linux & AIX

- The result of the system call to the standard C library's `gethostname()` if it can be interpreted as a fully qualified domain name (FQDN) and doesn't contain "localhost".
- Otherwise, a system call to `getaddrinfo()` for port 80 is issued, again sanity checking whether the returned name is an FQDN and doesn't contain "localhost".
- If a correct hostname still hasn't been identified, but the system call to `gethostname()` was successful, and the returned string is not empty and doesn't contain "localhost", then it's used.
- Defaults to the string `EmptyHostName` if neither property can be resolved.

##### 4b. Windows

- On Windows, the system call `GetComputerNameExA` is used to determine a host's name. In particular, the resulting name is composed of `<hostname>.<domainname>` with the following details

	- `hostname` = ComputerNameDnsHostname retrieved by GetComputerNameEx
	- `domainname` = ComputerNameDnsDomain retrieved by GetComputerNameEx
- The result of the system call `GetComputerNameExA` is used when it can be interpreted as a fully qualified domain name (FQDN).
- Otherwise, the result of the system call `GetComputerNameExA` is used when it's not empty.
- Defaults to the string `EmptyHostName` if neither property can be resolved.

#### Host fields

| Attribute | Type | Description | Examples |
| --- | --- | --- | --- |
| `host.fqdn` | string[] | (resource) (experimental) A list of FQDNs of this host. | `['ec2-43-213-176-3.compute-1.amazonaws.com', 'localhost.example.com']` |
| `host.has_public_traffic` | boolean | (resource) (experimental) Indicates whether the host has public traffic detected via eBPF Discovery.  | `true` |
| `host.ip` | ipAddress[] | (resource) (experimental) A list of IP adresses (IPv4 or IPv6) of this host. | `[194.232.104.141, 2a01:468:1000:9::140]` |
| `host.logical.cpus` | long | (resource) (experimental) Logical CPUs on the monitored host. Applies to AIX LPARs. | `8` |
| `host.mac` | array | (resource) (experimental) A list of MAC adresses associated with this host. | `4C:03:4F:5B:E8:89`; `00:15:5D:2F:1C:2A` |
| `host.name` | string | (resource) (experimental) The host name as determined on the data source (for instance, OneAgent, extensions or OpenTelemetry).Important: This is not the name of the host entity, which can be modified based on naming rules. Tags: `permission` | `ip-10-178-54-32.ec2.internal` |
| `host.physical.memory` | long | (resource) (experimental) Physical memory of the monitored host, expressed in bytes. The value might be different than the total available memory, if features such as Active Memory Expansion are used. | `8141684736` |
| `host.simultaneous.multithreading` | long | (resource) (experimental) Number of threads for AIX Simultaneous Multithreading feature. | `4` |
| `host.type` | string | (resource) (experimental) Virtual Machine type, such as SKU on Azure | `Standard_D2s_v3`; `m5.large`; `n1-standard-4` |
| `host.virtual.cpus` | long | (resource) (experimental) Number of virtual CPUs for AIX LPAR. | `2` |

1This field is supported only on Linux hosts with eBPF Discovery enabled and OneAgent installed in Full-stack or Infrastructure mode.

### HTTP

#### HTTP span fields

| Attribute | Type | Description | Examples |
| --- | --- | --- | --- |
| `http.request.body.size` | long | (stable) The size of the request payload body in bytes. This is the number of bytes transferred excluding headers and is often, but not always, present as the [Content-Length﻿](https://www.rfc-editor.org/rfc/rfc9110.html#field.content-length) header. For requests using transport encoding, this should be the compressed size. | `3495` |
| `http.request.header.__key__` | string | (stable) HTTP request headers, `__key__` being the lowercase HTTP header name, for example, "http.request.header.accept-encoding". The value is a string. If multiple headers have the same name or multiple header values, the values will be comma-separated into a single string. Tags: `sensitive-spans` | `https://www.foo.bar/`; `gzip, deflate, br`; `1.2.3.4, 1.2.3.5` |
| `http.request.id` | string | (experimental) String that uniquely identifies a request. | `SOX4xwn4XV6Q4rgb7XiVGOHms_BGlTAC4KyHmureZmBNrjGdRLiNIQ==`; `k6WGMNkEzR5BEM_SaF47gjtX9zBDO2m349OY2an0QPEaUum1ZOLrow==` |
| `http.request.method` | string | (stable) HTTP request method. | `GET`; `POST`; `HEAD` |
| `http.request.parameter.__key__` | string | (stable) HTTP request parameters, `__key__` for example, "http.request.parameter.username". The value is a string. If there are multiple parameters with the same name or multiple parameter values, the values will be a single, comma-separated string. | `admin`; `premium` |
| `http.request.size` | long | (experimental) The total size of the request in bytes. This value should be the total number of bytes sent over the wire, including the request line (HTTP/1.1), framing (HTTP/2 and HTTP/3), headers, and request body if any. | `114`; `702` |
| `http.response.body.size` | long | (stable) The size of the response payload body in bytes. This is the number of bytes transferred excluding headers and is often, but not always, present as the [Content-Length﻿](https://www.rfc-editor.org/rfc/rfc9110.html#field.content-length) header. For requests using transport encoding, this should be the compressed size. | `3495` |
| `http.response.header.__key__` | string | (stable) HTTP response headers, `__key__` being the lowercase HTTP header name, for example, "http.response.header.content-type". The value is a string. If multiple headers have the same name or multiple header values, the values will be comma-separated into a single string. | `909`; `text/html; charset=utf-8`; `abc, def` |
| `http.response.range_end_value` | long | (experimental) When the response contains the HTTP Content-Range header, this field contains the range end value. | `499`; `1999` |
| `http.response.range_start_value` | long | (experimental) When the response contains the HTTP Content-Range header, this field contains the range start value. | `0`; `1000` |
| `http.response.reason_phrase` | string | (experimental) The HTTP reason phrase (HTTP1 only). | `Not found` |
| `http.response.size` | long | (experimental) The total size of the response in bytes. This value should be the total number of bytes sent over the wire, including the status line (HTTP/1.1), framing (HTTP/2 and HTTP/3), headers, and response body and trailers if any. | `251`; `608` |
| `http.response.status_code` | long | (stable) [HTTP response status code﻿](https://tools.ietf.org/html/rfc7231#section-6). | `200` |
| `http.response.time_to_first_byte` | double | (experimental) Time between the browser requesting a page and when it receives the first byte of information from the server. | `0.022`; `0.071` |
| `http.route` | string | (stable) The matched route (path template in the format used by the respective server framework). | `/users/:userID?`; `Home/Index/{id?}` |

#### HTTP resource fields

| Attribute | Type | Description | Examples |
| --- | --- | --- | --- |
| `http.server_name` | string | (resource) (experimental) The server name as configured by the webserver if available. If no such name exists, this is the local hostname and bound port. In Kubernetes, the base pod name is used. | `MyServer`; `localhost:8000` |

### Kubernetes

#### Kubernetes fields

| Attribute | Type | Description | Examples |
| --- | --- | --- | --- |
| `k8s.cluster.name` | string | (resource) (stable) The user-defined name of the cluster in Dynatrace. Doesn't need to be unique or immutable. Tags: `permission` `primary-field` | `unguard-dev`; `acme-prod10` |
| `k8s.cluster.uid` | string | (resource) (stable) A pseudo-ID for the cluster, by default set to the UID of the kube-system namespace. | `1c7a24c7-ff51-46e0-bcc9-c52637ceec57` |
| `k8s.configmap.name` | string | (resource) (experimental) Name of the ConfigMap. | `my-configmap` |
| `k8s.container.name` | string | (resource) (stable) The name of the container from the pod specification; must be unique within a pod. Container runtime usually uses different globally unique name (`container.name`). | `redis` |
| `k8s.container.type` | string | (resource) (experimental) The type of the Kubernetes container. | `app`; `init`; `sidecar`; `ephemeral` |
| `k8s.cronjob.name` | string | (resource) (experimental) Name of the CronJob. | `my-cronjob` |
| `k8s.customresourcedefinition.name` | string | (resource) (experimental) Name of the CustomResourceDefinition. | `dynakubes.dynatrace.com` |
| `k8s.daemonset.name` | string | (resource) (experimental) Name of the DaemonSet. | `my-daemonset` |
| `k8s.deployment.name` | string | (resource) (experimental) Name of the Deployment. | `my-deployment` |
| `k8s.deploymentconfig.name` | string | (resource) (experimental) Name of the DeploymentConfig. | `my-deploymentconfig` |
| `k8s.dynakube.name` | string | (resource) (experimental) Name of the DynaKube. | `my-dynakube` |
| `k8s.edgeconnect.name` | string | (resource) (experimental) Name of the EdgeConnect. | `my-edgeconnect` |
| `k8s.horizontalpodautoscaler.name` | string | (resource) (experimental) Name of the HorizontalPodAutoscaler. | `my-horizontalpodautoscaler` |
| `k8s.ingress.name` | string | (resource) (experimental) Name of the Ingress. | `my-ingress` |
| `k8s.job.name` | string | (resource) (experimental) Name of the Job. | `my-job` |
| `k8s.namespace.name` | string | (resource) (stable) The name of the namespace that the pod is running in. Tags: `permission` `primary-field` | `default`; `kube-system` |
| `k8s.namespace.uid` | string | (resource) (experimental) The UID of the namespace. | `bfb1ba44-3bcb-467d-a2dc-188fd74d1db5` |
| `k8s.networkpolicy.name` | string | (resource) (experimental) Name of the NetworkPolicy. | `my-networkpolicy` |
| `k8s.node.name` | string | (resource) (stable) Name of the node. | `cluster-pool-1-c3c7423d-azth` |
| `k8s.persistentvolume.name` | string | (resource) (experimental) Name of the PersistentVolume. | `my-persistentvolume` |
| `k8s.persistentvolumeclaim.name` | string | (resource) (experimental) Name of the PersistentVolumeClaim. | `my-persistentvolumeclaim` |
| `k8s.pod.deletion_timestamp` | timestamp | (resource) (experimental) The RFC 3339 date and time at which the Pod will be deleted. | `2026-04-01T10:15:30Z` |
| `k8s.pod.name` | string | (resource) (stable) The name of the pod. | `checkoutservice-7895755b94-mzs5m` |
| `k8s.pod.phase` | string | (resource) (experimental) The pod phase is a simple status showing where a Pod is in its lifecycle. | `Failed`; `Pending`; `Running`; `Succeeded`; `Unknown` |
| `k8s.pod.uid` | string | (resource) (stable) The UID of the pod. | `275ecb36-5aa8-4c2a-9c47-d8bb681b9aff` |
| `k8s.replicaset.name` | string | (resource) (experimental) Name of the ReplicaSet. | `my-replicaset` |
| `k8s.replicationcontroller.name` | string | (resource) (experimental) Name of the ReplicationController. | `my-replicationcontroller` |
| `k8s.secret.name` | string | (resource) (experimental) Name of the Secret. | `my-secret` |
| `k8s.service.name` | string | (resource) (stable) The name of the Kubernetes service. | `my-service` |
| `k8s.statefulset.name` | string | (resource) (experimental) Name of the StatefulSet. | `my-statefulset` |
| `k8s.workload.kind` | string | (resource) (stable) The type of the workload. The value is the Kubernetes object kind of the workload in lowercase. | `deployment`; `statefulset`; `cronjob`; `job`; `daemonset`; `replicaset` |
| `k8s.workload.name` | string | (resource) (stable) The name of the workload. | `checkoutservice` |
| `k8s.workload.uid` | string | (resource) (experimental) The UID of the workload. | `786a41e4-e673-44bb-bb30-18888f797a2b` |

`k8s.pod.phase` MUST be one of the following:

| Value | Description |
| --- | --- |
| `Failed` | At least one container terminated with an error (non-zero exit code). |
| `Pending` | Pod is created but not yet running. |
| `Running` | Pod is scheduled on a node and at least one container is running. |
| `Succeeded` | All containers finished successfully (exit code 0) and won’t restart. |
| `Unknown` | Pod state cannot be determined (usually communication issue with node). |

#### Kubernetes custom labels and annotations fields

| Attribute | Type | Description | Examples |
| --- | --- | --- | --- |
| `k8s.namespace.annotation.__attribute_name__` | string | (resource) (experimental) Kubernetes namespace annotation that should be enriched on ingest signals and service metrics. The **attribute_name** is a placeholder that can freely be chosen. | `k8s.namespace.annotation.team=a_team` |
| `k8s.namespace.label.__attribute_name__` | string | (resource) (experimental) Kubernetes namespace label that should be enriched on ingest signals and service metrics. The **attribute_name** is a placeholder that can freely be chosen. | `k8s.namespace.label.env=dev` |
| `k8s.pod.annotation.__attribute_name__` | string | (resource) (experimental) Kubernetes pod annotation that should be enriched on ingest signals and service metrics. The **attribute_name** is a placeholder that can freely be chosen. | `k8s.pod.annotation.team=a_team` |
| `k8s.pod.label.__attribute_name__` | string | (resource) (experimental) Kubernetes pod label that should be enriched on ingest signals and service metrics. The **attribute_name** is a placeholder that can freely be chosen. | `k8s.pod.label.env=dev` |
| `k8s.workload.annotation.__attribute_name__` | string | (resource) (experimental) Kubernetes workload annotation that should be enriched on ingest signals and service metrics. The **attribute_name** is a placeholder that can freely be chosen. | `k8s.workload.annotation.team=a_team` |
| `k8s.workload.label.__attribute_name__` | string | (resource) (experimental) Kubernetes workload label that should be enriched on ingest signals and service metrics. The **attribute_name** is a placeholder that can freely be chosen. | `k8s.workload.label.env=dev` |

### Log events

Fields relevant for log events

#### Log event fields

| Attribute | Type | Description | Examples |
| --- | --- | --- | --- |
| `log.file.name` | string | (experimental) The basename of the file. | `messages`; `agent.log` |
| `log.file.path` | string | (experimental) The full path to the file. | `/var/log/messages`; `/var/log/dynatrace/agent.log` |
| `log.iostream` | string | (stable) The I/O stream to which the log was emitted. | `stdout`; `stderr` |
| `log.logger` | string | (experimental) The name of the logger inside an application. This name is usually the name of the class that initialized the logger, but it can be a custom name. | `main.logger`; `kafka.server.KafkaServer` |
| `log.raw_level` | string | (experimental) The original severity level of the log entry as recorded by the source, before standardization into the log.level format.  | `silly`; `verbose` |
| `log.record.uid` | string | (experimental) Unique identifier of the log record. Records sharing the same uid are considered duplicates and may be safely deduplicated. Two distinct log records MUST have different uid values. When logs are ingested from an external tool, this attribute will hold the original vendor log ID. | `c42dbd31-17b5-4270-b1a7-824a52e0d0e9` |
| `log.source` | string | (stable) Human-readable attribute that identifies a log stream. Tags: `permission` | `/var/log/messages`; `Windows Event Log`; `Docker Container Output`; `stdout` |
| `log.source.file_status` | string | (experimental) The field represents the current monitoring state of a log source. | `OK`; `NOT_EXIST`; `BINARY` |
| `log.source.ingest_status` | string | (experimental) The field represents the log content ingestion status. | `Ingested`; `Not ingested`; `Partially ingested` |
| `log.source.origin` | string | (stable) The log source origin indicates where the log derives from. | `CUSTOM`; `IIS_LOG_DETECTOR` |
| `loglevel` | string | (stable) The log event severity level. | `ERROR`; `INFO`; `TRACE` |

1The log.raw_level can vary in type depending on the log entry. It may be represented as a string in some cases or as an integer (for example, 30, 40, 50) in others.

2Can contain, for example, a file path, standard output, or an URI etc., depending on the log stream type. The value should be stable for one logical source (for example, not affected by log file rotation digits).

`log.iostream` MUST be one of the following:

| Value | Description | Display name |
| --- | --- | --- |
| `stderr` | std_err | Standard Error |
| `stdout` | std_out | Standard Out |

`log.source.origin` MUST be one of the following:

| Value | Description | Display name |
| --- | --- | --- |
| `CONTAINER_LOG_DETECTOR` | Container log detector. | Container Log Detector |
| `CUSTOM_LOG` | Custom log source configuration. | Custom Log |
| `EVENT_CHANNEL_DETECTOR` | Event Log channel detector. | Event Log Channel Detector |
| `IIS_LOG_DETECTOR` | IIS log detector. | IIS Log Detector |
| `JOURNALD_LOG_DETECTOR` | Journald log detector. | Journald Log Detector |
| `OPEN_LOG_DETECTOR` | Open log file detector. | Open Log Detector |
| `SYSTEM_LOG_DETECTOR` | System log detector. | System Log Detector |

`loglevel` MUST be one of the following:

| Value | Description | Display name |
| --- | --- | --- |
| `ALERT` | alert | Alert |
| `CRITICAL` | critical | Critical |
| `DEBUG` | debug | Debug |
| `EMERGENCY` | emergency | Emergency |
| `ERROR` | error | Error |
| `FATAL` | fatal | Fatal |
| `INFO` | info | Info |
| `NONE` | none | No level |
| `NOTICE` | notice | Notice |
| `SEVERE` | severe | Severe |
| `TRACE` | trace | Trace |
| `WARN` | warn | Warn |

### Metric

#### Metric fields

| Attribute | Type | Description | Examples |
| --- | --- | --- | --- |
| `metric.key` | string | (stable) The identifier of a metric, grouping numeric measurements that share the same measurement semantics (i.e. were measured "the same way".)Tags: `permission` | `dt.host.cpu.usage` |
| `metric.type` | string | (stable) Identifies the type of metric and therefore the timeseries rollup functions it supports. | `summary_stats` |

`metric.type` MUST be one of the following:

| Value | Description | Display name |
| --- | --- | --- |
| `histogram` | Identifies a metrics record supporting minimum, maximum, average, sum, count, and percentile timeseries rollup functions. | Histogram |
| `summary_stats` | Identifies a metrics record supporting minimum, maximum, average, sum, and count timeseries rollup functions. | Summary Stats |

### Network

#### Network fields

These attributes may be used for any network related operation.

| Attribute | Type | Description | Examples |
| --- | --- | --- | --- |
| `network.carrier.name` | string | (experimental) The mobile carrier name. | `Magenta`; `AT&T` |
| `network.connection.subtype` | string | (experimental) Further details that specify `network.connection.type`, such as the cellular or WI-FI technology. | `lte`; `802.11x` |
| `network.connection.type` | string | (experimental) The internet connection type. | `cell`; `wifi` |
| `network.local.address` | ipAddress | (experimental) Local address of the network connection. | `10.102.0.45` |
| `network.peer.ip` | ipAddress | (experimental) The immediate peer IP address of the network connection. This is the IP address of the other side of the socket connection. | `140.78.100.116`; `172.16.11.1`; `2a01:468:1000:9::140` |
| `network.peer.port` | long | (experimental) The immediate peer port number of the network connection. This is the port number of the other side of the socket connection. | `49158`; `65531`; `443` |
| `network.protocol.name` | string | (stable) [OSI Application Layer﻿](https://osi-model.com/application-layer/) or non-OSI equivalent. | `amqp`; `http`; `mqtt` |
| `network.protocol.number` | long | (experimental) The IANA protocol number of the traffic. For more information, see [Assigned Internet Protocol Numbers﻿](https://www.iana.org/assignments/protocol-numbers/protocol-numbers.xhtml). | `3`; `10` |
| `network.protocol.version` | string | (experimental) Version of the application layer protocol used. | `1.1`; `3.1.1` |
| `network.proxy_chain` | record[] | (experimental) Information about proxies or load balancers between a client and a server, parsed out from `Forwarded` or `X-Forwarded-For (XFF)` HTTP headers. Each element in the list is a record with `ip` (type ipAddress) and `port` (type long) attributes that denote the intermediary. Port is optional; if it's not available, no `port` attribute is present in the record. | `[{'ip': '172.16.1.80', 'port': 3128}, {'ip': '18.66.233.23'}, {'ip': '2001:db8::aa:bb'}]` |
| `network.transport` | string | (stable) [OSI Transport Layer﻿](https://osi-model.com/transport-layer/) or [Inter-process Communication method﻿](https://en.wikipedia.org/wiki/Inter-process_communication) | `tcp`; `udp` |
| `network.type` | string | (stable) [OSI Network Layer﻿](https://osi-model.com/network-layer/) or non-OSI equivalent. | `ipv4`; `ipv6` |

`network.connection.type` has the following list of well-known values. If one of them applies, then the respective value MUST be used, otherwise a custom value MAY be used.

| Value | Description | Display name |
| --- | --- | --- |
| `cell` | cell | Cellular |
| `unavailable` | unavailable | Unavailable |
| `unknown` | unknown | Unknown |
| `wifi` | wifi | Wi-Fi |
| `wired` | wired | Wired |

`network.transport` has the following list of well-known values. If one of them applies, then the respective value MUST be used, otherwise a custom value MAY be used.

| Value | Description | Display name |
| --- | --- | --- |
| `inproc` | In-process communication.  | In-Process |
| `other` | Something else (non-IP-based). | Other |
| `pipe` | Named or anonymous pipe. | Pipe |
| `tcp` | TCP | TCP |
| `udp` | UDP | UDP |
| `unix` | Unix domain socket. | Unix Domain Socket |

1Signals that there is only in-process communication not using a "real" network protocol in cases where network attributes would typically be expected. Usually, all other network attributes can be left out.

`network.type` has the following list of well-known values. If one of them applies, then the respective value MUST be used, otherwise a custom value MAY be used.

| Value | Description | Display name |
| --- | --- | --- |
| `ipv4` | IPv4 | IPv4 |
| `ipv6` | IPv6 | IPv6 |

### OS

The os namespace contains information on the operating system running an application.

#### OS fields

| Attribute | Type | Description | Examples |
| --- | --- | --- | --- |
| `os.architecture` | string | (resource) (experimental) Architecture of the CPU, discovered from the operating system. | `X86` |
| `os.name` | string | (resource) (stable) The OS name in a short, human-readable format. | `iOS` |
| `os.type` | string | (resource) (experimental) Type of discovered operating system. | `LINUX`; `WINDOWS` |
| `os.version` | string | (resource) (stable) The complete OS version, including patch, build, and other information. | `15.3.1`; `Ubuntu 16.04.7 LTS (Xenial Xerus) (kernel 4.15.0-206-generic)`; `Windows Server 2022 Datacenter 21H2 2009, ver. 10.0.20348` |

### Primary Grail tags

#### Primary Grail tags fields

Primary Grail tags are a small set of important, customer-selected tags—such as Kubernetes labels, AWS/Azure tags, or key organizational attributes—that Dynatrace automatically attaches to all raw telemetry data at ingest, using the `primary_tags.*` prefix. This enrichment enables fast, consistent filtering, grouping, and permission management across all data, without complex joins or proprietary tagging rules. Primary Grail tags are centrally configured and ensure that cloud-native and business-relevant metadata is always available for queries, dashboards, and access control.

| Attribute | Type | Description | Examples |
| --- | --- | --- | --- |
| `primary_tags.__key__` | string | (resource) (experimental) Primary Grail tags are used to tag a resource in a meaningful way. `__key__` is populated with the tag name, for example, `primary_tags.ownership`. In case of single-value tags, the value is a string. In case of multi-value tags, the value is an array of strings. | `team-alpha`; `team-bravo` |

### Process

#### Process fields

| Attribute | Type | Description | Examples |
| --- | --- | --- | --- |
| `process.bitness` | string | (resource) (experimental) The architecture of the monitored entity in terms of how many bits compose a basic value. | `64` |
| `process.command` | string | (resource) (experimental) The command used to launch the process (the command name). On Linux-based systems, can be set to the zeroth string in `/proc/[pid]/cmdline`. On Windows, can be set to the first parameter extracted from `GetCommandLineW`. | `cmd/otelcol`; `python3`; `cmd.exe` |
| `process.command_args` | string[] | (resource) (experimental) All the command arguments (including the command/executable itself) as received by the process. On Linux-based systems, can be set according to the list of null-delimited strings extracted from `/proc/[pid]/cmdline`. For libc-based executables, this would be the full argv vector passed to main. | `['/usr/bin/python3', 'script.py', '--verbose', '--output', '/tmp/results.json']`; `['C:\\Windows\\System32\\cmd.exe', '/c', 'whoami']` |
| `process.command_line` | string | (resource) (experimental) The full command used to launch the process as a single string representing the full command. On Windows, can be set to the result of `GetCommandLineW`. Do not set this if you have to assemble it just for monitoring; use `process.command_args` instead. | `/usr/bin/python3 script.py --verbose --output /tmp/results.json`; `C:\Windows\System32\cmd.exe /c whoami` |
| `process.containerized` | boolean | (resource) (experimental) True if given process is running inside container. | |
| `process.end` | timestamp | (resource) (experimental) Timestamp of when the process terminated, in ISO 8601 format with millisecond precision and UTC timezone. Only populated in process termination events or in retrospective enrichment. On Windows, available via `GetProcessTimes`. | `2025-01-15T10:35:22.417Z` |
| `process.executable.name` | string | (resource) (experimental) The name of the process executable. On Linux based systems, can be set to the `Name` in `proc/[pid]/status`. On Windows, can be set to the base name of `GetProcessImageFileNameW`. | `otelcol` |
| `process.executable.path` | string | (resource) (experimental) The full path to the process executable. On Linux-based systems, can be set to the target of `proc/[pid]/exe`. On Windows, can be set to the result of `GetProcessImageFileNameW`. | `/usr/bin/cmd/otelcol` |
| `process.has_public_traffic` | boolean | (resource) (experimental) Indicates whether the process has public traffic detected via eBPF Discovery.  | `true` |
| `process.listen_ports` | array | (resource) (experimental) An array of open listen ports. | `50000`; `50001`; `50002`; `50003` |
| `process.metadata` | record | (resource) (experimental) It contains a diagnostic collection of input parameters that were used or could have been used in assigning processes to the process entity. | `NODE_JS_APP_BASE_DIRECTORY:C:/home/site/wwwroot` |
| `process.metadata.id_keys` | array | (resource) (experimental) Keys of non-ignored input parameters used to calculate the process entity ID. | `['NODE_JS_APP_BASE_DIRECTORY', 'EXE_NAME', 'PYTHON_SCRIPT_PATH']` |
| `process.name` | string | (resource) (experimental) The name of the Smartscape process. | `java`; `nginx`; `python3` |
| `process.parent.command_args` | string[] | (resource) (experimental) All the command arguments (including the command/executable itself) as received by the parent process. | `['/usr/bin/bash', '-l']`; `['C:\\Windows\\explorer.exe']` |
| `process.parent.command_line` | string | (resource) (experimental) The full command line used to launch the parent process. | `/usr/bin/bash -l`; `C:\Windows\explorer.exe` |
| `process.parent.end` | timestamp | (resource) (experimental) Timestamp of when the parent process terminated, in ISO 8601 format. May be empty if the parent process is still running. | `2025-01-15T12:00:00.000Z` |
| `process.parent.executable.name` | string | (resource) (experimental) The name of the parent process executable. | `bash`; `explorer.exe` |
| `process.parent.executable.path` | string | (resource) (experimental) Full filesystem path to the parent process executable, including the filename. | `/usr/bin/bash`; `C:\Windows\explorer.exe` |
| `process.parent.pid` | long | (resource) (experimental) Operating system process identifier of the parent process. Subject to the same PID reuse caveat as `process.pid`. | `1`; `5678` |
| `process.parent.start` | timestamp | (resource) (experimental) Timestamp of when the parent process was started, in ISO 8601 format. | `2025-01-15T08:00:00.000Z` |
| `process.parent.unique_id` | string | (resource) (experimental) Globally unique identifier for the parent process instance. Same generation mechanism and uniqueness guarantees as `process.unique_id`. | `c3d2e1f0-9a8b-7c6d-5e4f-3a2b1c0d9e8f` |
| `process.parent.user.id` | string | (resource) (experimental) The user ID under which the parent process was executing. | `0`; `S-1-5-18` |
| `process.parent.working_directory` | string | (resource) (experimental) The working directory of the parent process at its creation time. | `/root`; `C:\Windows\System32` |
| `process.pid` | long | (resource) (experimental) Process Identifier (PID) as observed by the monitored process. | `1234` |
| `process.start` | timestamp | (resource) (experimental) Timestamp of when the process was started, in ISO 8601 format with millisecond precision and UTC timezone. On Linux, derivable from `/proc/[pid]/stat` start time combined with system boot time. On Windows, available via `GetProcessTimes`. | `2025-01-15T10:30:00.000Z` |
| `process.unique_id` | string | (resource) (experimental) Globally unique identifier for this specific process instance. Unlike `process.pid`, this value is never reused and uniquely identifies the process across its entire lifetime. Generation mechanism is implementation-defined (for example, UUID, hash of pid+start_time+host_id, Sysmon ProcessGuid). | `8a4f500d-1ca8-5d73-a7f3-1b2c4e5f6a7b` |
| `process.user.id` | string | (resource) (experimental) The user ID under which the process is executing. On Linux, this is the numeric UID (for example, from `/proc/[pid]/status` Uid field, real UID). On Windows, this is the SID of the process token owner. Stored as string to accommodate both numeric UIDs and Windows SID format. | `1000`; `0`; `S-1-5-21-1234567890-1234567890-1234567890-1001` |
| `process.working_directory` | string | (resource) (experimental) The working directory of the process at creation time. On Linux, corresponds to `/proc/[pid]/cwd` at process start. Captures the initial state (subsequent `chdir()` calls are not reflected.) Includes a trailing separator where the OS convention dictates one. | `/home/user/project`; `C:\Users\admin\Documents` |

1This field is supported only on Linux hosts with eBPF Discovery enabled and OneAgent installed on the host.

### Service

#### Service fields

| Attribute | Type | Description | Examples |
| --- | --- | --- | --- |
| `service.name` | string | (resource) (stable) The logical name of the service. | `shoppingcart` |
| `service.namespace` | string | (resource) (experimental) A string value helping to distinguish a group of services, for example the team, system, or application the service belongs to. Scopes `service.name` so that two services can share a name only if they are in different namespaces. For example, a `Shop` namespace and a `Checkout` namespace could each have their own `frontend` service without collision. Services with no namespace must have globally unique names or be split by other attributes such as `k8s.cluster.uid` and `k8s.namespace.name`. | `Shop`; `Checkout` |

### Span

#### Span fields

| Attribute | Type | Description | Examples |
| --- | --- | --- | --- |
| `span.alternate_parent_id` | uid | (experimental) The alternative `span.id` of this span's parent span. If a trace is monitored by more tracing systems (for example, OneAgent and OpenTelemetry), there might be two parent spans. If the two parent spans differ, `span.parent_id` holds the ID of the parent span originating from same tenant of the span while `span.alternate_parent_id` holds the other parent span ID. The `span.alternate_parent_id` is an 8-byte ID and hex-encoded if shown as a string. | `f76281848bd8288c` |
| `span.events` | record[] | (stable) A collection of events. An event is an optional time-stamped annotation of the span and consists of a name and key-value pairs. | |
| `span.exit_by_exception_id` | uid | (stable) The `exception.id` of the exception the its `span.events` with the current span exited. The referenced exception has set the attribute `exception.escaped` to true. | |
| `span.id` | uid | (stable) A unique identifier for a span within a trace. The `span.id` is an 8-byte ID and hex-encoded if shown as a string. | `f76281848bd8288c` |
| `span.is_exit_by_exception` | boolean | (stable) Set to `true` if an exception exited the span. If set to `false`, the span has exception events, but none exited the span. | |
| `span.is_subroutine` | boolean | (experimental) If set to `true`, it indicates that this span is a subroutine of its parent span. The spans represent functions running on the same thread on the same call stack. | |
| `span.kind` | string | (stable) Distinguishes between spans generated in a particular context. | `server` |
| `span.links` | record[] | (stable) A collection of links. A link is a reference from this span to a whole trace or a span in the same or different trace. | |
| `span.name` | string | (stable) The span name identifies the work represented by the span, for example, the route in an HTTP controller, an RPC method name, a function name, or the name of a subtask or stage within a larger computation. | `prepareOrderItemsAndShippingQuoteFromCart`; `org.example.CheckoutService/PlaceOrder`; `orders process`; `GET /products/{product_id}`; `HTTP POST` |
| `span.parent_id` | uid | (stable) The `span.id` of this span's parent span. The `span.parent_id` is an 8-byte ID and hex-encoded if shown as a string. | `f76281848bd8288c` |
| `span.status_code` | string | (stable) Defines the status of a span, predominantly used to indicate a processing error. This field is absent if the reported span status is `unset`. | `error` |
| `span.status_message` | string | (experimental) An optional text that can provide a descriptive error message in case the `span.status_code` is `error`. | `Connection closed before message completed`; `Error sending request for url` |
| `span.timing.cpu` | duration | (stable) The overall CPU time spent executing the span, including the CPU times of child spans that are running on the same thread on the same call stack. | |
| `span.timing.cpu_self` | duration | (stable) The CPU time spent exclusively on executing this span, not including the CPU times of any children. | |

`span.kind` MUST be one of the following:

| Value | Description | Display name |
| --- | --- | --- |
| `client` | Indicates that the span describes a request to some remote service. | Client |
| `consumer` | Indicates that a span describes a child of an asynchronous `producer` request. | Consumer |
| `internal` | Default Value. Indicates that the span represents an internal operation. | Internal |
| `link` | Indicates that the span describes a Dynatrace link node. | Link |
| `producer` | Indicates that the span describes the initiator of an asynchronous request. | Producer |
| `server` | Indicates that the span covers server-side handling of a synchronous RPC or other remote request. | Server |

`span.status_code` MUST be one of the following:

| Value | Description | Display name |
| --- | --- | --- |
| `error` | An error happened while processing the span. | Error |
| `ok` | The span was explicitly validated as having completed successfully, despite maybe even containing information about an error. | OK |

### Span event

#### Span event fields

| Attribute | Type | Description | Examples |
| --- | --- | --- | --- |
| `span_event.name` | string | (stable) Some span events have a defined semantics based on the name of the span event. | `exception` |

`span_event.name` has the following list of well-known values. If one of them applies, then the respective value MUST be used, otherwise a custom value MAY be used.

| Value | Description | Display name |
| --- | --- | --- |
| `bizevent` | Indicates that the span event represents a business event | Business Event |
| `exception` | Indicates that the span event represents an exception | Exception |
| `feature_flag` | Indicates that the span event represents a feature flag | Feature Flag |

#### Reference

[Language Independent Interface Types For OpenTelemetry﻿](https://github.com/open-telemetry/opentelemetry-proto/blob/main/opentelemetry/proto/trace/v1/trace.proto)

### Threat

The `threat.*` namespace provides structured fields for threat intelligence
data. These are signal-level fields that annotate individual security events
alongside the `finding.*` fields.

Sub-namespaces:

- **`threat.attack.*`**—MITRE ATT&CK classification (tactic, technique,

sub-technique). Scoped exclusively to the
[MITRE ATT&CK framework﻿](https://attack.mitre.org/). Future sibling
namespaces (`threat.atlas.*`, `threat.kill_chain.*`) will cover other
classification frameworks.

- **`threat.report.*`**—Identity and metadata for threat intelligence reports

ingested from external platforms (AlienVault OTX, CrowdStrike Falcon
Intelligence, STIX feeds, etc.).

- **`threat.actor.*`**—Threat actor attribution information.
- **`threat.target.*`**—Targeted geographies and industry verticals.
- **`threat.malware.*`**—Malware families associated with the reported activity.
- **`threat.observables.*`**—Typed arrays of security observables (indicators

of compromise) extracted from a threat report: IP addresses, domains, URLs,
file hashes, email addresses, and CVEs.

#### Concept: Threat intelligence report

A **threat intelligence report** is a curated, structured publication produced by
an analyst or a threat intelligence platform (TIP). It groups related threat
intelligence objects—indicators of compromise, malware descriptions, actor
attribution, TTPs, and vulnerabilities—under a single editorial context, with a
title, publisher, and timestamps.

This is **not**:

- A PDF document or narrative report
- A file submission ("reporting a suspicious file")—that is a `file` observable

or a malware-analysis record

- The result of a query or detection—those are findings or alerts

Concrete examples of a threat intelligence report in this sense:

- An [AlienVault OTX﻿](https://otx.alienvault.com/) **pulse**
- A [CrowdStrike Falcon Intelligence﻿](https://www.crowdstrike.com/en-us/platform/threat-intelligence/adversary-intelligence/) malware analysis report
- A [STIX 2.1 `report` object﻿](https://docs.oasis-open.org/cti/stix/v2.1/os/stix-v2.1-os.html#_n8bjzg75yjbv) delivered via a TAXII feed

The `threat.report.*` fields capture the report's **identity and provenance**
(who published it, when, what it covers). The `threat.observables.*` fields
capture the **indicators** extracted from the report. Together they let consumers
correlate updates to the same report, filter by publisher, and link back to the
source for full context.

**Standard references:**

- [STIX 2.1 Report SDO﻿](https://docs.oasis-open.org/cti/stix/v2.1/os/stix-v2.1-os.html#_n8bjzg75yjbv)
- [OCSF OSINT Inventory Info (nearest equivalent)﻿](https://schema.ocsf.io/1.8.0/classes/osint_inventory_info)
- [ECS threat fields (indicator-centric, no report concept)﻿](https://www.elastic.co/docs/reference/ecs/ecs-threat)

#### MITRE ATT&CK fields

Structured MITRE ATT&CK classification fields for security detection events. These fields carry the tactic, technique, and sub-technique identifiers that describe adversary behavior observed in a detection event, classified according to the [MITRE ATT&CK framework﻿](https://attack.mitre.org/). All fields are signal-level: they annotate individual detection events. The threat.attack.* namespace is scoped to MITRE ATT&CK. Other threat classification frameworks use sibling namespaces, for example, threat.atlas.*, threat.kill_chain.*). Field names use plural form (.ids, .names) consistent with the SD array naming convention. Name fields are optional companions to their .ids counterparts: when populated, names[i] must be the human-readable label for ids[i] (positional correspondence). Omit name fields entirely when the producing source does not provide names; don't populate names without the corresponding IDs.

| Attribute | Type | Description | Examples |
| --- | --- | --- | --- |
| `threat.attack.subtechnique.ids` | string[] | (experimental) MITRE ATT&CK sub-technique identifiers for this detection, in T{parent}.{sub} dotted format. Independent of threat.attack.technique.ids—no positional alignment is assumed or required. The parent technique is encoded in the sub-technique ID itself, for example, T1059.003 belongs to technique T1059). Omit when no sub-technique information is available; don't use empty string placeholders. Sub-technique names are derivable from IDs via the ATT&CK knowledge base. DQL filter example: array.contains(threat.attack.subtechnique.ids, "T1059.003") | `['T1059.003']`; `['T1059.003', 'T1078.002']` |
| `threat.attack.subtechnique.names` | string[] | (experimental) Human-readable names of the MITRE ATT&CK sub-techniques for this detection. Optional companion to threat.attack.subtechnique.ids. When populated, elements must correspond positionally to threat.attack.subtechnique.ids: names[i] is the display name for ids[i]. No specific ordering of the array is required. Omit when the producing source does not provide sub-technique names; don't use placeholder values. Names can be derived from IDs using the ATT&CK knowledge base. | `['Windows Command Shell']`; `['Windows Command Shell', 'Domain Accounts']` |
| `threat.attack.tactic.ids` | string[] | (experimental) MITRE ATT&CK tactic identifiers for this detection, in TA-prefixed format. A detection may map to zero or more tactics. Omit or set to an empty array when tactic information is unavailable from the producing source. Tactic names can be derived from IDs using the ATT&CK knowledge base. DQL filter example: array.contains(threat.attack.tactic.ids, "TA0002") | `['TA0002']`; `['TA0002', 'TA0004']` |
| `threat.attack.tactic.names` | string[] | (experimental) Human-readable names of the MITRE ATT&CK tactics for this detection. Optional companion to threat.attack.tactic.ids. When populated, elements must correspond positionally to threat.attack.tactic.ids: names[i] is the display name for ids[i]. No specific ordering of the array is required. Omit when the producing source does not provide tactic names; don't use placeholder values. Names can be derived from IDs using the ATT&CK knowledge base. | `['Execution']`; `['Execution', 'Privilege Escalation']` |
| `threat.attack.technique.ids` | string[] | (experimental) MITRE ATT&CK technique identifiers for this detection, in T-prefixed format. A detection may map to zero or more techniques. The primary pivot field for ATT&CK heat maps and technique coverage dashboards. Technique names can be derived from IDs using the ATT&CK knowledge base. DQL filter example: array.contains(threat.attack.technique.ids, "T1059") | `['T1059']`; `['T1059', 'T1078']` |
| `threat.attack.technique.names` | string[] | (experimental) Human-readable names of the MITRE ATT&CK techniques for this detection. Optional companion to threat.attack.technique.ids. When populated, elements must correspond positionally to threat.attack.technique.ids: names[i] is the display name for ids[i]. No specific ordering of the array is required. Omit when the producing source does not provide technique names; don't use placeholder values. Names can be derived from IDs using the ATT&CK knowledge base. | `['Command and Scripting Interpreter']`; `['Command and Scripting Interpreter', 'Valid Accounts']` |
| `threat.attack.version` | string | (experimental) Version of the MITRE ATT&CK framework used to classify this detection. Useful for audit and reproducibility, since tactic and technique IDs can be added or renumbered across major ATT&CK versions. Some producers don't embed the framework version in their event payloads; omit when version provenance can't be reliably determined. Use bare version numbers without a "v" prefix. | `14.1`; `15.1`; `16.0` |

#### Threat intelligence report fields

Identity and metadata fields for threat intelligence reports ingested from external platforms (for example, AlienVault OTX, CrowdStrike Falcon Intelligence, STIX feeds). These fields describe the report itself—who published it, when, and what topic it covers. They complement the threat.attack.* fields, which describe the MITRE ATT&CK classification of the adversary behavior covered in the report.

| Attribute | Type | Description | Examples |
| --- | --- | --- | --- |
| `threat.report.author` | string | (experimental) Name of the author or team that published the report. Omit when not provided by the source platform. | `AlienVault`; `CrowdStrike Intelligence Team`; `FireEye, Inc.` |
| `threat.report.description` | string | (experimental) Summary or abstract of the threat intelligence report. Producers should truncate to 2 KB to stay within Grail field size limits; full content belongs in a linked document referenced via threat.report.references.urls. | `Threat actors have compromised several @antv-scoped packages on npm...` |
| `threat.report.id` | string | (experimental) Vendor-assigned unique identifier for this threat intelligence report. Stable across report updates; use to correlate modified versions of the same report. Format varies by provider (for example, opaque ID string, base64, STIX report– UUID). | `6a0c1b289f4fe8b7bdf00a84`; `YWdhdXNsMjYwNjE0`; `report--f2b63e80-b523-4747-a069-35c002c690db` |
| `threat.report.name` | string | (experimental) Human-readable title of the threat intelligence report as provided by the source platform. May be a vendor reference code (for example, "CSA-260614") or a descriptive title. | `Active Supply Chain Attack Compromises Packages on npm`; `CSA-260614` |
| `threat.report.references.urls` | string[] | (experimental) External URLs referenced by or linking to the full report. May include the report's own URL on the source platform, blog posts, advisories, or research papers that underpin the report. | `['https://socket.dev/blog/antv-packages-compromised']`; `['https://falcon.crowdstrike.com/intelligence/reports/CSA-260614']` |
| `threat.report.tags` | string[] | (experimental) Free-form classification tags assigned to the report by the source platform. Useful for filtering and grouping reports by topic. Omit when not provided by the source platform. | `['supply chain attack', 'npm', 'credential theft']`; `['ransomware', 'lockbit', 'rdp']` |
| `threat.report.time.created` | timestamp | (experimental) Timestamp when the report was first created by the source platform. | `2026-05-19T08:11:20.341Z`; `2026-04-12T06:45:00Z`; `1747642280341000000` |
| `threat.report.time.updated` | timestamp | (experimental) Timestamp of the most recent modification to the report. Useful for detecting updated intelligence on the same report ID. | `2026-05-19T17:46:10.861Z`; `2026-04-14T11:20:00Z`; `1747684370861000000` |

#### Threat actor fields

Fields describing the threat actor (adversary group or individual) attributed to the activity covered in the threat intelligence report. Attribution is often uncertain; populate only when the source platform explicitly attributes the activity.

| Attribute | Type | Description | Examples |
| --- | --- | --- | --- |
| `threat.actor.names` | string[] | (experimental) Names of the threat actors attributed to the activity described in this report. Each entry may represent either a distinct co-attributed actor (e.g. two groups acting together) or an alternative name (alias) used for the same actor across different vendors or intelligence sources. Use the names as provided by the source platform. Omit when attribution is not provided or is explicitly uncertain. | `['SCATTERED SPIDER']`; `['BITWISE SPIDER']`; `['Leek Likho']`; `['Cozy Bear', 'APT29', 'Midnight Blizzard']` |

#### Threat targeting fields

Fields describing the geographies and industry verticals targeted by the adversary activity covered in the threat intelligence report. Populated from structured targeting metadata provided by the source platform.

| Attribute | Type | Description | Examples |
| --- | --- | --- | --- |
| `threat.target.countries.iso_codes` | string[] | (experimental) ISO 3166-1 alpha-2 codes of the countries targeted by the adversary activity. Uses the same two-letter country code representation as geo.country.iso_code, the platform-wide standard for country geography, so threat targeting can be correlated with geo-enriched data and rendered on maps without name normalization. Complements threat.target.countries.names (full English country names); the two arrays are independent and need not align positionally—either may be populated without the other. Omit when targeting information is not available. | `['US']`; `['DE', 'JP']`; `['US', 'GB']` |
| `threat.target.countries.names` | string[] | (experimental) Names of the countries targeted by the adversary activity. Use the full English country name as provided by the source platform. Omit when targeting information is not available. It is recommended to normalize country values to ISO 3166 standard names; non-standard values may not be processed correctly by consumers of this field. | `['United States of America']`; `['Germany', 'Japan']`; `['United States of America', 'United Kingdom of Great Britain and Northern Ireland']` |
| `threat.target.industries` | string[] | (experimental) Names of the industry verticals targeted by the adversary activity. Use the sector name as provided by the source platform. Omit when targeting information is not available. | `['Technology']`; `['Manufacturing']`; `['Financial Services', 'Healthcare']` |

#### Malware family fields

Fields identifying the malware families associated with the adversary activity described in the threat intelligence report. Populated from structured malware metadata provided by the source platform.

| Attribute | Type | Description | Examples |
| --- | --- | --- | --- |
| `threat.malware.families` | string[] | (experimental) Names of the malware families observed or attributed in this report. Use the canonical family name as provided by the source platform. Omit when no malware family information is available. | `['LockBit 3.0']`; `['ALPHV', 'BlackCat']`; `['Poison Ivy', 'PIVY Variant']` |

#### Threat observable fields

Typed arrays of security observables (indicators of compromise) extracted from threat intelligence reports. Each field holds all values of a single observable type, deduplicated before ingestion. Field names follow STIX 2.0 Cyber Observable (SCO) type naming (for example, domain-name -> domains, ipv4-addr/ipv6-addr -> ips).

| Attribute | Type | Description | Examples |
| --- | --- | --- | --- |
| `threat.observables.cves` | string[] | (experimental) CVE identifiers for vulnerabilities exploited or referenced in this report. Must use the canonical CVE-YYYY-NNNNN format. Deduplicate before ingestion. | `['CVE-2024-1234']`; `['CVE-2012-0158', 'CVE-2013-0422', 'CVE-2013-1347']` |
| `threat.observables.domains` | string[] | (experimental) Domain names observed as indicators of compromise. Includes fully-qualified domain names (FQDNs) and bare domain names. Deduplicate before ingestion. | `['t.m-kosche.com']`; `['evil.example.com', 'rdp-relay.backup-vault.eu']` |
| `threat.observables.emails` | string[] | (experimental) Email addresses observed as indicators of compromise (for example, attacker C2 contact addresses or phishing sender addresses). Deduplicate before ingestion. | `['c2@evil.com']` |
| `threat.observables.hashes.md5` | string[] | (experimental) MD5 file hashes observed as indicators of compromise. Values must be lowercase hexadecimal strings. Deduplicate before ingestion. | `['d41d8cd98f00b204e9800998ecf8427e']`; `['1a2b3c4d5e6f7a8b9c0d1e2f3a4b5c6d']` |
| `threat.observables.hashes.sha1` | string[] | (experimental) SHA-1 file hashes observed as indicators of compromise. Values must be lowercase hexadecimal strings. Deduplicate before ingestion. | `['1916faa365f2788b6e193514872d51a242876569']`; `['da39a3ee5e6b4b0d3255bfef95601890afd80709']` |
| `threat.observables.hashes.sha256` | string[] | (experimental) SHA-256 file hashes observed as indicators of compromise. Values must be lowercase hexadecimal strings. Deduplicate before ingestion. | `['e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855']`; `['c1d2e3f4a5b6c7d8e9f0a1b2c3d4e5f6a7b8c9d0e1f2a3b4c5d6e7f8a9b0c1d2']` |
| `threat.observables.ips` | ipAddress[] | (experimental) IPv4 and IPv6 addresses observed as indicators of compromise in this report. Include both IPv4 dotted-decimal and IPv6 colon-hex representations as provided by the source. Deduplicate before ingestion. | `['1.2.3.4', '91.208.52.149']`; `['219.76.208.163', '113.10.246.30']` |
| `threat.observables.urls` | string[] | (experimental) Full URLs observed as indicators of compromise. Includes scheme, host, port, and path as provided by the source platform. Deduplicate before ingestion. | `['https://t.m-kosche.com:443/api/public/otel/v1/traces']` |

### Timeframe

#### Timeframe fields

| Attribute | Type | Description | Examples |
| --- | --- | --- | --- |
| `end` | timestamp | (stable) The end of the timeframe, exclusive. | `12/13/2023, 12:57 PM` |
| `start` | timestamp | (stable) The start of the timeframe, inclusive. | `12/13/2023, 10:57 AM` |

### Trace

#### Trace fields

| Attribute | Type | Description | Examples |
| --- | --- | --- | --- |
| `trace.alternate_id` | uid | (experimental) The preserved trace ID when OneAgent and other tracing systems monitor the same process and the trace ID from the other tracing system was replaced by the OneAgent trace ID. The `trace.alternate_id` is a 16-byte ID and hex-encoded if shown as a string. | `357bf70f3c617cb34584b31bd4616af8` |
| `trace.capture.reasons` | string[] | (experimental) Explains why this trace was captured, multiple reasons can apply simultaneously. Note: The sampling approach ('atm' or 'fixed') is always placed at the first position in the array. These two values are mutually exclusive, though 'fixed' may appear with other capture triggers. Values: 'atm' (Dynatrace's intelligent sampling automatically adjusted trace capture based on traffic volume and system load), 'fixed' (trace captured due to configured percentage rules - either global settings or specific endpoint rules), 'custom' (trace captured because of custom correlation headers propagated between services or systems), 'mainframe' (trace originated from or includes IBM mainframe/z/OS components), 'serverless' (trace captured from serverless functions like AWS Lambda, Azure Functions, or similar platforms), 'rum' (trace initiated by user interactions in web browsers or mobile apps monitored by Dynatrace RUM agents). | `['atm']`; `['fixed']`; `['fixed', 'custom']`; `['fixed', 'rum']` |
| `trace.id` | uid | (stable) A unique identifier for a trace. The `trace.id` is a 16-byte ID and hex-encoded if shown as a string. | `357bf70f3c617cb34584b31bd4616af8` |
| `trace.is_sampled` | boolean | (experimental) Flag indicating whether the trace was recorded. If set to `true`, the trace is recorded. If set to `false`, the trace is ignored. | `true`; `false` |
| `trace.state` | string | (experimental) The trace state in the w3c-trace-context format. | `f4fe05b2-bd92206c@dt=fw4;3;abf102d9;c4592;0;0;0;2ee;5607;2h01;3habf102d9;4h0c4592;5h01;6h5f9a543f1184a52b1b744e383038911c;7h6564df6f55bd6eae,apmvendor=boo,foo=bar` |

### URL

The url namespace contains semantic conventions for URL and its components.

#### URL fields

| Attribute | Type | Description | Examples |
| --- | --- | --- | --- |
| `url.domain` | string | (experimental) The URI domain component. | `www.foo.bar`; `google.com`; `wikipedia.org` |
| `url.fragment` | string | (stable) The URI fragment component. | `SemConv` |
| `url.full` | string | (stable) Absolute URL describing a network resource according to RFC3986. Tags: `sensitive-spans` | `https://www.foo.bar/docs/search?q=OpenTelemetry#SemConv` |
| `url.path` | string | (stable) The URI path component. | `/docs/search` |
| `url.path.pattern` | string | (experimental) The URL path pattern used to match a set of URLs with variable path segments. | `/docs/{id}`; `/users/{userId}/posts/{postId}`; `/api/v1/resources/*` |
| `url.port` | long | (experimental) The URI port component. | `443`; `80` |
| `url.provider` | string | (experimental) The provider type for the host name of `url.full`. This information is determined by Dynatrace RUM resource detection. | `third_party` |
| `url.query` | string | (stable) The URI query component. Tags: `sensitive-spans` | `q=OpenTelemetry` |
| `url.scheme` | string | (stable) The URI scheme component identifying the used protocol. | `https`; `ftp`; `telnet` |
| `url.truncated_path` | string | (experimental) Truncated URI path component for endpoint detection of certain technologies that do not provide a `http.route`. The truncation logic depends on the technology and is a best effort to provide a stable value. Example Adobe Experience Manager (AEM): First two parts of `url.path`. Truncated value of `/content/wknd/us/en/` is `/content/wknd`. | `/docs` |

`url.provider` MUST be one of the following:

| Value | Description | Display name |
| --- | --- | --- |
| `cdn` | CDN (content delivery network). | CDN |
| `first_party` | First-party provider. | First Party |
| `third_party` | Third-party provider. | Third Party |

### User

#### User fields

Representation of a physical or logical user.

| Attribute | Type | Description | Examples |
| --- | --- | --- | --- |
| `user.email` | string | (stable) Email of the user. | `user@mail.com` |
| `user.id` | string | (stable) Unique UUID of a human user. If the system itself has to be represented, the constant 'system' is used. | `35ba9499-f87c-4047-962c-14dc32e255e5`; `system` |
| `user.name` | string | (experimental) Full name of the user. If the system itself has to be represented, the constant 'System' is used. | `Wolfgang Amadeus Mozart`; `System` |
| `user.organization` | string | (experimental) Organization the user belongs to. | `DYNATRACE`; `CUSTOMER`; `PARTNER` |

`user.organization` MUST be one of the following:

| Value | Description | Display name |
| --- | --- | --- |
| `CUSTOMER` | Customer organization | Customer |
| `DYNATRACE` | Dynatrace organization | Dynatrace |
| `PARTNER` | Dynatrace partner organization | Partner |

`user.organization` MUST be one of the following:

| Value | Description |
| --- | --- |
| `DYNATRACE` | Dynatrace organization |
| `CUSTOMER` | Customer organization |
| `PARTNER` | Dynatrace partner organization |

## Log management and analytics

*Source: https://docs.dynatrace.com/docs/semantic-dictionary/model/log*

Log management and analytics is used for troubleshooting and monitoring your applications.

### Audit logs

This section contains generic audit log information.

#### Query

Query audit logs in Grail.

```dql
fetch logs | filter isNotNull(audit.action)
```

#### Audit log - metadata

Categorization and information on the audit log.

| Attribute | Type | Description | Examples |
| --- | --- | --- | --- |
| `audit.action` | string | (stable) Audited action. | `Access to Azure Resource Manager`; `New User Created`; `User added to Group` |
| `audit.identity` | string | (stable) User name, service account name, or principal name that executes audited action. | `name.surname@example.com` |
| `audit.result` | string | (stable) Result of the audited action. | `Succeeded`; `Failed` |
| `audit.status` | string | (stable) Status of the audited action. | `Started`; `In Progress`; `Succeeded`; `Failed`; `Active`; `Resolved` |
| `audit.time` | timestamp | (experimental) Timestamp of the audited action. | `16/01/2025, 10:34 AM` |
| `authentication.is_multifactor` | boolean | (experimental) Reports whether the executant of the audited action has performed a multi-factor authentication. | |
| `content` | string | (stable) Unstructured content of the record. It should contain a human-readable message. Often it is the raw version of a record read from a source. | `No keepalive from datasource statsd. Restarting` |
| `event.type` | string | (stable) The unique type identifier of a given event. Tags: `permission` | `LOG` |
| `log.record.uid` | string | (experimental) Unique identifier of the log record. Records sharing the same uid are considered duplicates and may be safely deduplicated. Two distinct log records MUST have different uid values. When logs are ingested from an external tool, this attribute will hold the original vendor log ID. | `c42dbd31-17b5-4270-b1a7-824a52e0d0e9` |
| `log.source` | string | (stable) Human-readable attribute that identifies a log stream. Tags: `permission` | `/var/log/messages`; `Windows Event Log`; `Docker Container Output`; `stdout` |
| `loglevel` | string | (stable) The log event severity level. | `ERROR`; `INFO`; `TRACE` |
| `status` | string | (experimental) Overall significance of log event, derived from log level. Only INFO and NONE values are allowed. | `INFO`; `NONE` |
| `timestamp` | timestamp | (stable) Time (UNIX Epoch time in nanoseconds) when the event originated, typically when the event was ingested into Dynatrace. | `1649822520123123123` |

1Can contain, for example, a file path, standard output, or an URI etc., depending on the log stream type. The value should be stable for one logical source (for example, not affected by log file rotation digits).

#### Audit log - result

Information about the audited action result.

| Attribute | Type | Description | Examples |
| --- | --- | --- | --- |
| `result.code` | long | (experimental) Error code associated with the result. | `0`; `50126`; `400` |
| `result.detail` | string | (experimental) Further details regarding the result. | `The user did not enter the right credentials` |
| `result.message` | string | (experimental) Brief message attached to the result. | `User created successfully`; `Error validating credentials due to invalid username or password.` |

#### Audit log - client

Information about the client app used by the identity to perform the audit action.

| Attribute | Type | Description | Examples |
| --- | --- | --- | --- |
| `client.app.name` | string | (experimental) The name of the client application used to perform the request. | `MS Outlook` |
| `client.ip` | ipAddress | (experimental) The IP address of the client that makes the request. This can be IPv4 or IPv6. Tags: `sensitive-spans` `sensitive-user-events` | `194.232.104.141`; `2a01:468:1000:9::140` |

#### Audit log - actor

Information regarding the actor who peformed the audited action.

| Attribute | Type | Description | Examples |
| --- | --- | --- | --- |
| `actor.geo.city.name` | string | (experimental) Name of the city from which the actor operates. | `Rome` |
| `actor.geo.country.name` | string | (experimental) Name of the country from which the actor operates. | `Canada` |
| `actor.geo.location.lat` | string | (experimental) The approximate WGS84 latitude. | `45.505918` |
| `actor.geo.location.lon` | string | (experimental) The approximate WGS84 longitude. | `-73.614830` |
| `actor.ips` | ipAddress[] | (stable) List of the client's IP addresses (IPv4 or IPv6) from which the actor operates. | `[168.10.15.23, 2a01:468:1000:9::140]` |

#### Audit log - device

Information regarding the device used by the identity peforming the audited action.

| Attribute | Type | Description | Examples |
| --- | --- | --- | --- |
| `browser.name` | string | (resource) (stable) The browser name. | `Chrome` |
| `browser.version` | string | (resource) (stable) The browser version. | `Version 142.0.7444.176` |
| `device.id` | string | (experimental) GUID that uniquely identifies the device which is used to perform the audited action. | `11c1add1-612a-483d-8b24-cccbb35d3306` |
| `device.name` | string | (experimental) The name associated with the device which is used to perform the audited action. | `DEVICE-HOFW9324FJN` |
| `device.os.name` | string | (experimental) Human-readable operating system name. | `MacOs`; `Windows` |

#### Audit log - cloud provider

The cloud provider information (if any) associated with the audit logs.

| Attribute | Type | Description | Examples |
| --- | --- | --- | --- |
| `cloud.provider` | string | (resource) (stable) Name of the cloud provider. | `alibaba_cloud` |

#### Audit log - Azure tenant

The Azure tenant information (if any) associated with the audit logs.

| Attribute | Type | Description | Examples |
| --- | --- | --- | --- |
| `azure.tenant.id` | string | (resource) (experimental) Unique, immutable identifier assigned to the Azure tenant. | `37c4add3-612a-483d-8b24-cccbb35d3306` |
| `azure.tenant.name` | string | (resource) (experimental) Name assigned to the Azure tenant. | `MyAzureTenant` |

#### Audit log - AWS account

The AWS account (if any) associated with the audit logs.

| Attribute | Type | Description | Examples |
| --- | --- | --- | --- |
| `aws.account.id` | string | (resource) (stable) The 12-digit number, such as 123456789012, that uniquely identifies an AWS account. Tags: `permission` `primary-field` | `123456789012` |
| `aws.account.name` | string | (resource) (experimental) Name associated with the AWS account. | `example.com` |

#### Audit log - GCP organization

The GCP organization (if any) associated with the audit logs.

| Attribute | Type | Description | Examples |
| --- | --- | --- | --- |
| `gcp.organization.id` | string | (resource) (experimental) Unique, immutable identifier assigned to an organization resource. | `123456789012` |
| `gcp.organization.name` | string | (resource) (experimental) Name assigned to the GCP organization. | `dynatrace.com` |

### Logs

This section contains general log information. There can be additional records added
both resource attributes describing source as well as log record attributes to add structured
log record data.

#### Query

Query logs in Grail.

```dql
fetch logs
```

#### Logs fields

The log module, in certain situations, may associate multiple process group instances with a single log.
This can occur when more than one process group instance opens a file in write mode or if there are multiple
process group instances in a single container. In such cases, the
`dt.entity.process_group_instance` and `dt.entity.process_group`
may be reported as arrays. To prepare queries for such situations, use `matchesValue`
instead of `==` for equality checks.

| Attribute | Type | Description | Examples |
| --- | --- | --- | --- |
| `content` | string | (stable) Unstructured content of the record. It should contain a human-readable message. Often it is the raw version of a record read from a source. | `No keepalive from datasource statsd. Restarting` |
| `dt.entity.process_group` | string | (resource) **(deprecated) This field is deprecated and will be removed in the future. Use `dt.process_group.id` or `dt.process_group.detected_name` instead. Note that there is no entity type PROCESS_GROUP in Smartscape, so `dt.process_group.id` exists only for compatibility. Preferably use `dt.process_group.detected_name` to identify process groups.**The entity ID of the process group that has emitted the log. Note that the log module may report multiple values as an array if a file is opened by multiple processes or multiple processes are run in a single container. To prepare queries for such situations, use `matchesValue` instead of `==` for equality checks. Tags: `entity-id` | `PROCESS_GROUP-E0D8F94D9065F24F` |
| `dt.entity.process_group_instance` | string | (resource) **(deprecated) This field is deprecated and will be removed in the future. Use `dt.smartscape.process` instead.**The entity ID of the process group that has emitted the log. Note that the log module may report multiple values as an array if a file is opened by multiple processes or multiple processes are run in a single container. To prepare queries for such situations, use `matchesValue` instead of `==` for equality checks. Tags: `entity-id` | `PROCESS_GROUP_INSTANCE-E0D8F94D9065F24F` |
| `dt.source_entity` | string[] | (resource) **(deprecated) This field is deprecated and will be removed in the future. Use `dt.smartscape_source.id` instead.**The entity IDs of the log's source. Note that the log module may report multiple values as an array if a file is opened by multiple processes or multiple processes are run in a single container. To prepare queries for such situations, use `matchesValue` instead of `==` for equality checks. Tags: `entity-id` | `['PROCESS_GROUP_INSTANCE-22714B95E4BF6AE0', 'PROCESS_GROUP_INSTANCE-D6DD5FF37FBEF0DF']` |
| `event.type` | string | (stable) The unique type identifier of a given event. Tags: `permission` | `LOG` |
| `log.iostream` | string | (stable) The I/O stream to which the log was emitted. | `stdout`; `stderr` |
| `log.record.uid` | string | (experimental) Unique identifier of the log record. Records sharing the same uid are considered duplicates and may be safely deduplicated. Two distinct log records MUST have different uid values. When logs are ingested from an external tool, this attribute will hold the original vendor log ID. | `c42dbd31-17b5-4270-b1a7-824a52e0d0e9` |
| `log.source` | string | (stable) Human-readable attribute that identifies a log stream. Tags: `permission` | `/var/log/messages`; `Windows Event Log`; `Docker Container Output`; `stdout` |
| `loglevel` | string | (stable) The log event severity level. | `ERROR`; `INFO`; `TRACE` |
| `ordinal` | long | (stable) The field is used to order records produced by a single source. It is monotonically increasing across successive records, but the step between values is unspecified. The field encodes only a local (source‑specific) ordering, not a global one, so it is typically used as a secondary sort key after the timestamp to preserve the original sequence when timestamp resolution is insufficient. Examples include a byte offset within the source file or the __SEQNUM field in systemd‑journald. | `1479670` |
| `process.technology` | string[] | (stable) Technologies detected for the process. | `['Java', 'Tomcat']`; `['Go', 'Envoy']` |
| `span_id` | string | (experimental) A unique identifier for a span within a trace. The `span_id` is an 8-byte id and hex-encoded if shown as a string. | `f76281848bd8288c` |
| `status` | string | (experimental) Overall significance of log event, derived from log level. Only INFO, WARN, ERROR and NONE values are allowed. | `ERROR`; `WARN`; `INFO`; `NONE` |
| `timestamp` | timestamp | (stable) The time (UNIX Epoch time in nanoseconds) when the event originated, typically when the source created it. If no original timestamp is available, it will be populated at ingest time and required for all events. In the case of a correlated event (for example, ITIL events), this time could be different from the event.start time, as this time represents the actual timestamp when the "update" for the event was created. | `1649822520123123123` |
| `trace_id` | string | (experimental) A unique identifier for a trace. The `trace_id` is a 16-byte id and hex-encoded if shown as a string. | `357bf70f3c617cb34584b31bd4616af8` |

1The value of this field will be based on the value of one of the `dt.entity.<type>` fields. This means that the `dt.source_entity` and `dt.entity.<type>` fields will both be set to the same ID.

2Can contain, for example, a file path, standard output, or an URI etc., depending on the log stream type. The value should be stable for one logical source (for example, not affected by log file rotation digits).

## Real User Monitoring

*Source: https://docs.dynatrace.com/docs/semantic-dictionary/model/rum*

Real User Monitoring (RUM) provides deep visibility into how end users interact with the frontends of your applications. The RUM models are organized into the following subcategories:

- [User events](https://docs.dynatrace.com/docs/semantic-dictionary/model/rum/user-events)
- [User sessions](https://docs.dynatrace.com/docs/semantic-dictionary/model/rum/user-sessions)

The following reference contains a list of fields that have a well-defined semantic meaning in Dynatrace RUM. The fields are organized in namespaces that are separated with dots.

#### Characteristic fields

User event characteristics give high-level information about the event's contents. The dedicated user event models describe what characteristics are expected for the model.

| Attribute | Type | Description | Examples |
| --- | --- | --- | --- |
| `characteristics.classifier` | string | (experimental) The main characteristic of the user event determined with the following priority in case of overlapping characteristics: `error`, `page_summary`, `view_summary`, `navigation`, `app_start`, `visibility_change`, `user_interaction`, `request`, `property`, `api`, `invalid`, `sfm`. Used for internal optimization when storing the data and not intended for query usage. | `error`; `navigation` |
| `characteristics.has_anr` | boolean | (stable) Additional error characteristic: If set to `true`, the user event contains an ANR error. | `true` |
| `characteristics.has_app_start` | boolean | (stable) Primary characteristic: If set to `true`, the user event contains an app start event. | `true` |
| `characteristics.has_crash` | boolean | (stable) Additional error characteristic: If set to `true`, the user event contains a crash. | `true` |
| `characteristics.has_csp_violation` | boolean | (stable) Additional error characteristic: If set to `true`, the user event contains a CSP rule violation. | `true` |
| `characteristics.has_error` | boolean | (stable) Primary characteristic: If set to `true`, the user event contains at least one error. | `true` |
| `characteristics.has_event_properties` | boolean | (stable) Additional characteristic: If set to `true`, the user event contains event properties. | `true` |
| `characteristics.has_exception` | boolean | (stable) Additional error characteristic: If set to `true`, the user event contains an exception. | `true` |
| `characteristics.has_failed_request` | boolean | (stable) Additional error characteristic: If set to `true`, the user event contains a failed request. | `true` |
| `characteristics.has_long_task` | boolean | (stable) Primary characteristic: If set to `true`, the user event contains a long task event. | `true` |
| `characteristics.has_navigation` | boolean | (stable) Primary characteristic: If set to `true`, the user event contains navigation information. | `true` |
| `characteristics.has_page_summary` | boolean | (stable) Primary characteristic: If set to `true`, the user event contains a page summary. | `true` |
| `characteristics.has_replay` | boolean | (experimental) If set to `true`, at least part of the user session was recorded with Session Replay and can be replayed. | `true` |
| `characteristics.has_request` | boolean | (stable) Primary characteristic: If set to `true`, the user event contains a request. | `true` |
| `characteristics.has_session_properties` | boolean | (stable) Primary characteristic: If set to `true`, the user event contains session properties. | `true` |
| `characteristics.has_user_action` | boolean | (stable) Primary characteristic: If set to `true`, the user event contains a user action. | `true` |
| `characteristics.has_user_identifier` | boolean | (stable) Primary characteristic: If set to `true`, the user event contains a user identifier in `user.identifier`. | `true` |
| `characteristics.has_user_interaction` | boolean | (stable) Primary characteristic: If set to `true`, the user event contains a user interaction. | `true` |
| `characteristics.has_user_tag` | boolean | **(deprecated) Replaced with `characteristics.has_user_identifier`.**Primary characteristic: If set to `true`, the user event contains a user identifier. | `true` |
| `characteristics.has_view_summary` | boolean | (stable) Primary characteristic: If set to `true`, the user event contains a view summary. | `true` |
| `characteristics.has_visibility_change` | boolean | (stable) Primary characteristic: If set to `true`, the user event contains a visibility change event. | `false` |
| `characteristics.has_w3c_navigation_timings` | boolean | (stable) Additional request characteristic: If set to `true`, the user event contains W3C navigation timings. | `true` |
| `characteristics.has_w3c_resource_timings` | boolean | (stable) Additional request characteristic: If set to `true`, the user event contains W3C resource timings. | `true` |
| `characteristics.is_api_reported` | boolean | (stable) Additional characteristic: If set to `true`, the user event was sent using the Dynatrace API. | `true` |
| `characteristics.is_invalid` | boolean | (stable) Primary characteristic: If set to `true`, the user event was marked invalid during validation. | `false` |
| `characteristics.is_new_user` | boolean | (experimental) Primary characteristic: If set to `true`, the user event was recorded during the end user's first captured user session. | `true` |
| `characteristics.is_self_monitoring` | boolean | (experimental) Primary characteristic: If set to `true`, the user event is a standalone self-monitoring event. | `true` |

`characteristics.classifier` MUST be one of the following:

| Value | Description |
| --- | --- |
| `api` | The user event was reported via the Dynatrace API. |
| `app_start` | The user event is an application start event. |
| `error` | The user event contains an error. |
| `invalid` | The user event is invalid. |
| `navigation` | The user event contains a navigation. |
| `other` | The user event could not be classified. |
| `page_summary` | The user event is a page summary event. |
| `property` | The user event contains event properties or session properties. |
| `request` | The user event contains request information. |
| `sfm` | The user event is a self-monitoring event. |
| `user_action` | The user event is a user action event. |
| `user_interaction` | The user event is a user interaction event. |
| `view_summary` | The user event is a view summary event. |
| `visibility_change` | The user event is a visibility change event. |

#### Event fields

Event properties are custom-defined key-value pairs. Dynatrace RUM captures event properties as part of user journeys and uses these to enrich user events.

| Attribute | Type | Description | Examples |
| --- | --- | --- | --- |
| `event_properties.__property_name__` | record | (stable) Contains the value for the event property named `__property_name__` defined by the event and session property configuration. The data type of the value depends on the definition; default is data type `string`. | `42`; `value` |

#### Flutter fields

Flutter attributes are only available for user events sent by the Flutter plugin.

| Attribute | Type | Description | Examples |
| --- | --- | --- | --- |
| `flutter.version` | string | (experimental) The version of Flutter used in the app. | `3.35.0` |

#### Page fields

The page fields contains information on the web page of an event.

| Attribute | Type | Description | Examples |
| --- | --- | --- | --- |
| `page.background_time` | duration | (experimental) The aggregated time that the page was in the background. | `0` |
| `page.detected_name` | string | (experimental) The name RUM JavaScript detected for the page. The value is based on `page.url.full`. | `#dashboard;id=cff3752c-890d-4795-9955-3e1108fe3f6e` |
| `page.foreground_time` | duration | (experimental) The aggregated time that the page was in the foreground. | `900000000` |
| `page.instance_id` | uid | (experimental) A random ID that is generated every time a user navigates to a new page. The `page.instance_id` is an 8-byte ID and hex-encoded if shown as a string. | `f76281848bd8288c` |
| `page.name` | string | (experimental) An identifier for grouping pages. The value is automatically calculated by Dynatrace from `page.detected_name`. | `#dashboard;id=<uuid>` |
| `page.prerender_time` | duration | (experimental) The aggregated time that the page was prerendering. | `0` |
| `page.source.url.domain` | string | (experimental) The URI host component of the source page URL. This is extracted from `page.source.url.full`. | `www.foo.bar` |
| `page.source.url.fragment` | string | (experimental) The URI fragment component of the source page URL. This is extracted from `page.source.url.full`. | `#dashboard;id=cff3752c-890d-4795-9955-3e1108fe3f6e;gf=all;gtf=-2h` |
| `page.source.url.full` | string | (experimental) The page URL of the previous page, provided in the format `scheme://host[:port]/path[?query][#fragment]`. This value is captured using `document.referrer` and may be missing or incomplete. | `https://www.foo.bar/path?q=value#dashboard;id=cff3752c-890d-4795-9955-3e1108fe3f6e;gf=all;gtf=-2h` |
| `page.source.url.path` | string | (experimental) The URI path component of the source page URL. This is extracted from `page.source.url.full`. | `/path` |
| `page.source.url.query` | string | (experimental) The URI query component of the source page URL. This is extracted from `page.source.url.full`. | `q=value` |
| `page.source.url.scheme` | string | (experimental) The URI scheme component of the source page URL. This is extracted from `page.source.url.full`. | `https`; `http` |
| `page.title` | string | (experimental) The HTML DOM `document.title` property. | `FooBar - Title` |
| `page.url.domain` | string | (experimental) The URI host component of the page URL. This is extracted from `page.url.full`. | `www.foo.bar` |
| `page.url.fragment` | string | (experimental) The URI fragment component of the page URL. This is extracted from `page.url.full`. | `dashboard;id=cff3752c-890d-4795-9955-3e1108fe3f6e;gf=all;gtf=-2h` |
| `page.url.full` | string | (experimental) The page URL, provided in the format `scheme://host[:port]/path[?query][#fragment]`. | `https://www.foo.bar/path?q=value#dashboard;id=cff3752c-890d-4795-9955-3e1108fe3f6e;gf=all;gtf=-2h` |
| `page.url.path` | string | (experimental) The URI path component of the page URL. This is extracted from `page.url.full`. | `/path` |
| `page.url.query` | string | (experimental) The URI query component of the page URL. This is extracted from `page.url.full`. | `q=value` |
| `page.url.scheme` | string | (experimental) The URI scheme component of the page URL. This is extracted from `page.url.full`. | `https`; `http` |

#### React Native fields

The react_native fields contain information on React Native. React Native fields are only available for user events sent by the React Native plugin.

| Attribute | Type | Description | Examples |
| --- | --- | --- | --- |
| `react_native.bundle.name` | string | (experimental) The name of the React Native bundle. | `RNBundleName` |
| `react_native.bundle.version` | string | (experimental) The version of the React Native bundle. | `0.0.1` |
| `react_native.version` | string | (experimental) The version of React Native used in the app. | `0.81.0` |

#### Session properties

Session properties are custom-defined key-value pairs. Dynatrace RUM captures session properties as part of each of your users' journeys to enrich user sessions.

| Attribute | Type | Description | Examples |
| --- | --- | --- | --- |
| `session_properties.__property_name__` | record | (stable) Contains the value for the session property named `__property_name__` defined by the event and session property configuration. The data type of the value depends on the definition; default is data type `string`. | `session_properties.patientid:DFTR123455`; `session_properties.customers_cohort: premium` |

#### View fields

The view fields contain information on the view of a user event.

| Attribute | Type | Description | Examples |
| --- | --- | --- | --- |
| `view.background_time` | duration | (experimental) Aggregated time that the view was in the background. | `0` |
| `view.detected_name` | string | (experimental) The name detected for the view. For RUM JavaScript, the value is based on `view.url.full`. For OneAgent for Mobile, it is based on the view class name. | `#dashboard;id=cff3752c-890d-4795-9955-3e1108fe3f6e`; `NavigationView`; `MainActivity` |
| `view.foreground_time` | duration | (experimental) Aggregated time that the view was in the foreground. | `900000000` |
| `view.instance_id` | uid | (experimental) A random ID that is generated every time a user navigates to a new view. The `view.instance_id` is an 8-byte ID and hex-encoded if shown as a string. | `f76281848bd8288c` |
| `view.name` | string | (experimental) An identifier for grouping views. The value can be reported via the Dynatrace API. If not reported via the Dynatrace API, the value is automatically calculated from `view.detected_name`. | `#dashboard;id=<uuid>`; `Login View` |
| `view.prerender_time` | duration | (experimental) Aggregated time that the view was prerendering. | `0` |
| `view.sequence_number` | long | (experimental) The number of views throughout the page's entire lifespan. | `1` |
| `view.source.detected_name` | string | (experimental) The `view.detected_name` value of the previous view. | `#dashboard;id=cff3752c-890d-4795-9955-3e1108fe3f6e`; `NavigationView`; `MainActivity` |
| `view.source.instance_id` | uid | (experimental) The identifier of the previous view (the previous view’s `view.instance_id`). | `f76281848bd8288c` |
| `view.source.name` | string | (experimental) The `view.name` value of the previous view. | `#dashboard;id=<uuid>`; `Login View` |
| `view.source.url.domain` | string | (experimental) The URI host component of the source view URL. This is extracted from `view.source.url.full`. | `www.foo.bar` |
| `view.source.url.fragment` | string | (experimental) The URI fragment component of the source view URL. This is extracted from `view.source.url.full`. | `#dashboard;id=cff3752c-890d-4795-9955-3e1108fe3f6e;gf=all;gtf=-2h` |
| `view.source.url.full` | string | (experimental) The `location.href` of the previous view. This is the full URL provided in the format `scheme://host[:port]/path[?query][#fragment]`. Not applicable for OneAgent for Mobile. | `https://www.foo.bar/path?q=value#dashboard;id=cff3752c-890d-4795-9955-3e1108fe3f6e;gf=all;gtf=-2h` |
| `view.source.url.path` | string | (experimental) The URI path component of the source view URL. This is extracted from `view.source.url.full`. | `/path` |
| `view.source.url.query` | string | (experimental) The URI query component of the source view URL. This is extracted from `view.source.url.full`. | `q=value` |
| `view.source.url.scheme` | string | (experimental) The URI scheme component of the source view URL. This is extracted from `view.source.url.full`. | `https`; `http` |
| `view.url.domain` | string | (experimental) The URI host component of the view URL. This is extracted from `view.url.full`. | `www.foo.bar` |
| `view.url.fragment` | string | (experimental) The URI fragment component of the view URL. This is extracted from `view.url.full`. | `dashboard;id=cff3752c-890d-4795-9955-3e1108fe3f6e;gf=all;gtf=-2h` |
| `view.url.full` | string | (experimental) The `location.href` at the time of the event. This is the full URL provided in the format `scheme://host[:port]/path[?query][#fragment]`. Not applicable for OneAgent for Mobile. | `https://www.foo.bar/path?q=value#dashboard;id=cff3752c-890d-4795-9955-3e1108fe3f6e;gf=all;gtf=-2h` |
| `view.url.path` | string | (experimental) The URI path component of the view URL. This is extracted from `view.url.full`. | `/path` |
| `view.url.query` | string | (experimental) The URI query component of the view URL. This is extracted from `view.url.full`. | `q=value` |
| `view.url.scheme` | string | (experimental) The URI scheme component of the view URL. This is extracted from `view.url.full`. | `https`; `http` |

#### Web vitals fields

The web vitals fields contain the [web vitals﻿](https://web.dev/articles/vitals) attributes captured by Dynatrace RUM. Only available for user events sent by RUM JavaScript.

| Attribute | Type | Description | Examples |
| --- | --- | --- | --- |
| `web_vitals.cumulative_layout_shift` | double | (stable) The `Cumulative Layout Shift` (CLS) value. | `0.1279` |
| `web_vitals.first_contentful_paint` | duration | (stable) The `First Contentful Paint` (FCP) value. | `92000000` |
| `web_vitals.first_input` | duration | (stable) The `First Input` value. | `6000000` |
| `web_vitals.first_input_delay` | duration | (stable) The `First Input Delay` (FID) value. | `6000000` |
| `web_vitals.first_paint` | duration | (stable) The `First Paint` value. | `92451200` |
| `web_vitals.interaction_to_next_paint` | duration | (stable) The `Interaction to Next Paint` (INP) value. | `190000000` |
| `web_vitals.largest_contentful_paint` | duration | (stable) The `Largest Contentful Paint` (LCP) value. | `880000000` |
| `web_vitals.time_to_first_byte` | duration | (stable) The `Time to First Byte` value. | `92000000` |

## Smartscape

*Source: https://docs.dynatrace.com/docs/semantic-dictionary/model/smartscape*

This is the new Smartscape model, containing model definitions for entities that are stored in Smartscape on Grail. All models, describing different entities are organized by domain in subfolders:

- [AWS](https://docs.dynatrace.com/docs/semantic-dictionary/model/smartscape/aws)
- [Azure](https://docs.dynatrace.com/docs/semantic-dictionary/model/smartscape/azure)
- [Business analytics](https://docs.dynatrace.com/docs/semantic-dictionary/model/smartscape/business-analytics)
- [Core entities](https://docs.dynatrace.com/docs/semantic-dictionary/model/smartscape/core)
- [Database](https://docs.dynatrace.com/docs/semantic-dictionary/model/smartscape/db)
- [Extensions networking](https://docs.dynatrace.com/docs/semantic-dictionary/model/smartscape/ext-network)
- [GCP](https://docs.dynatrace.com/docs/semantic-dictionary/model/smartscape/gcp)
- [Kubernetes](https://docs.dynatrace.com/docs/semantic-dictionary/model/smartscape/k8s)

In addition to the query examples below, you can find more query examples in `DQL Smartscape commands`.

#### Query

Get an overview of all Smartscape node types

```dql
smartscapeNodes "*"
| summarize count(), by: type
```

Get an overview of all Smartscape edges

```dql
smartscapeEdges "*"
| summarize count(), by:{ source_type, type, target_type }
```

Get all edges that start from hosts.

```dql
smartscapeEdges "*"
| filter source_type == "HOST"
| fields type, target_type
| dedup type, target_type
```

Load all Kubernetes entities.

```dql
smartscapeNodes "K8S_*"
| fieldsRemove k8s.object
```

Load all AWS entities.

```dql
smartscapeNodes "AWS_*"
| fieldsRemove aws.object
```

Load all Synthetic entities.

```dql
smartscapeNodes {"BROWSER_MONITOR",
"HTTP_MONITOR",
"NETWORK_AVAILABILITY_MONITOR",
"SYNTHETIC_LOCATION",
"CREDENTIAL_VAULT_ENTRY"}
```

#### Shared fields

| Attribute | Type | Description | Examples |
| --- | --- | --- | --- |
| `custom_metadata` | record | (experimental) A collection of additional metadata information imported to Dynatrace. | `OperatorVersion:v0.9.0`; `cluster-name:ext-demo1` |
| `dt.smartscape_source.sender` | string | (experimental) Indicates the source agent that created the Smartscape node. Possible values include OS agent, z/OS agent, or technology-specific code module agents running standalone. | `dynatrace_codemodule` |
| `host.additional_system_info` | record | (experimental) Additional system information. Some attributes here are only available on certain systems (e.g. system.lpar exists only on AIX). Several attributes are numbered. E.g. attributes starting with system.processor_. will have the underscore programatically replaced with an index like [12], starting from [0]. Note that in these examples, a '_' is replaced with '[x]', where x is a number starting from 0. | |

`dt.smartscape_source.sender` MUST be one of the following:

| Value | Description |
| --- | --- |
| `dynatrace_codemodule` | An agent with a particular technology running as a standalone. |
| `dynatrace_osagent` | OS agent |
| `dynatrace_zagent` | z/OS agent |

#### Relationship types

| Edge type | Description |
| --- | --- |
| `belongs_to` | (stable) This is similar to an aggregation in UML. It is a many-to-many relationship without existential properties (the destination is not composed of the sources). |
| `calls` | (stable) Defines a "horizontal" relationship between two entities that "call" each other. The "calls" relation does not imply a parent/child or other strong structural relation but rather a dynamic communication association. Examples: Typical examples include services calling other services, but also services calling databases, queue brokers, or other infrastructure entities. |
| `is_attached_to` | (stable) Is (typically) exclusively attached to the instance (1-many) |
| `is_part_of` | (stable) Defines if the instance is part of a cluster, similar to a composition in UML. The source (child) cannot exist without the destination (parent). |
| `runs_on` | (stable) Defines a "vertical" relation of an entity running on some other entity. It does not imply any composition or aggregation but only a looser association between the entities. One entity can run on multiple other entities. Examples: Service running on a POD, a CONTAINER or a HOST. |
| `routes_to` | (stable) Define network route to the instance Examples: EC2 route table routes to EC2 NAT Gateway EC2 VPC Peering Connection routes to VPC |
| `contains` | (stable) Relationship field that contains all `contains`-relationships as nested fields.Opposite direction: `belongs_to` |
| `instance_of` | (stable) Relationship field that contains all `instance_of`-relationships as nested fields.Opposite direction: `instantiates` |
| `balanced_by` | (stable) Relationship field that contains all `balanced_by`-relationships as nested fields.Opposite direction: `balances` |
| `balances` | (stable) Relationship field that contains all `balances`-relationships as nested fields.Opposite direction: `balanced_by` |
| `uses` | (stable) Similar to `is_attached_to` but in the opposite direction. Examples: EC2 Instance uses DHCP options, Auto Scaling Group uses EC2 Launch Template |
| `updates` | (experimental) Similar to `uses` but with a stronger connotation where the source actively updates or modifies the target. It implies that the source has some level of control or influence over the target. Examples: A synthetic monitor updates credentials in a credential vault entry. |
| `is_assigned_to` | (experimental) Defines assignment relationship, where the source is assigned to the destination. Similar to `is_attached_to`, but introduced to preserve naming consistency Examples: A synthetic monitor is assigned to a frontend. |
| `monitors` | (experimental) Defines monitoring relationship, where the source monitors the destination. Examples: A synthetic monitor monitors a frontend. A synthetic monitor or OneAgent monitors a host. |
| `sees` | (experimental) Defines a visibility relationship where the source configuration has discovered the destination entity but does not actively monitor it. Used alongside `monitors` to distinguish projects that are visible to a DA monitoring configuration from those that are actively monitored. Enables the UI to show which configuration sees or monitors a given project and to detect overlaps across configurations. Applies to static edges only; dynamic edges are out of scope. Examples: A DA monitoring configuration sees a GCP project. |
| `same_as` | (experimental) Defines an equivalence relationship. Examples: A database instance is the same as a host process. |

#### Network identification fields

| Attribute | Type | Description | Examples |
| --- | --- | --- | --- |
| `interface_config` | record[] | (experimental) Network interface configuration, including IP address and network prefix length | `[{'ip': '192.168.1.1', 'subnet_prefix_length': '24'}, {'ip': '2001:0db8:0000:0000:0000:8a2e:0370:7334', 'subnet_prefix_length': '64'}]` |
| `ip` | ipAddress[] | (experimental) A collection of IP addresses that may be used to identify this entity. | `['192.168.0.1', '10.10.10.10']`; `['10.10.10.10']`; `['2001:0000:130F:0000:0000:09C0:876A:130B']` |
| `mac` | string[] | (experimental) A collection of MAC addresses that can be used to identify this entity. | `['4C:03:4F:5B:E8:89']` |
| `port` | long[] | (experimental) A collection of layer 4 ports used to identify this entity. | `[50000, 50001, 50002, 50003]` |

## Davis AI (field names and types)

*Source: https://docs.dynatrace.com/docs/semantic-dictionary/model/davis*

Davis events represent different types of individual incidents, such as metric-threshold breaches, baseline degradations, or point-in-time events, such as process crashes. Dynatrace also detects and processes informational events such as new software deployments, configuration changes, and other event types.

A Davis problem may result from a single event or multiple events, which is often the case in complex environments. To prevent a flood of seemingly unrelated problem alerts for related events in such environments, the Dynatrace AI correlates all events that share the exact root cause into a single, trackable problem. This approach prevents event and alert spamming.

Problems have defined lifespans and are updated in real time with all incoming events and findings. Once a problem is detected, it's listed on your problems feed.

### Davis event reports

Davis event reports create, update, refresh, or close events within the Davis system.
These reports are uniquely identified and linked through their event.name, event.type, and dt.source_entity.
This linkage ensures that identical identifiers contribute to a singular event.
A new event is generated in the absence of a matching existing event,
while a matching event triggers an update to reflect the latest information.

Davis events are enriched with additional fields, as detailed in the Davis event model documentation.

Event reports can be created through various methods, including direct creation via the REST API.
Additionally, features like metric events or log events autonomously generate these reports.
These features also offer customization capabilities through event templates.

#### Davis event report fields

General event information that can be set on an event report or an event template.

| Attribute | Type |
| --- | --- |
| `dt.analysis.offset` | duration |
| `dt.query` | string |
| `dt.smartscape.__type__` | smartscapeId |
| `dt.smartscape_source.id` | smartscapeId |
| `dt.source_entity` | string |
| `event.description` | string |
| `event.end` | string |
| `event.group_label` | string |
| `event.name` | string |
| `event.severity` | long |
| `event.start` | string |
| `event.status` | string |
| `event.type` | string |

1The value of this field will be based on the value of one of the `dt.smartscape.<type>` fields. That means that the `dt.smartscape_source.id` and `dt.smartscape.<type>` fields will both be set to the same ID.

2The value of this field will be based on the value of one of the `dt.entity.<type>` fields. This means that the `dt.source_entity` and `dt.entity.<type>` fields will both be set to the same ID.

#### Davis event report config fields

Davis-specific fields that influence the Davis routine on an event report or an event template.

| Attribute | Type |
| --- | --- |
| `dt.analysis.offset` | duration |
| `dt.davis.analysis_time_budget` | long |
| `dt.davis.analysis_trigger_delay` | long |
| `dt.davis.is_entity_remapping_allowed` | boolean |
| `dt.davis.is_frequent_issue_detection_allowed` | boolean |
| `dt.davis.is_merging_allowed` | boolean |
| `dt.davis.is_problem_suppressed` | boolean |
| `dt.davis.is_rootcause_relevant` | boolean |
| `dt.davis.preferred_entity_type` | string |
| `dt.davis.timeout` | long |
| `dt.event.correlation_tag` | string |

### Davis events

Every Davis event update is exported to Grail.
This includes updates that only refresh the event, which is guaranteed to be at least 1 update every 6 hours.

Events are essential raw data that Davis (the Dynatrace AI engine) considers during automated root-cause analysis to understand the reasons underlying any problems that are detected in your environment. Out of the box, Davis detects more than 80 different built-in system event types, including process crashes, deployment configuration changes, and VM motion events. Using extension points, you can report custom events through OneAgent plugins or via the Dynatrace API.

Davis shows all system events in the context of your data center topology. So you can analyze events in relation to their parent topological components (for example, hosts, processes, or services) and see how they relate to one another.

#### `dt.davis.events`

This is a **view** over the underlying event data. It represents the **current/latest state** of each Davis event — essentially a deduplicated, up-to-date picture of each event. It is the recommended, less error-prone way to query Davis events.

#### `dt.davis.events.snapshots`

This is the **raw, immutable, point-in-time state** of a Davis event. Every time a Davis event is updated (created, refreshed, closed, etc.), a new **snapshot record** is written to Grail. This means the table contains **multiple records per event** — one for each state change over time.

Because of this, when querying `dt.davis.events.snapshots`, you typically need to:

- **Deduplicate** by `event.id` (taking the latest `timestamp`) to get the current state
- **Filter** for `event.status == "ACTIVE"` if you only want active events

#### Query

Searches for all Davis events.

```dql
fetch dt.davis.events
```

Searches for all active Davis events and displays their `id`, `name` and `status`.

```dql
fetch dt.davis.events
| filter event.status == "ACTIVE"
| fields event.id, event.name, event.status
```

Counts all active Davis events grouped by `event.type`, showing the most frequent event types first.

```dql
fetch dt.davis.events
| filter event.status == "ACTIVE"
| summarize count = count(), by: { event.type }
| sort count desc
```

Counts Davis events grouped by `event.status`, giving a quick breakdown of active versus closed events.

```dql
fetch dt.davis.events
| summarize count = count(), by: { event.status }
```

Lists active Davis events sorted by `event.severity` (1 = most severe), useful for triaging the highest-impact events first.

```dql
fetch dt.davis.events
| filter event.status == "ACTIVE"
| sort event.severity asc
| fields event.id, event.name, event.severity, event.category
```

Searches for all active Davis events in the `AVAILABILITY` category.

```dql
fetch dt.davis.events
| filter event.category == "AVAILABILITY" and event.status == "ACTIVE"
```

Searches for Davis events of specific types using an `in` list filter on `event.type`.

```dql
fetch dt.davis.events
| filter in(event.type, array("OSI_HIGH_CPU", "OSI_HIGH_MEMORY"))
```

Searches all point-in-time snapshots of a specific Davis event by its `id`, sorted by the most recent `timestamp`. The result is a chronological history of the event's state changes.

```dql
fetch dt.davis.events.snapshots
| filter event.id == "825910910729278885_1781868757175"
| sort timestamp desc
```

#### Davis event fields

General event information.

| Attribute | Type |
| --- | --- |
| `dt.query` | string |
| `dt.smartscape_source.id` | smartscapeId |
| `dt.smartscape_source.type` | string |
| `dt.source_entity` | string |
| `dt.source_entity.type` | string |
| `event.category` | string |
| `event.description` | string |
| `event.end` | string |
| `event.group_label` | string |
| `event.id` | string |
| `event.kind` | string |
| `event.name` | string |
| `event.provider` | string |
| `event.severity` | long |
| `event.start` | string |
| `event.status` | string |
| `event.status_transition` | string |
| `event.type` | string |
| `timestamp` | timestamp |

1The value of this field will be based on the value of one of the `dt.smartscape.<type>` fields. That means that the `dt.smartscape_source.id` and `dt.smartscape.<type>` fields will both be set to the same ID.

2The value of this field will be based on the value of one of the `dt.entity.<type>` fields. This means that the `dt.source_entity` and `dt.entity.<type>` fields will both be set to the same ID.

#### Davis event config fields

Fields that influence the Davis routine.

| Attribute | Type |
| --- | --- |
| `dt.analysis.offset` | duration |
| `dt.davis.analysis_time_budget` | long |
| `dt.davis.analysis_trigger_delay` | long |
| `dt.davis.is_entity_remapping_allowed` | boolean |
| `dt.davis.is_frequent_issue_detection_allowed` | boolean |
| `dt.davis.is_merging_allowed` | boolean |
| `dt.davis.is_problem_suppressed` | boolean |
| `dt.davis.is_rootcause_relevant` | boolean |
| `dt.davis.preferred_entity_type` | string |
| `dt.davis.timeout` | long |
| `dt.event.correlation_tag` | string |

#### Davis event system fields

Fields that are Davis-specific and set by the Davis routine.

| Attribute | Type |
| --- | --- |
| `dt.davis.disable_merging_reason` | string |
| `dt.davis.entity_remapping_failure_info` | string |
| `dt.davis.impact_level` | string |
| `dt.davis.is_frequent_event` | boolean |
| `dt.davis.mute.status` | string |
| `dt.davis.mute.user` | string |
| `dt.davis.suppress_problem_reason` | string |
| `dt.event.correlation_id` | uid |
| `maintenance.is_under_maintenance` | boolean |

#### Davis settings data

Settings fields for Davis events. Describes the settings object that was the main contributor to the event.

| Attribute | Type |
| --- | --- |
| `dt.settings.object_id` | string |
| `dt.settings.schema_id` | string |
| `dt.settings.scope_id` | string |

#### Davis environmental data (classic topology)

References to classic entities.

| Attribute | Type |
| --- | --- |
| `affected_entity_ids` | string[] |
| `affected_entity_types` | string[] |
| `entity_tags` | string[] |
| `related_entity_ids` | string[] |

#### Davis environmental data (Smartscape topology)

References to Smartscape entities.

| Attribute | Type |
| --- | --- |
| `dt.smartscape.__type__` | smartscapeId |
| `smartscape.affected_entities` | record[] |
| `smartscape.related_entities` | record[] |

#### Davis synthetic event data

Synthetic fields for Davis events.

| Attribute | Type |
| --- | --- |
| `dt.entity.synthetic_location` | string |
| `dt.synthetic.location.missing_capabilities` | array |
| `dt.synthetic.request.targets` | array |
| `dt.synthetic.violated_entity_ids` | string[] |

### Davis problems

Every Davis problem update is exported to Grail.
This includes updates that only refresh the problem, which is guaranteed to be at least 1 update every 6 hours.

Problems in Dynatrace represent anomalies in normal behavior or state. Such anomalies can be, for example, a slow service response or user-login process. Whenever a problem is detected, Dynatrace raises a specific problem event indicating such an anomaly.

Raised problems provide insight into their underlying root causes. To identify the root causes of problems, Dynatrace follows a context-aware approach that detects interdependent events across time, processes, hosts, services, applications, and both vertical and horizontal topological monitoring perspectives. Only through such a context-aware approach is it possible to pinpoint the true root causes of problems. For this reason, newly detected anomalous events in your environment won't necessarily result in the immediate raising of a new problem.

#### `dt.davis.problems`

This is a **view** over the underlying problem data. It represents the **current/latest state** of each problem — essentially a deduplicated, up-to-date picture of each problem. It is the recommended, less error-prone way to query Davis problems.

#### `dt.davis.problems.snapshots`

`dt.davis.problems.snapshots` contains **immutable point-in-time snapshots** of a problem's state. Every time a problem is **updated** (for example, new affected entities, a change in category, or a change in severity), a new snapshot record is written. This means a single problem will have **multiple snapshot records** over its lifecycle.

#### Query

Searches for all davis problems.

```dql
fetch dt.davis.problems
```

Searches for all unique Davis problems and return status, title and the display id.

```dql
fetch dt.davis.problems
| filter not(dt.davis.is_duplicate)
| fields id=display_id, title=event.name, status=event.status
```

Searches for all currently active, unique Davis problems and return status, title and the display id.

```dql
fetch dt.davis.problems
| filter not(dt.davis.is_duplicate)
| filter event.status == "ACTIVE"
| fields id=display_id, title=event.name, status=event.status
```

Search for details of a specific problem with a given display id.

```dql
fetch dt.davis.problems
| filter not(dt.davis.is_duplicate)
| filter display_id == "P-12345678"
| fields id=display_id, title=event.name, status=event.status
```

Count the total number of active problems in the last hour.

```dql
fetch dt.davis.problems, from:-1h
| filter not(dt.davis.is_duplicate)
| filter event.status == "ACTIVE"
| summarize active_problem_count = count()
```

Chart the number of currently active problems over the last 24 hours.

```dql
fetch dt.davis.problems, from:-24h
| filter event.status == "ACTIVE"
| makeTimeseries active_problems = count(), interval:1h, spread: timeframe(from:event.start, to:coalesce(event.end, now()))
```

Shows the logs of all entities affected by the problem 'P-12345678'.

```dql
fetch logs
| filter dt.source_entity in [
fetch dt.davis.problems
| filter display_id == "P-12345678"
| fields affected_entity_ids
]
```

Searches all point-in-time snapshots of a specific problem by its `id`, sorted by the most recent `timestamp`. The result is a chronological history of the problem's state changes.

```dql
fetch dt.davis.problems.snapshots
| filter event.id == "P-2606232"
| sort timestamp desc
```

#### Davis problem event fields

General event information.

| Attribute | Type |
| --- | --- |
| `dt.analysis.offset` | duration |
| `event.category` | string |
| `event.description` | string |
| `event.end` | string |
| `event.id` | string |
| `event.kind` | string |
| `event.name` | string |
| `event.severity` | long |
| `event.start` | string |
| `event.status` | string |
| `event.status_transition` | string |
| `timestamp` | timestamp |

#### Davis problem system fields

Fields that the Davis routine sets.

| Attribute | Type |
| --- | --- |
| `display_id` | string |
| `dt.analysis.ready` | boolean |
| `dt.davis.affected_users_count` | long |
| `dt.davis.event_ids` | string[] |
| `dt.davis.impact_level` | string |
| `dt.davis.is_duplicate` | boolean |
| `dt.davis.last_reopen_timestamp` | timestamp |
| `dt.davis.mute.status` | string |
| `dt.davis.mute.user` | string |
| `dt.duration_marker` | duration |
| `duplicate_problem_ids` | string[] |
| `labels.alerting_profile` | string[] |
| `maintenance.is_under_maintenance` | boolean |
| `resolved_problem_duration` | duration |

#### Davis problem environmental data (classic topology)

References to classic entities.

| Attribute | Type |
| --- | --- |
| `affected_entity_ids` | string[] |
| `affected_entity_names` | string[] |
| `affected_entity_types` | string[] |
| `entity_tags` | string[] |
| `related_entity_ids` | string[] |
| `related_entity_names` | string[] |
| `root_cause_entity_id` | string |
| `root_cause_entity_name` | string |

#### Davis problem environmental data (Smartscape topology)

References to Smartscape entities.

| Attribute | Type |
| --- | --- |
| `root_cause.smartscape_entity` | record |
| `smartscape.affected_entities` | record[] |
| `smartscape.affected_entity.ids` | smartscapeId[] |
| `smartscape.affected_entity.types` | string[] |
| `smartscape.related_entities` | record[] |
| `smartscape.related_entity.ids` | smartscapeId[] |
| `smartscape.related_entity.types` | string[] |

### Problem Comments

Commenting on problems works via annotation events.
They are persisted in Grail as point-in-time events (start equals end) of kind DAVIS_EVENT.

Comments support Markdown syntax and can have an optional annotation URL.

- To edit existing comments, use the same annotation ID.
- To delete comments, use the same annotation ID and omit the event.description.

#### Query

Search for problem comments for the specific problem 3417369641984270933_1773273960000V2.

```dql
fetch dt.davis.events.snapshots, from: "2026-03-12T10:17:53.560Z", to: now()
| filter event.type == "CUSTOM_ANNOTATION" and in(annotation.problem_ids, "3417369641984270933_1773273960000V2")
  and isNotNull(annotation.id) and isNotNull(annotation.problem_ids) and isNotNull(annotation.source) and isNotNull(event.name)
| fields annotation.id, annotation.problem_ids, annotation.user_id, event.name, event.start, event.description, annotation.source, annotation.url
| dedup annotation.id, sort: { event.start desc }
| filter isNotNull(event.description)
| sort event.start desc
```

#### Problem comment event fields

General event fields for problem comments.

| Attribute | Type |
| --- | --- |
| `event.description` | string |
| `event.kind` | string |
| `event.name` | string |
| `event.start` | string |
| `event.type` | string |

#### Problem comment annotation fields

Specific annotation fields for problem comments.

| Attribute | Type |
| --- | --- |
| `annotation.id` | string |
| `annotation.problem_ids` | string[] |
| `annotation.source` | string |
| `annotation.url` | string |
| `annotation.user_id` | string |

## Business Analytics (field names and types)

*Source: https://docs.dynatrace.com/docs/semantic-dictionary/model/business-analytics*

Business analytics events are a specialized class of observability data that captures critical business information with lossless precision - without sampling - from applications, logs, monitoring agents, and external APIs, connecting IT performance directly to business outcomes.
Models in this group span financial operations (cloud cost and FinOps based on the FOCUS specification), sustainability (energy consumption and carbon emissions), regulatory compliance (DORA incident classification and critical function impact), and business process monitoring (business flow KPIs, conversions, and durations).

### Business Flow KPI events

Business Flow KPI events contain a snapshot of the four main key performance indicators for a business flow configuration, which is represented as an entity in Smartscape on Grail. Each event summarizes these KPIs over a defined timeframe and is generated at a specific rate or frequency.

#### Query

Shows business flows' Revenue, Conversions, Errors, and Average Duration KPI values as well as their KPI monitoring data.

```dql
fetch bizevents
| filter event.type == "bizflow.kpis"
```

#### Business Flow KPI events fields

| Attribute | Type |
| --- | --- |
| `bizflow.analysis.label` | string |
| `bizflow.analysis.type` | string |
| `bizflow.analysis.value` | long |
| `bizflow.average_duration.value` | long |
| `bizflow.errors.value` | long |
| `bizflow.id` | string |
| `bizflow.kpi.label` | string |
| `bizflow.kpi.value` | double |
| `bizflow.name` | string |
| `bizflow.query_frequency.hours` | long |
| `bizflow.query_timeframe.hours` | long |
| `event.provider` | string |
| `event.type` | string |
| `timestamp` | timestamp |

1If not set, automatically set to value `unknown`

2If not set, automatically set to value `unknown`

### Business events

An event is an action or occurrence that takes place within a system or a service, such as when a customer completes a satisfaction survey or when a user selects a subscribe button. The system produces a signal when an event occurs. An event becomes a business event when it generates business-grade data. Dynatrace prioritizes business events separately from observability data to ensure business-grade data.

#### Query

Query bizevents in Grail.

```dql
fetch bizevents
```

#### Business events fields

| Attribute | Type |
| --- | --- |
| `event.category` | string |
| `event.id` | string |
| `event.kind` | string |
| `event.provider` | string |
| `event.type` | string |
| `timestamp` | timestamp |

1Automatically and unconditionally set to value `BIZ_EVENT`.

2If not set, automatically set to value `unknown`

3If not set, automatically set to value `unknown`

### Carbon Kubernetes cluster events

Carbon business events containing carbon dioxide emissions (in grams) and energy consumption (in watt-hours) that are calculated per Kubernetes cluster.

Emissions and electricity are based on the standard carbon.measurement events, which are required for Kubernetes estimation to work.

#### Query

Shows carbon dioxide emissions (in grams) and energy consumption (Wh) that are calculated for all Kubernetes clusters that are set up and monitored with OneAgent.

```dql
fetch bizevents
| filter event.type == "carbon.measurement.k8s.cluster"
```

#### Carbon Kubernetes cluster events fields

| Attribute | Type |
| --- | --- |
| `aws.region` | string |
| `azure.location` | string |
| `carbon.emissions` | double |
| `cloud.provider` | string |
| `cloud.region` | string |
| `dt.entity.kubernetes_cluster` | string |
| `dt.smartscape.k8s_cluster` | smartscapeId |
| `energy.measurement.cpu_wasted` | double |
| `energy.measurement.total` | double |
| `energy.measurement.total_wasted` | double |
| `event.end` | string |
| `event.id` | string |
| `event.provider` | string |
| `event.start` | string |
| `event.type` | string |
| `gcp.region` | string |
| `k8s.cluster.name` | string |
| `k8s.cluster.uid` | string |
| `k8s.cpu.allocatable` | long |
| `k8s.memory.allocatable` | double |
| `k8s.monitoring_mode` | string |
| `k8s.namespaces.count` | long |
| `k8s.nodes.count` | long |
| `k8s.workloads.count` | long |
| `monitoring.mode` | string |
| `timestamp` | timestamp |

1If not set, automatically set to value `unknown`

2If not set, automatically set to value `unknown`

### Carbon Kubernetes namespace events

Carbon business events containing carbon dioxide emissions (in grams) and energy consumption (in watt-hours) that are calculated per Kubernetes namespace.

Emissions and electricity are based on the standard carbon.measurement events, which are required for Kubernetes estimation to work.

#### Query

Shows carbon dioxide emissions (in grams) and energy consumption (Wh) that are calculated for all Kubernetes namespaces that are set up and monitored with OneAgent.

```dql
fetch bizevents
| filter event.type == "carbon.measurement.k8s.namespace"
```

#### Carbon Kubernetes namespace events fields

| Attribute | Type |
| --- | --- |
| `aws.region` | string |
| `azure.location` | string |
| `carbon.emissions` | double |
| `cloud.provider` | string |
| `cloud.region` | string |
| `dt.entity.cloud_application_namespace` | string |
| `dt.entity.kubernetes_cluster` | string |
| `dt.smartscape.k8s_namespace` | smartscapeId |
| `energy.measurement.cpu_wasted` | double |
| `energy.measurement.total` | double |
| `energy.measurement.total_wasted` | double |
| `event.end` | string |
| `event.id` | string |
| `event.provider` | string |
| `event.start` | string |
| `event.type` | string |
| `gcp.region` | string |
| `k8s.cluster.name` | string |
| `k8s.cluster.uid` | string |
| `k8s.monitoring_mode` | string |
| `k8s.namespace.name` | string |
| `k8s.pods.count` | long |
| `k8s.services.count` | long |
| `k8s.workloads.count` | long |
| `monitoring.mode` | string |
| `timestamp` | timestamp |

1If not set, automatically set to value `unknown`

2If not set, automatically set to value `unknown`

### Carbon Kubernetes node events

Carbon business events containing carbon dioxide emissions (in grams) and energy consumption (in watt-hours) that are calculated per Kubernetes node.

Emissions and electricity are based on the standard carbon.measurement events, which are required for Kubernetes estimation to work.

#### Query

Shows carbon dioxide emissions (in grams) and energy consumption (Wh) that are calculated for all Kubernetes nodes that are set up and monitored with OneAgent.

```dql
fetch bizevents
| filter event.type == "carbon.measurement.k8s.node"
```

#### Carbon Kubernetes node events fields

| Attribute | Type |
| --- | --- |
| `aws.region` | string |
| `azure.location` | string |
| `carbon.emissions` | double |
| `cloud.provider` | string |
| `cloud.region` | string |
| `dt.entity.cloud_application_namespace` | string |
| `dt.entity.kubernetes_cluster` | string |
| `dt.entity.kubernetes_node` | string |
| `dt.smartscape.k8s_node` | smartscapeId |
| `energy.measurement.cpu_wasted` | double |
| `energy.measurement.total` | double |
| `energy.measurement.total_wasted` | double |
| `event.end` | string |
| `event.id` | string |
| `event.provider` | string |
| `event.start` | string |
| `event.type` | string |
| `gcp.region` | string |
| `k8s.cluster.name` | string |
| `k8s.cluster.uid` | string |
| `k8s.containers.count` | long |
| `k8s.cpu.allocatable` | long |
| `k8s.memory.allocatable` | double |
| `k8s.monitoring_mode` | string |
| `k8s.namespace.name` | string |
| `k8s.node.name` | string |
| `k8s.pods.count` | long |
| `monitoring.mode` | string |
| `timestamp` | timestamp |

1If not set, automatically set to value `unknown`

2If not set, automatically set to value `unknown`

### Carbon business events

Carbon business events contains carbon dioxide emissions (in grams) and energy consumption (Wh) that are calculated for hosts that are set up and monitored with OneAgent. Energy calculations are based on observed infrastructure metrics. The events are generated every hour by Carbon Impact app through an automation (Workflow).

Other sources of emissions data can be ingested as business event following this schema to make it consumable by Carbon Impact app.

#### Query

Shows carbon dioxide emissions (in grams) and energy consumption (Wh) that are calculated for all hosts that are set up and monitored with OneAgent.

```dql
fetch bizevents
| filter event.type == "carbon.measurement"
```

#### Carbon business events fields

| Attribute | Type |
| --- | --- |
| `aws.region` | string |
| `azure.location` | string |
| `carbon.emissions` | double |
| `carbon.intensity` | double |
| `carbon.intensity.last_update` | string |
| `carbon.intensity.origin` | string |
| `cloud.provider` | string |
| `cloud.region` | string |
| `dt.entity.host` | string |
| `dt.entity.kubernetes_node` | string |
| `dt.smartscape.host` | smartscapeId |
| `energy.cpu_idle_threshold` | double |
| `energy.measurement.algorithm` | string |
| `energy.measurement.computing` | double |
| `energy.measurement.cooling` | double |
| `energy.measurement.cpu` | double |
| `energy.measurement.cpu_unknown` | boolean |
| `energy.measurement.cpu_wasted` | double |
| `energy.measurement.gpu` | double |
| `energy.measurement.infrastructure_overhead` | double |
| `energy.measurement.io` | double |
| `energy.measurement.machine` | double |
| `energy.measurement.memory` | double |
| `energy.measurement.missing_metrics` | string |
| `energy.measurement.network` | double |
| `energy.measurement.total` | double |
| `energy.measurement.total_wasted` | double |
| `energy.pue` | double |
| `energy.pue.last_update` | string |
| `energy.pue.origin` | string |
| `event.end` | string |
| `event.id` | string |
| `event.provider` | string |
| `event.start` | string |
| `event.type` | string |
| `execution.method` | string |
| `gcp.region` | string |
| `host.disk.size` | double |
| `host.memoryTotal` | double |
| `system.model` | string |
| `system.processor.model` | string |
| `timestamp` | timestamp |
| `utilization.cpu.average` | double |
| `utilization.io.average` | double |
| `utilization.memory.average` | double |
| `utilization.network.average` | double |
| `utilization.networkPrivate.average` | double |
| `utilization.networkPublic.average` | double |
| `utilization.networkTotal.average` | double |

1If not set, automatically set to value `unknown`

2If not set, automatically set to value `unknown`

### Compliance assistant incident event

Compliance assistant classified incidents.

#### Query

Fetch all events for classified compliance assistant incidents.

```dql
fetch bizevents
| filter event.type == "compliance.incident"
```

#### Compliance assistant incident event fields

| Attribute | Type |
| --- | --- |
| `compliance.cifs_impacted.ids` | string |
| `compliance.cifs_impacted.names` | string |
| `compliance.framework` | string |
| `compliance.incident.classified` | boolean |
| `compliance.incident.comment` | string |
| `compliance.incident.duration` | duration |
| `compliance.incident.duration_criteria` | boolean |
| `compliance.incident.economic_impact` | double |
| `compliance.incident.economic_impact_criteria` | boolean |
| `compliance.incident.name` | string |
| `compliance.incident.time.classified` | timestamp |
| `event.id` | string |
| `event.kind` | string |
| `event.provider` | string |
| `event.type` | string |
| `problem.category` | string |
| `problem.event.id` | string |
| `problem.status` | string |
| `timestamp` | timestamp |

1Unique identification criteria for the compliance incident.

### Price list business events

Price list business events contains public price list from vendors or estimated price list for on-premise instances to allow calculation of price list cost of instances that are monitored by OneAgent. The events are generated every hour by Carbon Impact app through an automation (Workflow).

#### Query

Shows the public price list from vendors or estimated price list for on-premise instances.

```dql
fetch bizevents
| filter event.type == "cost.list.price"
```

#### Price list fields

| Attribute | Type |
| --- | --- |
| `aws.region` | string |
| `azure.location` | string |
| `cloud.provider` | string |
| `cloud.region` | string |
| `event.id` | string |
| `event.provider` | string |
| `event.type` | string |
| `gcp.region` | string |
| `price.currency` | string |
| `price.total` | double |
| `resource.category` | string |
| `resource.instance.cpu_cores` | long |
| `resource.instance.memory_total` | long |
| `resource.instance.os_type` | string |
| `resource.instance.type` | string |
| `timestamp` | timestamp |

1If not set, automatically set to value `unknown`

### Price list hourly costs business events

Price list hourly costs business events contains the result of calculating the public price list cost of resources monitored by OneAgent. The events are generated every hour by Carbon Impact app through an automation (Workflow).

#### Query

Shows the costs of resources monitored by OneAgent calculated using public prices of the cloud provider.

```dql
fetch bizevents
| filter event.type == "cost.list.spend"
```

#### Instance hourly cost fields

| Attribute | Type |
| --- | --- |
| `aws.region` | string |
| `azure.location` | string |
| `cloud.provider` | string |
| `cloud.region` | string |
| `cost.currency` | string |
| `cost.total` | double |
| `dt.entity.host` | string |
| `dt.smartscape.host` | smartscapeId |
| `event.end` | string |
| `event.id` | string |
| `event.provider` | string |
| `event.start` | string |
| `event.type` | string |
| `gcp.region` | string |
| `price.currency` | string |
| `price.total` | double |
| `resource.category` | string |
| `resource.instance.cpu_cores` | long |
| `resource.instance.memory_total` | long |
| `resource.instance.os_type` | string |
| `resource.instance.type` | string |
| `timestamp` | timestamp |

1If not set, automatically set to value `unknown`

### Real billing costs events

Real billing costs events contains the real billing cost data ingested from cloud vendors. Every event is a line of the invoices ingested, and events are generated every hour for daily data, and once a day for monthly data.

#### Query

Shows all the line items of real billing cost data in USD from cloud providers

```dql
fetch bizevents
| filter event.type == "cost.real.spend"
```

#### Real billing costs events fields

| Attribute | Type |
| --- | --- |
| `aws.account.id` | string |
| `aws.availability_zone` | string |
| `aws.region` | string |
| `aws.x_CostCategories` | string |
| `aws.x_Discounts` | double |
| `aws.x_Operation` | string |
| `aws.x_ServiceCode` | string |
| `aws.x_UsageType` | string |
| `azure.availability_zones` | string[] |
| `azure.location` | string |
| `azure.resource.group` | string |
| `azure.subscription` | string |
| `cloud.availability_zone` | string |
| `cloud.provider` | string |
| `cloud.region` | string |
| `event.end` | string |
| `event.id` | string |
| `event.provider` | string |
| `event.start` | string |
| `event.type` | string |
| `focus.AvailabilityZone` | string |
| `focus.BilledCost` | double |
| `focus.BillingAccountId` | string |
| `focus.BillingAccountName` | string |
| `focus.BillingAccountType` | string |
| `focus.BillingCurrency` | string |
| `focus.BillingPeriodEnd` | string |
| `focus.BillingPeriodStart` | string |
| `focus.CapacityReservationId` | string |
| `focus.CapacityReservationStatus` | string |
| `focus.ChargeCategory` | string |
| `focus.ChargeClass` | string |
| `focus.ChargeDescription` | string |
| `focus.ChargeFrequency` | string |
| `focus.ChargePeriodEnd` | string |
| `focus.ChargePeriodStart` | string |
| `focus.CommitmentDiscountCategory` | string |
| `focus.CommitmentDiscountId` | string |
| `focus.CommitmentDiscountName` | string |
| `focus.CommitmentDiscountQuantity` | double |
| `focus.CommitmentDiscountStatus` | string |
| `focus.CommitmentDiscountType` | string |
| `focus.CommitmentDiscountUnit` | string |
| `focus.ConsumedQuantity` | double |
| `focus.ConsumedUnit` | string |
| `focus.ContractedCost` | double |
| `focus.ContractedUnitPrice` | double |
| `focus.EffectiveCost` | double |
| `focus.InvoiceId` | string |
| `focus.InvoiceIssuerName` | string |
| `focus.ListCost` | double |
| `focus.ListUnitPrice` | double |
| `focus.PricingCategory` | string |
| `focus.PricingCurrency` | string |
| `focus.PricingCurrencyContractedUnitPrice` | double |
| `focus.PricingCurrencyEffectiveCost` | double |
| `focus.PricingCurrencyListUnitPrice` | double |
| `focus.PricingQuantity` | double |
| `focus.PricingUnit` | string |
| `focus.ProviderName` | string |
| `focus.PublisherName` | string |
| `focus.RegionId` | string |
| `focus.RegionName` | string |
| `focus.ResourceId` | string |
| `focus.ResourceName` | string |
| `focus.ResourceType` | string |
| `focus.ServiceCategory` | string |
| `focus.ServiceName` | string |
| `focus.ServiceSubcategory` | string |
| `focus.SkuId` | string |
| `focus.SkuMeter` | string |
| `focus.SkuPriceDetails` | string |
| `focus.SkuPriceId` | string |
| `focus.SubAccountId` | string |
| `focus.SubAccountName` | string |
| `focus.SubAccountType` | string |
| `focus.Tags` | string |
| `focus.spec.version` | string |
| `gcp.project.id` | string |
| `gcp.region` | string |
| `gcp.zone` | string |
| `price.total.granularity` | string |
| `timestamp` | timestamp |

1If not set, automatically set to value `unknown`

## Data models not inlined here

These models document hundreds of per-technology fields each. Their common fields are already covered by the global namespaces above, so only the source links are given.

- Traces and spans: https://docs.dynatrace.com/docs/semantic-dictionary/model/trace
- Security events: https://docs.dynatrace.com/docs/semantic-dictionary/model/security-events
- Entities (classic topology): https://docs.dynatrace.com/docs/semantic-dictionary/model/dt-entities
