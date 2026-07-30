---
title: Classic topology
url: https://docs.dynatrace.com/docs/semantic-dictionary/model/dt-entities
slug: semantic-dictionary__model__dt-entities
---

# Classic topology

**Note:** This is the Classic topology model (backed by the classic entity store). For new implementations, use the Smartscape topology instead, which is Grail-backed and the recommended approach going forward.
All monitored entities that make up the Smartscape topology in Dynatrace are also accessible in DQL.

### Query

For each entity type there is a `dt.entity.*` view in Grail. You can for example query host entities with this query.

```dql
fetch dt.entity.host
```

## Entity relationships

The following fields represent relationships between monitored entities. Relationships are directed, there is also a corresponding relationship for the opposite direction. Relationships are modelled as records and contain nested fields that contain the name of the target type they reference as foreign keys.

### Query

The following example shows how to query the `runs_on` relationship for a service entity.

```dql
fetch dt.entity.service
| fieldsAdd runs_on
```

### Entity relationship fields

| Attribute | Type | Description | Examples |
| --- | --- | --- | --- |
| `accessible_by` | record | (stable) Relationship field that contains all `accessible_by`-relationships as nested fields.Opposite direction: `can_access` | |
| `affected_by` | record | (stable) Relationship field that contains all `affected_by`-relationships as nested fields.Opposite direction: `affects` | |
| `affects` | record | (stable) Relationship field that contains all `affects`-relationships as nested fields.Opposite direction: `affected_by` | |
| `balanced_by` | record | (stable) Relationship field that contains all `balanced_by`-relationships as nested fields.Opposite direction: `balances` | |
| `balances` | record | (stable) Relationship field that contains all `balances`-relationships as nested fields.Opposite direction: `balanced_by` | |
| `belongs_to` | record | (stable) Relationship field that contains all `belongs_to`-relationships as nested fields.Opposite direction: `contains` | |
| `called_by` | record | (stable) Relationship field that contains all `called_by`-relationships as nested fields.Opposite direction: `calls` | |
| `calls` | record | (stable) Relationship field that contains all `calls`-relationships as nested fields.Opposite direction: `called_by` | |
| `can_access` | record | (stable) Relationship field that contains all `can_access`-relationships as nested fields.Opposite direction: `accessible_by` | |
| `child_of` | record | (stable) Relationship field that contains all `child_of`-relationships as nested fields.Opposite direction: `parent_of` | |
| `cluster_of` | record | (stable) Relationship field that contains all `cluster_of`-relationships as nested fields.Opposite direction: `clustered_by` | |
| `clustered_by` | record | (stable) Relationship field that contains all `clustered_by`-relationships as nested fields.Opposite direction: `cluster_of` | |
| `consists_of` | record | (stable) Relationship field that contains all `consists_of`-relationships as nested fields.Opposite direction: `part_of` | |
| `contains` | record | (stable) Relationship field that contains all `contains`-relationships as nested fields.Opposite direction: `belongs_to` | |
| `group_of` | record | (stable) Relationship field that contains all `group_of`-relationships as nested fields.Opposite direction: `groups` | |
| `groups` | record | (stable) Relationship field that contains all `groups`-relationships as nested fields.Opposite direction: `group_of` | |
| `hosted_by` | record | (stable) Relationship field that contains all `hosted_by`-relationships as nested fields.Opposite direction: `hosts` | |
| `hosts` | record | (stable) Relationship field that contains all `hosts`-relationships as nested fields.Opposite direction: `hosted_by` | |
| `indirectly_receives_from` | record | (stable) Relationship field that contains all `indirectly_receives_from`-relationships as nested fields.Opposite direction: `indirectly_sends_to` | |
| `indirectly_sends_to` | record | (stable) Relationship field that contains all `indirectly_sends_to`-relationships as nested fields.Opposite direction: `indirectly_receives_from` | |
| `instance_of` | record | (stable) Relationship field that contains all `instance_of`-relationships as nested fields.Opposite direction: `instantiates` | |
| `instantiates` | record | (stable) Relationship field that contains all `instantiates`-relationships as nested fields.Opposite direction: `instance_of` | |
| `managed_by` | record | (stable) Relationship field that contains all `managed_by`-relationships as nested fields.Opposite direction: `manages` | |
| `manages` | record | (stable) Relationship field that contains all `manages`-relationships as nested fields.Opposite direction: `managed_by` | |
| `monitored_by` | record | (stable) Relationship field that contains all `monitored_by`-relationships as nested fields.Opposite direction: `monitors` | |
| `monitors` | record | (stable) Relationship field that contains all `monitors`-relationships as nested fields.Opposite direction: `monitored_by` | |
| `parent_of` | record | (stable) Relationship field that contains all `parent_of`-relationships as nested fields.Opposite direction: `child_of` | |
| `part_of` | record | (stable) Relationship field that contains all `part_of`-relationships as nested fields.Opposite direction: `consists_of` | |
| `propagated_from` | record | (stable) Relationship field that contains all `propagated_from`-relationships as nested fields.Opposite direction: `propagates_to` | |
| `propagates_to` | record | (stable) Relationship field that contains all `propagates_to`-relationships as nested fields.Opposite direction: `propagated_from` | |
| `receives_from` | record | (stable) Relationship field that contains all `receives_from`-relationships as nested fields.Opposite direction: `sends_to` | |
| `related_to` | record | (stable) Relationship field that contains all `related_to`-relationships as nested fields. This is a bidirectional relationship | |
| `runs` | record | (stable) Relationship field that contains all `runs`-relationships as nested fields.Opposite direction: `runs_on` | |
| `runs_on` | record | (stable) Relationship field that contains all `runs_on`-relationships as nested fields.Opposite direction: `runs` | |
| `same_as` | record | (stable) Relationship field that contains all `same_as`-relationships as nested fields. This is a bidirectional relationship | |
| `sends_to` | record | (stable) Relationship field that contains all `sends_to`-relationships as nested fields.Opposite direction: `receives_from` | |
| `served_by` | record | (stable) Relationship field that contains all `part_of`-relationships as nested fields.Opposite direction: `served_by` | |
| `serves` | record | (stable) Relationship field that contains all `serves`-relationships as nested fields.Opposite direction: `served_by` | |

### Relationship mapping table

Entity relationships in the previous Dynatrace (for example, the environment API v2) are mapped to the new names in DQL records according to the following table.

| Relationship name | From -> To | To -> From |
| --- | --- | --- |
| belongsTo | belongs_to | contains |
| calls | calls | called_by |
| candidateTalksWith | called_by | calls |
| hostsComputeNode | hosts | hosted_by |
| indirectlySendsToQueue | indirectly_sends_to | indirectly_receives_from |
| isAccessibleBy | accessible_by | can_access |
| isApplicationMethodOf | belongs_to | contains |
| isApplicationMethodOfGroup | belongs_to | contains |
| isApplicationOfSyntheticTest | monitored_by | monitors |
| isAzrAppServicePlanOf | contains | belongs_to |
| isAzrEventHubNamespaceOfEventHub | contains | belongs_to |
| isAzrMgmtGroupOfAzrTenant | belongs_to | contains |
| isAzrServiceBusNamespaceOfQueue | contains | belongs_to |
| isAzrServiceBusNamespaceOfTopic | contains | belongs_to |
| isAzrSQLDatabaseOfElasticPool | belongs_to | contains |
| isAzrSqlServerOfDatabase | contains | belongs_to |
| isAzrSqlServerOfElasticPool | belongs_to | contains |
| isAzrStorageAccountOfAzrEventHub | contains | belongs_to |
| isAzrSubscriptionOfAzrMgmtGroup | belongs_to | contains |
| isAzrSubscriptionOfAzrTenant | belongs_to | contains |
| isAzrSubscriptionOfCredentials | contains | belongs_to |
| isBalancedBy | balanced_by | balances |
| isBoshDeploymentOfHost | contains | belongs_to |
| isCfFoundationOfHost | contains | belongs_to |
| isCgiOfCa | belongs_to | contains |
| isCgiOfCai | belongs_to | contains |
| isCgiOfCluster | belongs_to | contains |
| isCgiOfHost | belongs_to | contains |
| isCgiOfNamespace | belongs_to | contains |
| isChildOf | child_of | parent_of |
| isClusterOfCa | cluster_of | clustered_by |
| isClusterOfCai | cluster_of | clustered_by |
| isClusterOfCni | cluster_of | clustered_by |
| isClusterOfHost | cluster_of | clustered_by |
| isClusterOfKubernetesSvc | cluster_of | clustered_by |
| isClusterOfNamespace | cluster_of | clustered_by |
| isClusterOfNode | cluster_of | clustered_by |
| isClusterOfPg | cluster_of | clustered_by |
| isClusterOfService | cluster_of | clustered_by |
| isCnpOfCai | belongs_to | contains |
| isDatastoreOf | belongs_to | contains |
| isDeviceApplicationMethodOf | belongs_to | contains |
| isDeviceApplicationMethodOfGroup | belongs_to | contains |
| isDiskOf | belongs_to | contains |
| isDockerContainerOf | contains | belongs_to |
| isDockerContainerOfPg | contains | belongs_to |
| isEbsVolumeOf | belongs_to | contains |
| isGroupOf | group_of | groups |
| isHostGroupOf | instantiates | instance_of |
| isHostOfContainer | hosts | hosted_by |
| isInstanceOf | instance_of | instantiates |
| isKubernetesSvcOfCa | balances | balanced_by |
| isKubernetesSvcOfCai | balances | balanced_by |
| isLocatedIn | belongs_to | contains |
| isMainPgiOfCgi | belongs_to | contains |
| isMemberOf | belongs_to | contains |
| isMemberOfScalingGroup | belongs_to | contains |
| isNamespaceOfCa | contains | belongs_to |
| isNamespaceOfCai | contains | belongs_to |
| isNamespaceOfCni | contains | belongs_to |
| isNamespaceOfCnp | contains | belongs_to |
| isNamespaceOfKubernetesSvc | contains | belongs_to |
| isNamespaceOfPg | contains | belongs_to |
| isNamespaceOfService | contains | belongs_to |
| isNetworkClientOf | calls | called_by |
| isNetworkClientOfHost | calls | called_by |
| isNetworkClientOfProcessGroup | calls | called_by |
| isNetworkInterfaceOf | belongs_to | contains |
| isNodeOfHost | belongs_to | contains |
| isOpenstackAvZoneOf | belongs_to | contains |
| isPartOf | belongs_to | contains |
| isPgAppOf | belongs_to | contains |
| isPgiOfCgi | belongs_to | contains |
| isPgOfCa | belongs_to | contains |
| isPgOfCai | belongs_to | contains |
| isPgOfCg | belongs_to | contains |
| isProcessOf | belongs_to | contains |
| isProcessRunningOpenstackVm | belongs_to | contains |
| isRuntimeComponentOf | belongs_to | contains |
| isRuntimeOfPgi | belongs_to | contains |
| isSameAs | same_as | same_as |
| isServedByDcrumService | served_by | serves |
| isServiceMethodOf | belongs_to | contains |
| isServiceMethodOfService | belongs_to | contains |
| isServiceOf | belongs_to | contains |
| isServiceOfProcessGroup | belongs_to | contains |
| isSiteOf | contains | belongs_to |
| isSoftwareComponentOfPgi | belongs_to | contains |
| isStepOf | belongs_to | contains |
| isUserActionOf | belongs_to | contains |
| listensOnQueue | belongs_to | contains |
| manages | manages | managed_by |
| monitors | monitors | monitored_by |
| propagatesTo | propagates_to | propagated_from |
| receivesFromQueue | receives_from | sends_to |
| runsOn | runs_on | runs |
| runsOnHost | runs_on | runs |
| runsOnProcessGroupInstance | runs_on | runs |
| runsOnResource | runs_on | runs |
| sendsToQueue | sends_to | receives_from |
| talksWithCandidate | calls | called_by |
| affects | affects | affected_by |
| isRelatedTo | related_to | related_to |

## AWS Application Load Balancer (Classic)

### Query

Query entities in Grail.

```dql
fetch dt.entity.aws_application_load_balancer
| fieldsAdd accessible_by, arn, awsVpcName, balances, beanstalkEnvironmentName, called_by, calls, dnsNames, entity.detected_name, entity.name, entity.type, icon, id, lbPortMultimap, lbUnhealthyInstances, lbUnhealthyIps, lifetime, managementZones, runs
, sitesOfBalancedInstances, tags
```

### AWS Application Load Balancer fields

| Attribute | Type | Description | Examples |
| --- | --- | --- | --- |
| `accessible_by` | record | (stable) Relationship field that contains all `accessible_by`-relationships as nested fields.Opposite direction: `can_access`**Relationships:**`string[] dt.entity.aws_credentials` | |
| `arn` | string | (deprecated) Amazon Resource Name (ARN). | `arn:aws:lambda:us-east-1:478983378254:function:acceptanceWeatherBackend` |
| `awsVpcName` | string | (deprecated) EC2 instance VPC name | `vpc-12345678` |
| `balances` | record | (stable) Relationship field that contains all `balances`-relationships as nested fields.Opposite direction: `balanced_by`**Relationships:**`string[] dt.entity.ec2_instance` | |
| `beanstalkEnvironmentName` | string | (stable) A beanstalkEnvironmentName property. | |
| `called_by` | record | (stable) Relationship field that contains all `called_by`-relationships as nested fields.Opposite direction: `calls`**Relationships:**`string[] dt.entity.aws_application_load_balancer``string[] dt.entity.aws_lambda_function``string[] dt.entity.aws_network_load_balancer``string[] dt.entity.azure_api_management_service``string[] dt.entity.azure_application_gateway``string[] dt.entity.azure_cosmos_db``string[] dt.entity.azure_event_hub_namespace``string[] dt.entity.azure_function_app``string[] dt.entity.azure_iot_hub``string[] dt.entity.azure_load_balancer``string[] dt.entity.azure_redis_cache``string[] dt.entity.azure_service_bus_namespace``string[] dt.entity.azure_sql_server``string[] dt.entity.azure_storage_account``string[] dt.entity.custom_device``string[] dt.entity.custom_device_group``string[] dt.entity.elastic_load_balancer``string[] dt.entity.host``string[] dt.entity.process_group``string[] dt.entity.process_group_instance``string[] dt.entity.relational_database_service` | |
| `calls` | record | (stable) Relationship field that contains all `calls`-relationships as nested fields.Opposite direction: `called_by`**Relationships:**`string[] dt.entity.aws_application_load_balancer``string[] dt.entity.aws_lambda_function``string[] dt.entity.aws_network_load_balancer``string[] dt.entity.azure_api_management_service``string[] dt.entity.azure_application_gateway``string[] dt.entity.azure_cosmos_db``string[] dt.entity.azure_event_hub_namespace``string[] dt.entity.azure_function_app``string[] dt.entity.azure_iot_hub``string[] dt.entity.azure_load_balancer``string[] dt.entity.azure_redis_cache``string[] dt.entity.azure_service_bus_namespace``string[] dt.entity.azure_sql_server``string[] dt.entity.azure_storage_account``string[] dt.entity.custom_device``string[] dt.entity.custom_device_group``string[] dt.entity.elastic_load_balancer``string[] dt.entity.host``string[] dt.entity.process_group``string[] dt.entity.process_group_instance``string[] dt.entity.relational_database_service` | |
| `customIconPath` | string | (stable) A custom icon property. | |
| `dnsNames` | array | (experimental) A dnsNames property. | |
| `entity.detected_name` | string | (resource) (stable) The entity name as detected by Dynatrace or defined by the data source of the entity. Depending on the entity type this can involve different heuristics. | `ip-10-100-200-5.eu-west-1.compute.internal` |
| `entity.name` | string | (resource) (stable) All entities have an entity.name field. The following fields will be considered in order to determine the value: `entity.customized_name`, `entity.conditional_name`, `entity.detected_name`. | `easyTravel` |
| `entity.type` | string | (resource) (stable) The entity type. | `host`; `service` |
| `icon` | string | (stable) An icon property. | |
| `id` | string | (stable) The entity ID. Tags: `entity-id` | |
| `ipAddress` | array | (stable) An array of IP addresses. | `10.150.160.2`; `10.150.160.3` |
| `lbBalancedIps` | array | (stable) A lbBalancedIps property. | |
| `lbPortMultimap` | record | (stable) A lbPortMultimap property. | |
| `lbUnhealthyInstances` | array | (stable) A lbUnhealthyInstances property. | |
| `lbUnhealthyIps` | array | (stable) A lbUnhealthyIps property. | |
| `lifetime` | timeframe | (stable) A complex record that contains two number fields start and end representing the timestamps of the entity being seen for the first time and for the last time. DQL datatype Duration. | |
| `managementZones` | array | (stable) Managment zones this entity belongs to. | `Cloud: Google` |
| `runs` | record | (stable) Relationship field that contains all `runs`-relationships as nested fields.Opposite direction: `runs_on`**Relationships:**`string[] dt.entity.custom_device``string[] dt.entity.queue_instance``string[] dt.entity.service``string[] dt.entity.service_instance` | |
| `sitesOfBalancedInstances` | array | (stable) A sitesOfBalancedInstances property. | |
| `tags` | string[] | (experimental) A string array containing all string representations of tags that are assigned to the entity. This includes manual tags and auto tags. The string represention contains Context, Key and Value. | `['[context]key:value', 'key:value', 'value']` |

## AWS Auto Scaling group (Classic)

### Query

Query entities in Grail.

```dql
fetch dt.entity.auto_scaling_group
| fieldsAdd accessible_by, arn, asgMaxSize,asgMinSize, asgSize, beanstalkEnvironmentName, contains, entity.detected_name, entity.name, entity.type, icon, id, instantiates, lifetime, managementZones, tags
```

### AWS Auto Scaling group fields

| Attribute | Type | Description | Examples |
| --- | --- | --- | --- |
| `accessible_by` | record | (stable) Relationship field that contains all `accessible_by`-relationships as nested fields.Opposite direction: `can_access`**Relationships:**`string[] dt.entity.aws_credentials` | |
| `arn` | string | (deprecated) Amazon Resource Name (ARN). | `arn:aws:lambda:us-east-1:478983378254:function:acceptanceWeatherBackend` |
| `asgMaxSize` | long | (experimental) An asgMaxSize property. | `42` |
| `asgMinSize` | long | (experimental) An asgMinSize property. | `42` |
| `asgSize` | long | (experimental) An asgSize property. | `42` |
| `beanstalkEnvironmentName` | string | (stable) A beanstalkEnvironmentName property. | |
| `contains` | record | (stable) Relationship field that contains all `contains`-relationships as nested fields.Opposite direction: `belongs_to`**Relationships:**`string[] dt.entity.host` | |
| `customIconPath` | string | (stable) A custom icon property. | |
| `entity.detected_name` | string | (resource) (stable) The entity name as detected by Dynatrace or defined by the data source of the entity. Depending on the entity type this can involve different heuristics. | `ip-10-100-200-5.eu-west-1.compute.internal` |
| `entity.name` | string | (resource) (stable) All entities have an entity.name field. The following fields will be considered in order to determine the value: `entity.customized_name`, `entity.conditional_name`, `entity.detected_name`. | `easyTravel` |
| `entity.type` | string | (resource) (stable) The entity type. | `host`; `service` |
| `icon` | string | (stable) An icon property. | |
| `id` | string | (stable) The entity ID. Tags: `entity-id` | |
| `instantiates` | record | (stable) Relationship field that contains all `instantiates`-relationships as nested fields.Opposite direction: `instance_of`**Relationships:**`string[] dt.entity.ec2_instance` | |
| `lifetime` | timeframe | (stable) A complex record that contains two number fields start and end representing the timestamps of the entity being seen for the first time and for the last time. DQL datatype Duration. | |
| `managementZones` | array | (stable) Managment zones this entity belongs to. | `Cloud: Google` |
| `tags` | string[] | (experimental) A string array containing all string representations of tags that are assigned to the entity. This includes manual tags and auto tags. The string represention contains Context, Key and Value. | `['[context]key:value', 'key:value', 'value']` |

## AWS Availability Zone (Classic)

### Query

Query entities in Grail.

```dql
fetch dt.entity.aws_availability_zone
| fieldsadd accessible_by,contains,entity.detected_name,entity.name,entity.type,icon,id,lifetime,managementZones,regionName,tags
```

### AWS Availability Zone fields

| Attribute | Type | Description | Examples |
| --- | --- | --- | --- |
| `accessible_by` | record | (stable) Relationship field that contains all `accessible_by`-relationships as nested fields.Opposite direction: `can_access`**Relationships:**`string[] dt.entity.aws_credentials` | |
| `contains` | record | (stable) Relationship field that contains all `contains`-relationships as nested fields.Opposite direction: `belongs_to`**Relationships:**`string[] dt.entity.aws_lambda_function``string[] dt.entity.dynamo_db_table``string[] dt.entity.ec2_instance``string[] dt.entity.host``string[] dt.entity.relational_database_service` | |
| `customIconPath` | string | (stable) A custom icon property. | |
| `entity.conditional_name` | string | (resource) (stable) The entity name as defined by conditional naming rules. This name will be calculated based on a rules on the cluster side. | `Cl-Prod1 Ser-1` |
| `entity.customized_name` | string | (resource) (stable) The entity name as defined in the entity settings screen. This name is statically defined by the user for a particular entity. | `Host 1234` |
| `entity.detected_name` | string | (resource) (stable) The entity name as detected by Dynatrace or defined by the data source of the entity. Depending on the entity type this can involve different heuristics. | `ip-10-100-200-5.eu-west-1.compute.internal` |
| `entity.name` | string | (resource) (stable) All entities have an entity.name field. The following fields will be considered in order to determine the value: `entity.customized_name`, `entity.conditional_name`, `entity.detected_name`. | `easyTravel` |
| `entity.type` | string | (resource) (stable) The entity type. | `host`; `service` |
| `gcpZone` | string | (stable) GCP zone, retrieved from instance metadata service. | |
| `icon` | string | (stable) An icon property. | |
| `id` | string | (stable) The entity ID. Tags: `entity-id` | |
| `lifetime` | timeframe | (stable) A complex record that contains two number fields start and end representing the timestamps of the entity being seen for the first time and for the last time. DQL datatype Duration. | |
| `managementZones` | array | (stable) Managment zones this entity belongs to. | `Cloud: Google` |
| `oneAgentCustomHostName` | string | (stable) The custom name defined in OneAgent config. | |
| `regionName` | string | (stable) A regionName property. | |
| `tags` | string[] | (experimental) A string array containing all string representations of tags that are assigned to the entity. This includes manual tags and auto tags. The string represention contains Context, Key and Value. | `['[context]key:value', 'key:value', 'value']` |

## AWS Credentials (Classic)

### Query

Query entities in Grail.

```dql
fetch dt.entity.aws_credentials
| fieldsadd awsAccountId,can_access,entity.detected_name,entity.name,entity.type,icon,id,lifetime,managementZones,tags
```

### AWS Credentials fields

| Attribute | Type | Description | Examples |
| --- | --- | --- | --- |
| `awsAccountId` | string | (deprecated) EC2 instance AWS account id. | `123456789012` |
| `can_access` | record | (stable) Relationship field that contains all `can_access`-relationships as nested fields.Opposite direction: `accessible_by`**Relationships:**`string[] dt.entity.auto_scaling_group``string[] dt.entity.aws_application_load_balancer``string[] dt.entity.aws_availability_zone``string[] dt.entity.aws_lambda_function``string[] dt.entity.aws_network_load_balancer``string[] dt.entity.custom_device``string[] dt.entity.custom_device_group``string[] dt.entity.dynamo_db_table``string[] dt.entity.ec2_instance``string[] dt.entity.elastic_load_balancer``string[] dt.entity.relational_database_service``string[] dt.entity.s3bucket` | |
| `customIconPath` | string | (stable) A custom icon property. | |
| `entity.detected_name` | string | (resource) (stable) The entity name as detected by Dynatrace or defined by the data source of the entity. Depending on the entity type this can involve different heuristics. | `ip-10-100-200-5.eu-west-1.compute.internal` |
| `entity.name` | string | (resource) (stable) All entities have an entity.name field. The following fields will be considered in order to determine the value: `entity.customized_name`, `entity.conditional_name`, `entity.detected_name`. | `easyTravel` |
| `entity.type` | string | (resource) (stable) The entity type. | `host`; `service` |
| `icon` | string | (stable) An icon property. | |
| `id` | string | (stable) The entity ID. Tags: `entity-id` | |
| `lifetime` | timeframe | (stable) A complex record that contains two number fields start and end representing the timestamps of the entity being seen for the first time and for the last time. DQL datatype Duration. | |
| `managementZones` | array | (stable) Managment zones this entity belongs to. | `Cloud: Google` |
| `tags` | string[] | (experimental) A string array containing all string representations of tags that are assigned to the entity. This includes manual tags and auto tags. The string represention contains Context, Key and Value. | `['[context]key:value', 'key:value', 'value']` |

## AWS Dynamo DB Table (Classic)

### Query

Query entities in Grail.

```dql
fetch dt.entity.dynamo_db_table
| fieldsadd accessible_by, arn, belongs_to, entity.detected_name, entity.name, entity.type, icon, id, lifetime, tags
```

### AWS Dynamo DB Table fields

| Attribute | Type | Description | Examples |
| --- | --- | --- | --- |
| `accessible_by` | record | (stable) Relationship field that contains all `accessible_by`-relationships as nested fields.Opposite direction: `can_access`**Relationships:**`string[] dt.entity.aws_credentials` | |
| `arn` | string | (deprecated) Amazon Resource Name (ARN). | `arn:aws:lambda:us-east-1:478983378254:function:acceptanceWeatherBackend` |
| `belongs_to` | record | (stable) Relationship field that contains all `belongs_to`-relationships as nested fields.Opposite direction: `contains`**Relationships:**`string dt.entity.aws_availability_zone` | |
| `customIconPath` | string | (stable) A custom icon property. | |
| `entity.detected_name` | string | (resource) (stable) The entity name as detected by Dynatrace or defined by the data source of the entity. Depending on the entity type this can involve different heuristics. | `ip-10-100-200-5.eu-west-1.compute.internal` |
| `entity.name` | string | (resource) (stable) All entities have an entity.name field. The following fields will be considered in order to determine the value: `entity.customized_name`, `entity.conditional_name`, `entity.detected_name`. | `easyTravel` |
| `entity.type` | string | (resource) (stable) The entity type. | `host`; `service` |
| `icon` | string | (stable) An icon property. | |
| `id` | string | (stable) The entity ID. Tags: `entity-id` | |
| `lifetime` | timeframe | (stable) A complex record that contains two number fields start and end representing the timestamps of the entity being seen for the first time and for the last time. DQL datatype Duration. | |
| `tags` | string[] | (experimental) A string array containing all string representations of tags that are assigned to the entity. This includes manual tags and auto tags. The string represention contains Context, Key and Value. | `['[context]key:value', 'key:value', 'value']` |

## AWS EBS volume (Classic)

### Query

Query entities in Grail.

```dql
fetch dt.entity.ebs_volume
| fieldsadd arn, belongs_to, creationTimestamp, deviceName, ebsSnapshotId, ebsType, entity.detected_name, entity.name, entity.type, icon, id, iops, lifetime, tags
```

### AWS EBS volume fields

| Attribute | Type | Description | Examples |
| --- | --- | --- | --- |
| `arn` | string | (deprecated) Amazon Resource Name (ARN). | `arn:aws:lambda:us-east-1:478983378254:function:acceptanceWeatherBackend` |
| `belongs_to` | record | (stable) Relationship field that contains all `belongs_to`-relationships as nested fields.Opposite direction: `contains`**Relationships:**`string[] dt.entity.disk``string[] dt.entity.ec2_instance` | |
| `creationTimestamp` | timestamp | (stable) A creationTimestamp property. | |
| `customIconPath` | string | (stable) A custom icon property. | |
| `deviceName` | string | (stable) A deviceName property. | |
| `ebsSnapshotId` | string | (stable) An ebsSnapshotId property. | |
| `ebsType` | string | (stable) An ebsType property. | |
| `entity.detected_name` | string | (resource) (stable) The entity name as detected by Dynatrace or defined by the data source of the entity. Depending on the entity type this can involve different heuristics. | `ip-10-100-200-5.eu-west-1.compute.internal` |
| `entity.name` | string | (resource) (stable) All entities have an entity.name field. The following fields will be considered in order to determine the value: `entity.customized_name`, `entity.conditional_name`, `entity.detected_name`. | `easyTravel` |
| `entity.type` | string | (resource) (stable) The entity type. | `host`; `service` |
| `icon` | string | (stable) An icon property. | |
| `id` | string | (stable) The entity ID. Tags: `entity-id` | |
| `iops` | long | (experimental) An iops property. | `42` |
| `lifetime` | timeframe | (stable) A complex record that contains two number fields start and end representing the timestamps of the entity being seen for the first time and for the last time. DQL datatype Duration. | |
| `tags` | string[] | (experimental) A string array containing all string representations of tags that are assigned to the entity. This includes manual tags and auto tags. The string represention contains Context, Key and Value. | `['[context]key:value', 'key:value', 'value']` |

## AWS EC2 instance (Classic)

Fields used for dt.entity.ec2_instance.

### Query

Query entities in Grail.

```dql
fetch dt.entity.ec2_instance
| fieldsadd accessible_by, amiId, arn, awsBasicMonitoring, awsBasicMonitoringSince, awsInstanceId, awsInstanceType, awsSecurityGroup, awsVpcName, balanced_by, beanstalkEnvironmentName, belongs_to, contains, entity.detected_name, entity.name, entity.type, icon, id, instance_of, lifetime, localHostName, localIp, managementZones, osArchitecture, publicHostName, publicIp, runs, tags, virtualizedDiskType
```

### AWS EC2 instance

| Attribute | Type | Description | Examples |
| --- | --- | --- | --- |
| `accessible_by` | record | (stable) Relationship field that contains all `accessible_by`-relationships as nested fields.Opposite direction: `can_access`**Relationships:**`string[] dt.entity.aws_credentials` | |
| `amiId` | string | (stable) An amiId property. | |
| `arn` | string | (deprecated) Amazon Resource Name (ARN). | `arn:aws:lambda:us-east-1:478983378254:function:acceptanceWeatherBackend` |
| `awsBasicMonitoring` | boolean | (deprecated) EC2 instance basic monitoring mode enabled. | `true` |
| `awsBasicMonitoringSince` | long | (deprecated) EC2 instance basic monitoring mode since. | `42` |
| `awsInstanceId` | string | (deprecated) EC2 instance unique identifier. | `i-0922cda4579db3a45` |
| `awsInstanceType` | string | (deprecated) EC2 instance type. | `t3.large` |
| `awsSecurityGroup` | array | (deprecated) EC2 instance security group. | |
| `awsVpcName` | string | (deprecated) EC2 instance VPC name | `vpc-12345678` |
| `balanced_by` | record | (stable) Relationship field that contains all `balanced_by`-relationships as nested fields.Opposite direction: `balances`**Relationships:**`string[] dt.entity.aws_application_load_balancer``string[] dt.entity.aws_network_load_balancer``string[] dt.entity.elastic_load_balancer` | |
| `beanstalkEnvironmentName` | string | (stable) A beanstalkEnvironmentName property. | |
| `belongs_to` | record | (stable) Relationship field that contains all `belongs_to`-relationships as nested fields.Opposite direction: `contains`**Relationships:**`string dt.entity.aws_availability_zone` | |
| `contains` | record | (stable) Relationship field that contains all `contains`-relationships as nested fields.Opposite direction: `belongs_to`**Relationships:**`string[] dt.entity.ebs_volume` | |
| `customIconPath` | string | (stable) A custom icon property. | |
| `entity.detected_name` | string | (resource) (stable) The entity name as detected by Dynatrace or defined by the data source of the entity. Depending on the entity type this can involve different heuristics. | `ip-10-100-200-5.eu-west-1.compute.internal` |
| `entity.name` | string | (resource) (stable) All entities have an entity.name field. The following fields will be considered in order to determine the value: `entity.customized_name`, `entity.conditional_name`, `entity.detected_name`. | `easyTravel` |
| `entity.type` | string | (resource) (stable) The entity type. | `host`; `service` |
| `icon` | string | (stable) An icon property. | |
| `id` | string | (stable) The entity ID. Tags: `entity-id` | |
| `instance_of` | record | (stable) Relationship field that contains all `instance_of`-relationships as nested fields.Opposite direction: `instantiates`**Relationships:**`string dt.entity.auto_scaling_group` | |
| `lifetime` | timeframe | (stable) A complex record that contains two number fields start and end representing the timestamps of the entity being seen for the first time and for the last time. DQL datatype Duration. | |
| `localHostName` | string | (stable) A localHostName property. | |
| `localIp` | string | (stable) A localIp property. | |
| `managementZones` | array | (stable) Managment zones this entity belongs to. | `Cloud: Google` |
| `osArchitecture` | string | (stable) Architecture of the CPU, discovered from the operating system. | `X86` |
| `publicHostName` | string | (stable) A publicHostName property. | |
| `publicIp` | string | (stable) A publicIp property. | |
| `runs` | record | (stable) Relationship field that contains all `runs`-relationships as nested fields.Opposite direction: `runs_on`**Relationships:**`string dt.entity.host` | |
| `tags` | string[] | (experimental) A string array containing all string representations of tags that are assigned to the entity. This includes manual tags and auto tags. The string represention contains Context, Key and Value. | `['[context]key:value', 'key:value', 'value']` |
| `virtualizedDiskType` | string | (stable) A virtualizedDiskType property. | |

## AWS Elastic Load Balancer (Classic)

### Query

Query entities in Grail.

```dql
fetch dt.entity.elastic_load_balancer
| fieldsadd accessible_by, arn, awsVpcName, balances, beanstalkEnvironmentName, called_by, calls, dnsNames, elbDnsName, elbPortMap, entity.detected_name, entity.name, entity.type, icon, id, ipAddress, lbPortMultimap, lbUnhealthyInstances, lifetime, managementZones, runs, sitesOfBalancedInstances, tags
```

### AWS Elastic Load Balancer fields

| Attribute | Type | Description | Examples |
| --- | --- | --- | --- |
| `accessible_by` | record | (stable) Relationship field that contains all `accessible_by`-relationships as nested fields.Opposite direction: `can_access`**Relationships:**`string[] dt.entity.aws_credentials` | |
| `arn` | string | (deprecated) Amazon Resource Name (ARN). | `arn:aws:lambda:us-east-1:478983378254:function:acceptanceWeatherBackend` |
| `awsVpcName` | string | (deprecated) EC2 instance VPC name | `vpc-12345678` |
| `balances` | record | (stable) Relationship field that contains all `balances`-relationships as nested fields.Opposite direction: `balanced_by`**Relationships:**`string[] dt.entity.ec2_instance` | |
| `beanstalkEnvironmentName` | string | (stable) A beanstalkEnvironmentName property. | |
| `called_by` | record | (stable) Relationship field that contains all `called_by`-relationships as nested fields.Opposite direction: `calls`**Relationships:**`string[] dt.entity.aws_application_load_balancer``string[] dt.entity.aws_lambda_function``string[] dt.entity.aws_network_load_balancer``string[] dt.entity.azure_api_management_service``string[] dt.entity.azure_application_gateway``string[] dt.entity.azure_cosmos_db``string[] dt.entity.azure_event_hub_namespace``string[] dt.entity.azure_function_app``string[] dt.entity.azure_iot_hub``string[] dt.entity.azure_load_balancer``string[] dt.entity.azure_redis_cache``string[] dt.entity.azure_service_bus_namespace``string[] dt.entity.azure_sql_server``string[] dt.entity.azure_storage_account``string[] dt.entity.custom_device``string[] dt.entity.custom_device_group``string[] dt.entity.elastic_load_balancer``string[] dt.entity.host``string[] dt.entity.process_group``string[] dt.entity.process_group_instance``string[] dt.entity.relational_database_service` | |
| `calls` | record | (stable) Relationship field that contains all `calls`-relationships as nested fields.Opposite direction: `called_by`**Relationships:**`string[] dt.entity.aws_application_load_balancer``string[] dt.entity.aws_lambda_function``string[] dt.entity.aws_network_load_balancer``string[] dt.entity.azure_api_management_service``string[] dt.entity.azure_application_gateway``string[] dt.entity.azure_cosmos_db``string[] dt.entity.azure_event_hub_namespace``string[] dt.entity.azure_function_app``string[] dt.entity.azure_iot_hub``string[] dt.entity.azure_load_balancer``string[] dt.entity.azure_redis_cache``string[] dt.entity.azure_service_bus_namespace``string[] dt.entity.azure_sql_server``string[] dt.entity.azure_storage_account``string[] dt.entity.custom_device``string[] dt.entity.custom_device_group``string[] dt.entity.elastic_load_balancer``string[] dt.entity.host``string[] dt.entity.process_group``string[] dt.entity.process_group_instance``string[] dt.entity.relational_database_service` | |
| `customIconPath` | string | (stable) A custom icon property. | |
| `dnsNames` | array | (experimental) A dnsNames property. | |
| `elbDnsName` | string | (stable) An elbDnsName property. | |
| `elbPortMap` | record | (stable) An elbPortMap property. | |
| `entity.detected_name` | string | (resource) (stable) The entity name as detected by Dynatrace or defined by the data source of the entity. Depending on the entity type this can involve different heuristics. | `ip-10-100-200-5.eu-west-1.compute.internal` |
| `entity.name` | string | (resource) (stable) All entities have an entity.name field. The following fields will be considered in order to determine the value: `entity.customized_name`, `entity.conditional_name`, `entity.detected_name`. | `easyTravel` |
| `entity.type` | string | (resource) (stable) The entity type. | `host`; `service` |
| `icon` | string | (stable) An icon property. | |
| `id` | string | (stable) The entity ID. Tags: `entity-id` | |
| `ipAddress` | array | (stable) An array of IP addresses. | `10.150.160.2`; `10.150.160.3` |
| `lbPortMultimap` | record | (stable) A lbPortMultimap property. | |
| `lbUnhealthyInstances` | array | (stable) A lbUnhealthyInstances property. | |
| `lifetime` | timeframe | (stable) A complex record that contains two number fields start and end representing the timestamps of the entity being seen for the first time and for the last time. DQL datatype Duration. | |
| `managementZones` | array | (stable) Managment zones this entity belongs to. | `Cloud: Google` |
| `runs` | record | (stable) Relationship field that contains all `runs`-relationships as nested fields.Opposite direction: `runs_on`**Relationships:**`string[] dt.entity.custom_device``string[] dt.entity.queue_instance``string[] dt.entity.service``string[] dt.entity.service_instance` | |
| `sitesOfBalancedInstances` | array | (stable) A sitesOfBalancedInstances property. | |
| `tags` | string[] | (experimental) A string array containing all string representations of tags that are assigned to the entity. This includes manual tags and auto tags. The string represention contains Context, Key and Value. | `['[context]key:value', 'key:value', 'value']` |

## AWS Lambda (Classic)

### Query

Query entities in Grail.

```dql
fetch dt.entity.aws_lambda_function
| fieldsadd accessible_by,apiEndpointUrls,arn,awsCodeSize,awsMemorySize,awsNameTag,awsRuntime,awsTimeout,awsVersion,belongs_to,called_by,calls,entity.detected_name,entity.name,entity.type,icon,id,lifetime,managementZones,runs,softwareTechnologies,tags
```

### AWS Lambda function fields

| Attribute | Type | Description | Examples |
| --- | --- | --- | --- |
| `accessible_by` | record | (stable) Relationship field that contains all `accessible_by`-relationships as nested fields.Opposite direction: `can_access`**Relationships:**`string[] dt.entity.aws_credentials` | |
| `apiEndpointUrls` | array | (stable) An apiEndpointUrls property. | |
| `arn` | string | (deprecated) Amazon Resource Name (ARN). | `arn:aws:lambda:us-east-1:478983378254:function:acceptanceWeatherBackend` |
| `awsCodeSize` | long | (deprecated) AWS Lambda Code size. | `42` |
| `awsMemorySize` | long | (deprecated) AWS Lambda memory size. | `42` |
| `awsRuntime` | string | (deprecated) AWS Lambda runtime. | `nodejs20.x` |
| `awsTimeout` | long | (deprecated) AWS Lambda timeout. | `42` |
| `awsVersion` | string | (deprecated) AWS Lambda version. | `$LATEST` |
| `belongs_to` | record | (stable) Relationship field that contains all `belongs_to`-relationships as nested fields.Opposite direction: `contains`**Relationships:**`string dt.entity.aws_availability_zone` | |
| `called_by` | record | (stable) Relationship field that contains all `called_by`-relationships as nested fields.Opposite direction: `calls`**Relationships:**`string[] dt.entity.aws_application_load_balancer``string[] dt.entity.aws_lambda_function``string[] dt.entity.aws_network_load_balancer``string[] dt.entity.azure_api_management_service``string[] dt.entity.azure_application_gateway``string[] dt.entity.azure_cosmos_db``string[] dt.entity.azure_event_hub_namespace``string[] dt.entity.azure_function_app``string[] dt.entity.azure_iot_hub``string[] dt.entity.azure_load_balancer``string[] dt.entity.azure_redis_cache``string[] dt.entity.azure_service_bus_namespace``string[] dt.entity.azure_sql_server``string[] dt.entity.azure_storage_account``string[] dt.entity.custom_device``string[] dt.entity.custom_device_group``string[] dt.entity.elastic_load_balancer``string[] dt.entity.process_group``string[] dt.entity.process_group_instance``string[] dt.entity.relational_database_service` | |
| `calls` | record | (stable) Relationship field that contains all `calls`-relationships as nested fields.Opposite direction: `called_by`**Relationships:**`string[] dt.entity.aws_application_load_balancer``string[] dt.entity.aws_lambda_function``string[] dt.entity.aws_network_load_balancer``string[] dt.entity.azure_api_management_service``string[] dt.entity.azure_application_gateway``string[] dt.entity.azure_cosmos_db``string[] dt.entity.azure_event_hub_namespace``string[] dt.entity.azure_function_app``string[] dt.entity.azure_iot_hub``string[] dt.entity.azure_load_balancer``string[] dt.entity.azure_redis_cache``string[] dt.entity.azure_service_bus_namespace``string[] dt.entity.azure_sql_server``string[] dt.entity.azure_storage_account``string[] dt.entity.custom_device``string[] dt.entity.custom_device_group``string[] dt.entity.elastic_load_balancer``string[] dt.entity.host``string[] dt.entity.process_group``string[] dt.entity.process_group_instance``string[] dt.entity.relational_database_service` | |
| `customIconPath` | string | (stable) A custom icon property. | |
| `entity.detected_name` | string | (resource) (stable) The entity name as detected by Dynatrace or defined by the data source of the entity. Depending on the entity type this can involve different heuristics. | `ip-10-100-200-5.eu-west-1.compute.internal` |
| `entity.name` | string | (resource) (stable) All entities have an entity.name field. The following fields will be considered in order to determine the value: `entity.customized_name`, `entity.conditional_name`, `entity.detected_name`. | `easyTravel` |
| `entity.type` | string | (resource) (stable) The entity type. | `host`; `service` |
| `icon` | string | (stable) An icon property. | |
| `id` | string | (stable) The entity ID. Tags: `entity-id` | |
| `lifetime` | timeframe | (stable) A complex record that contains two number fields start and end representing the timestamps of the entity being seen for the first time and for the last time. DQL datatype Duration. | |
| `managementZones` | array | (stable) Managment zones this entity belongs to. | `Cloud: Google` |
| `runs` | record | (stable) Relationship field that contains all `runs`-relationships as nested fields.Opposite direction: `runs_on`**Relationships:**`string[] dt.entity.custom_device``string[] dt.entity.queue_instance``string[] dt.entity.service``string[] dt.entity.service_instance` | |
| `softwareTechnologies` | array | (stable) A collection of software technologies relevant for given entity. It can describe role of given entity, but also includes supplementary technologies used, such as known third party libraries. Each technology is a triplet of type, edition and version. | `type:DOTNET,edition:.NET Framework,version:4.8.9139.0`; `type:KUBERNETES,edition:worker,version:null` |
| `tags` | string[] | (experimental) A string array containing all string representations of tags that are assigned to the entity. This includes manual tags and auto tags. The string represention contains Context, Key and Value. | `['[context]key:value', 'key:value', 'value']` |

## AWS Network Load Balancer (Classic)

### Query

Query entities in Grail.

```dql
fetch dt.entity.aws_network_load_balancer
| fieldsadd accessible_by,arn,awsVpcName,balances,beanstalkEnvironmentName,called_by,calls,dnsNames,entity.detected_name,entity.name,entity.type,icon,id,ipAddress,lbBalancedIps,lbPortMultimap,lbUnhealthyInstances,lbUnhealthyIps,lifetime,managementZones,runs,sitesOfBalancedInstances,tags
```

### AWS Network Load Balancer fields

| Attribute | Type | Description | Examples |
| --- | --- | --- | --- |
| `accessible_by` | record | (stable) Relationship field that contains all `accessible_by`-relationships as nested fields.Opposite direction: `can_access`**Relationships:**`string[] dt.entity.aws_credentials` | |
| `arn` | string | (deprecated) Amazon Resource Name (ARN). | `arn:aws:lambda:us-east-1:478983378254:function:acceptanceWeatherBackend` |
| `awsVpcName` | string | (deprecated) EC2 instance VPC name | `vpc-12345678` |
| `balances` | record | (stable) Relationship field that contains all `balances`-relationships as nested fields.Opposite direction: `balanced_by`**Relationships:**`string[] dt.entity.ec2_instance` | |
| `beanstalkEnvironmentName` | string | (stable) A beanstalkEnvironmentName property. | |
| `called_by` | record | (stable) Relationship field that contains all `called_by`-relationships as nested fields.Opposite direction: `calls`**Relationships:**`string[] dt.entity.aws_application_load_balancer``string[] dt.entity.aws_lambda_function``string[] dt.entity.aws_network_load_balancer``string[] dt.entity.azure_api_management_service``string[] dt.entity.azure_application_gateway``string[] dt.entity.azure_cosmos_db``string[] dt.entity.azure_event_hub_namespace``string[] dt.entity.azure_function_app``string[] dt.entity.azure_iot_hub``string[] dt.entity.azure_load_balancer``string[] dt.entity.azure_redis_cache``string[] dt.entity.azure_service_bus_namespace``string[] dt.entity.azure_sql_server``string[] dt.entity.azure_storage_account``string[] dt.entity.custom_device``string[] dt.entity.custom_device_group``string[] dt.entity.elastic_load_balancer``string[] dt.entity.host``string[] dt.entity.process_group``string[] dt.entity.process_group_instance``string[] dt.entity.relational_database_service` | |
| `calls` | record | (stable) Relationship field that contains all `calls`-relationships as nested fields.Opposite direction: `called_by`**Relationships:**`string[] dt.entity.aws_application_load_balancer``string[] dt.entity.aws_lambda_function``string[] dt.entity.aws_network_load_balancer``string[] dt.entity.azure_api_management_service``string[] dt.entity.azure_application_gateway``string[] dt.entity.azure_cosmos_db``string[] dt.entity.azure_event_hub_namespace``string[] dt.entity.azure_function_app``string[] dt.entity.azure_iot_hub``string[] dt.entity.azure_load_balancer``string[] dt.entity.azure_redis_cache``string[] dt.entity.azure_service_bus_namespace``string[] dt.entity.azure_sql_server``string[] dt.entity.azure_storage_account``string[] dt.entity.custom_device``string[] dt.entity.custom_device_group``string[] dt.entity.elastic_load_balancer``string[] dt.entity.host``string[] dt.entity.process_group``string[] dt.entity.process_group_instance``string[] dt.entity.relational_database_service` | |
| `customIconPath` | string | (stable) A custom icon property. | |
| `dnsNames` | array | (experimental) A dnsNames property. | |
| `entity.detected_name` | string | (resource) (stable) The entity name as detected by Dynatrace or defined by the data source of the entity. Depending on the entity type this can involve different heuristics. | `ip-10-100-200-5.eu-west-1.compute.internal` |
| `entity.name` | string | (resource) (stable) All entities have an entity.name field. The following fields will be considered in order to determine the value: `entity.customized_name`, `entity.conditional_name`, `entity.detected_name`. | `easyTravel` |
| `entity.type` | string | (resource) (stable) The entity type. | `host`; `service` |
| `icon` | string | (stable) An icon property. | |
| `id` | string | (stable) The entity ID. Tags: `entity-id` | |
| `ipAddress` | array | (stable) An array of IP addresses. | `10.150.160.2`; `10.150.160.3` |
| `lbBalancedIps` | array | (stable) A lbBalancedIps property. | |
| `lbPortMultimap` | record | (stable) A lbPortMultimap property. | |
| `lbUnhealthyInstances` | array | (stable) A lbUnhealthyInstances property. | |
| `lbUnhealthyIps` | array | (stable) A lbUnhealthyIps property. | |
| `lifetime` | timeframe | (stable) A complex record that contains two number fields start and end representing the timestamps of the entity being seen for the first time and for the last time. DQL datatype Duration. | |
| `managementZones` | array | (stable) Managment zones this entity belongs to. | `Cloud: Google` |
| `runs` | record | (stable) Relationship field that contains all `runs`-relationships as nested fields.Opposite direction: `runs_on`**Relationships:**`string[] dt.entity.custom_device``string[] dt.entity.queue_instance``string[] dt.entity.service``string[] dt.entity.service_instance` | |
| `sitesOfBalancedInstances` | array | (stable) A sitesOfBalancedInstances property. | |
| `tags` | string[] | (experimental) A string array containing all string representations of tags that are assigned to the entity. This includes manual tags and auto tags. The string represention contains Context, Key and Value. | `['[context]key:value', 'key:value', 'value']` |

## AWS Relational Database Service (Classic)

### Query

Query entities in Grail.

```dql
fetch dt.entity.relational_database_service
| fieldsadd accessible_by, arn, beanstalkEnvironmentName, belongs_to, called_by, calls, dnsNames, entity.detected_name, entity.name, entity.type, icon, id, iops, ipAddress, lifetime, managementZones, rdsDbInstanceClass, rdsDbInstanceIdentifier, rdsDbName, rdsDbSnapshotIdentifier, rdsEndpoint, rdsEngine, rdsEngineVersion, rdsMultiAz, rdsPort, rdsPrimaryAvailabilityZone, rdsSecondaryAvailabilityZone, runs, state, tags
```

### AWS Relational Database Service fields

| Attribute | Type | Description | Examples |
| --- | --- | --- | --- |
| `accessible_by` | record | (stable) Relationship field that contains all `accessible_by`-relationships as nested fields.Opposite direction: `can_access`**Relationships:**`string[] dt.entity.aws_credentials` | |
| `arn` | string | (deprecated) Amazon Resource Name (ARN). | `arn:aws:lambda:us-east-1:478983378254:function:acceptanceWeatherBackend` |
| `beanstalkEnvironmentName` | string | (stable) A beanstalkEnvironmentName property. | |
| `belongs_to` | record | (stable) Relationship field that contains all `belongs_to`-relationships as nested fields.Opposite direction: `contains`**Relationships:**`string dt.entity.aws_availability_zone` | |
| `called_by` | record | (stable) Relationship field that contains all `called_by`-relationships as nested fields.Opposite direction: `calls`**Relationships:**`string[] dt.entity.aws_application_load_balancer``string[] dt.entity.aws_lambda_function``string[] dt.entity.aws_network_load_balancer``string[] dt.entity.azure_api_management_service``string[] dt.entity.azure_application_gateway``string[] dt.entity.azure_cosmos_db``string[] dt.entity.azure_event_hub_namespace``string[] dt.entity.azure_function_app``string[] dt.entity.azure_iot_hub``string[] dt.entity.azure_load_balancer``string[] dt.entity.azure_redis_cache``string[] dt.entity.azure_service_bus_namespace``string[] dt.entity.azure_sql_server``string[] dt.entity.azure_storage_account``string[] dt.entity.custom_device``string[] dt.entity.custom_device_group``string[] dt.entity.elastic_load_balancer``string[] dt.entity.host``string[] dt.entity.process_group``string[] dt.entity.process_group_instance``string[] dt.entity.relational_database_service` | |
| `calls` | record | (stable) Relationship field that contains all `calls`-relationships as nested fields.Opposite direction: `called_by`**Relationships:**`string[] dt.entity.aws_application_load_balancer``string[] dt.entity.aws_lambda_function``string[] dt.entity.aws_network_load_balancer``string[] dt.entity.azure_api_management_service``string[] dt.entity.azure_application_gateway``string[] dt.entity.azure_cosmos_db``string[] dt.entity.azure_event_hub_namespace``string[] dt.entity.azure_function_app``string[] dt.entity.azure_iot_hub``string[] dt.entity.azure_load_balancer``string[] dt.entity.azure_redis_cache``string[] dt.entity.azure_service_bus_namespace``string[] dt.entity.azure_sql_server``string[] dt.entity.azure_storage_account``string[] dt.entity.custom_device``string[] dt.entity.custom_device_group``string[] dt.entity.elastic_load_balancer``string[] dt.entity.host``string[] dt.entity.process_group``string[] dt.entity.process_group_instance``string[] dt.entity.relational_database_service` | |
| `customIconPath` | string | (stable) A custom icon property. | |
| `dnsNames` | array | (experimental) A dnsNames property. | |
| `entity.detected_name` | string | (resource) (stable) The entity name as detected by Dynatrace or defined by the data source of the entity. Depending on the entity type this can involve different heuristics. | `ip-10-100-200-5.eu-west-1.compute.internal` |
| `entity.name` | string | (resource) (stable) All entities have an entity.name field. The following fields will be considered in order to determine the value: `entity.customized_name`, `entity.conditional_name`, `entity.detected_name`. | `easyTravel` |
| `entity.type` | string | (resource) (stable) The entity type. | `host`; `service` |
| `icon` | string | (stable) An icon property. | |
| `id` | string | (stable) The entity ID. Tags: `entity-id` | |
| `iops` | long | (experimental) An iops property. | `42` |
| `ipAddress` | array | (stable) An array of IP addresses. | `10.150.160.2`; `10.150.160.3` |
| `lifetime` | timeframe | (stable) A complex record that contains two number fields start and end representing the timestamps of the entity being seen for the first time and for the last time. DQL datatype Duration. | |
| `managementZones` | array | (stable) Managment zones this entity belongs to. | `Cloud: Google` |
| `rdsDbInstanceClass` | string | (stable) A rdsDbInstanceClass property. | |
| `rdsDbInstanceIdentifier` | string | (stable) A rdsDbInstanceIdentifier property. | |
| `rdsDbName` | string | (stable) A rdsDbName property. | |
| `rdsDbSnapshotIdentifier` | string | (stable) A rdsDbSnapshotIdentifier property. | |
| `rdsEndpoint` | string | (stable) A rdsEndpoint property. | |
| `rdsEngine` | string | (stable) A rdsEngine property. | |
| `rdsEngineVersion` | string | (stable) A rdsEngineVersion property. | |
| `rdsMultiAz` | boolean | (stable) A rdsMultiAz property. | `true` |
| `rdsPort` | long | (experimental) A rdsPort property. | `42` |
| `rdsPrimaryAvailabilityZone` | string | (stable) A rdsPrimaryAvailabilityZone property. | |
| `rdsSecondaryAvailabilityZone` | string | (stable) A rdsSecondaryAvailabilityZone property. | |
| `runs` | record | (stable) Relationship field that contains all `runs`-relationships as nested fields.Opposite direction: `runs_on`**Relationships:**`string[] dt.entity.custom_device``string[] dt.entity.queue_instance``string[] dt.entity.service``string[] dt.entity.service_instance` | |
| `state` | string | (experimental) State related to availability monitoring. | `RUNNING` |
| `tags` | string[] | (experimental) A string array containing all string representations of tags that are assigned to the entity. This includes manual tags and auto tags. The string represention contains Context, Key and Value. | `['[context]key:value', 'key:value', 'value']` |

## AWS S3 bucket (Classic)

### Query

Query entities in Grail.

```dql
fetch dt.entity.s3bucket
| fieldsadd accessible_by, arn, creationTimestamp, entity.detected_name, entity.name, entity.type, icon, id, lifetime, tags
```

### AWS S3 bucket fields

| Attribute | Type | Description | Examples |
| --- | --- | --- | --- |
| `accessible_by` | record | (stable) Relationship field that contains all `accessible_by`-relationships as nested fields.Opposite direction: `can_access`**Relationships:**`string[] dt.entity.aws_credentials` | |
| `arn` | string | (deprecated) Amazon Resource Name (ARN). | `arn:aws:lambda:us-east-1:478983378254:function:acceptanceWeatherBackend` |
| `creationTimestamp` | timestamp | (stable) A creationTimestamp property. | |
| `customIconPath` | string | (stable) A custom icon property. | |
| `entity.detected_name` | string | (resource) (stable) The entity name as detected by Dynatrace or defined by the data source of the entity. Depending on the entity type this can involve different heuristics. | `ip-10-100-200-5.eu-west-1.compute.internal` |
| `entity.name` | string | (resource) (stable) All entities have an entity.name field. The following fields will be considered in order to determine the value: `entity.customized_name`, `entity.conditional_name`, `entity.detected_name`. | `easyTravel` |
| `entity.type` | string | (resource) (stable) The entity type. | `host`; `service` |
| `icon` | string | (stable) An icon property. | |
| `id` | string | (stable) The entity ID. Tags: `entity-id` | |
| `lifetime` | timeframe | (stable) A complex record that contains two number fields start and end representing the timestamps of the entity being seen for the first time and for the last time. DQL datatype Duration. | |
| `tags` | string[] | (experimental) A string array containing all string representations of tags that are assigned to the entity. This includes manual tags and auto tags. The string represention contains Context, Key and Value. | `['[context]key:value', 'key:value', 'value']` |

## Application

Entity of a RUM web application.

### Application fields

| Attribute | Type | Description | Examples |
| --- | --- | --- | --- |
| `applicationType` | string | (stable) The type of the RUM web application. | `AUTO_INJECTED` |
| `calls` | record | (stable) Relationship field that contains all `calls`-relationships as nested fields.Opposite direction: `called_by`**Relationships:**`string[] dt.entity.service` | |
| `customIconPath` | string | (stable) A custom icon property. | |
| `entity.name` | string | (resource) (stable) All entities have an entity.name field. The following fields will be considered in order to determine the value: `entity.customized_name`, `entity.conditional_name`, `entity.detected_name`. | `easyTravel` |
| `entity.type` | string | (resource) (stable) The entity type. | `host`; `service` |
| `id` | string | (stable) The entity ID. Tags: `entity-id` | |
| `lifetime` | timeframe | (stable) A complex record that contains two number fields start and end representing the timestamps of the entity being seen for the first time and for the last time. DQL datatype Duration. | |
| `managementZones` | array | (stable) Managment zones this entity belongs to. | `Cloud: Google` |
| `monitored_by` | record | (stable) Relationship field that contains all `monitored_by`-relationships as nested fields.Opposite direction: `monitors`**Relationships:**`string[] dt.entity.external_synthetic_test``string[] dt.entity.http_check``string[] dt.entity.synthetic_test` | |
| `tags` | string[] | (experimental) A string array containing all string representations of tags that are assigned to the entity. This includes manual tags and auto tags. The string represention contains Context, Key and Value. | `['[context]key:value', 'key:value', 'value']` |

## Application method

Discontinued entity type for RUM web user actions. Only used by Dynatrace classic's problem analysis and root cause detection.

### Application method fields

| Attribute | Type | Description | Examples |
| --- | --- | --- | --- |
| `belongs_to` | record | (stable) Relationship field that contains all `belongs_to`-relationships as nested fields.Opposite direction: `contains`**Relationships:**`string dt.entity.application``string dt.entity.application_method_group` | |
| `customIconPath` | string | (stable) A custom icon property. | |
| `entity.name` | string | (resource) (stable) All entities have an entity.name field. The following fields will be considered in order to determine the value: `entity.customized_name`, `entity.conditional_name`, `entity.detected_name`. | `easyTravel` |
| `entity.type` | string | (resource) (stable) The entity type. | `host`; `service` |
| `id` | string | (stable) The entity ID. Tags: `entity-id` | |
| `lifetime` | timeframe | (stable) A complex record that contains two number fields start and end representing the timestamps of the entity being seen for the first time and for the last time. DQL datatype Duration. | |
| `tags` | string[] | (experimental) A string array containing all string representations of tags that are assigned to the entity. This includes manual tags and auto tags. The string represention contains Context, Key and Value. | `['[context]key:value', 'key:value', 'value']` |

## Application method group

Discontinued entity type for grouping application_method entities. Only used by Dynatrace classic's problem analysis and root cause detection.

### Application method group fields

| Attribute | Type | Description | Examples |
| --- | --- | --- | --- |
| `contains` | record | (stable) Relationship field that contains all `contains`-relationships as nested fields.Opposite direction: `belongs_to`**Relationships:**`string[] dt.entity.application_method` | |
| `customIconPath` | string | (stable) A custom icon property. | |
| `entity.name` | string | (resource) (stable) All entities have an entity.name field. The following fields will be considered in order to determine the value: `entity.customized_name`, `entity.conditional_name`, `entity.detected_name`. | `easyTravel` |
| `entity.type` | string | (resource) (stable) The entity type. | `host`; `service` |
| `group_of` | record | (stable) Relationship field that contains all `group_of`-relationships as nested fields.Opposite direction: `groups`**Relationships:**`string dt.entity.application` | |
| `id` | string | (stable) The entity ID. Tags: `entity-id` | |
| `lifetime` | timeframe | (stable) A complex record that contains two number fields start and end representing the timestamps of the entity being seen for the first time and for the last time. DQL datatype Duration. | |
| `tags` | string[] | (experimental) A string array containing all string representations of tags that are assigned to the entity. This includes manual tags and auto tags. The string represention contains Context, Key and Value. | `['[context]key:value', 'key:value', 'value']` |

## Azure API Management service (Classic)

### Query

Query entities in Grail.

```dql
fetch dt.entity.azure_api_management_service
| fieldsadd accessible_by, azureApiMgmtSku, azureResourceGroupName, belongs_to, called_by, calls, dnsNames, entity.detected_name, entity.name, entity.type, icon, id, ipAddress, lifetime, managementZones, runs, tags
```

### Azure API Management service fields

| Attribute | Type | Description | Examples |
| --- | --- | --- | --- |
| `accessible_by` | record | (stable) Relationship field that contains all `accessible_by`-relationships as nested fields.Opposite direction: `can_access`**Relationships:**`string[] dt.entity.azure_subscription` | |
| `azureApiMgmtSku` | string | (deprecated) Azure API management SKU | |
| `azureResourceGroupName` | string | (deprecated) Azure Resource Group name. | `my-resource-group` |
| `belongs_to` | record | (stable) Relationship field that contains all `belongs_to`-relationships as nested fields.Opposite direction: `contains`**Relationships:**`string dt.entity.azure_region` | |
| `called_by` | record | (stable) Relationship field that contains all `called_by`-relationships as nested fields.Opposite direction: `calls`**Relationships:**`string[] dt.entity.aws_application_load_balancer``string[] dt.entity.aws_lambda_function``string[] dt.entity.aws_network_load_balancer``string[] dt.entity.azure_api_management_service``string[] dt.entity.azure_application_gateway``string[] dt.entity.azure_cosmos_db``string[] dt.entity.azure_event_hub_namespace``string[] dt.entity.azure_function_app``string[] dt.entity.azure_iot_hub``string[] dt.entity.azure_load_balancer``string[] dt.entity.azure_redis_cache``string[] dt.entity.azure_service_bus_namespace``string[] dt.entity.azure_sql_server``string[] dt.entity.azure_storage_account``string[] dt.entity.custom_device``string[] dt.entity.custom_device_group``string[] dt.entity.elastic_load_balancer``string[] dt.entity.host``string[] dt.entity.process_group``string[] dt.entity.process_group_instance``string[] dt.entity.relational_database_service` | |
| `calls` | record | (stable) Relationship field that contains all `calls`-relationships as nested fields.Opposite direction: `called_by`**Relationships:**`string[] dt.entity.aws_application_load_balancer``string[] dt.entity.aws_lambda_function``string[] dt.entity.aws_network_load_balancer``string[] dt.entity.azure_api_management_service``string[] dt.entity.azure_application_gateway``string[] dt.entity.azure_cosmos_db``string[] dt.entity.azure_event_hub_namespace``string[] dt.entity.azure_function_app``string[] dt.entity.azure_iot_hub``string[] dt.entity.azure_load_balancer``string[] dt.entity.azure_redis_cache``string[] dt.entity.azure_service_bus_namespace``string[] dt.entity.azure_sql_server``string[] dt.entity.azure_storage_account``string[] dt.entity.custom_device``string[] dt.entity.custom_device_group``string[] dt.entity.elastic_load_balancer``string[] dt.entity.host``string[] dt.entity.process_group``string[] dt.entity.process_group_instance``string[] dt.entity.relational_database_service` | |
| `customIconPath` | string | (stable) A custom icon property. | |
| `dnsNames` | array | (experimental) A dnsNames property. | |
| `entity.detected_name` | string | (resource) (stable) The entity name as detected by Dynatrace or defined by the data source of the entity. Depending on the entity type this can involve different heuristics. | `ip-10-100-200-5.eu-west-1.compute.internal` |
| `entity.name` | string | (resource) (stable) All entities have an entity.name field. The following fields will be considered in order to determine the value: `entity.customized_name`, `entity.conditional_name`, `entity.detected_name`. | `easyTravel` |
| `entity.type` | string | (resource) (stable) The entity type. | `host`; `service` |
| `icon` | string | (stable) An icon property. | |
| `id` | string | (stable) The entity ID. Tags: `entity-id` | |
| `ipAddress` | array | (stable) An array of IP addresses. | `10.150.160.2`; `10.150.160.3` |
| `lifetime` | timeframe | (stable) A complex record that contains two number fields start and end representing the timestamps of the entity being seen for the first time and for the last time. DQL datatype Duration. | |
| `managementZones` | array | (stable) Managment zones this entity belongs to. | `Cloud: Google` |
| `runs` | record | (stable) Relationship field that contains all `runs`-relationships as nested fields.Opposite direction: `runs_on`**Relationships:**`string[] dt.entity.custom_device``string[] dt.entity.queue_instance``string[] dt.entity.service``string[] dt.entity.service_instance` | |
| `tags` | string[] | (experimental) A string array containing all string representations of tags that are assigned to the entity. This includes manual tags and auto tags. The string represention contains Context, Key and Value. | `['[context]key:value', 'key:value', 'value']` |

## Azure Application Gateway (Classic)

### Query

Query entities in Grail.

```dql
fetch dt.entity.azure_application_gateway
| fieldsadd accessible_by, azureResourceGroupName, balances, belongs_to, called_by, calls, dnsNames, entity.detected_name, entity.name, entity.type, icon, id, ipAddress, lifetime, listenPorts, managementZones, runs, tags
```

### Azure Application Gateway fields

| Attribute | Type | Description | Examples |
| --- | --- | --- | --- |
| `accessible_by` | record | (stable) Relationship field that contains all `accessible_by`-relationships as nested fields.Opposite direction: `can_access`**Relationships:**`string[] dt.entity.azure_subscription` | |
| `azureResourceGroupName` | string | (deprecated) Azure Resource Group name. | `my-resource-group` |
| `balances` | record | (stable) Relationship field that contains all `balances`-relationships as nested fields.Opposite direction: `balanced_by`**Relationships:**`string[] dt.entity.azure_vm` | |
| `belongs_to` | record | (stable) Relationship field that contains all `belongs_to`-relationships as nested fields.Opposite direction: `contains`**Relationships:**`string dt.entity.azure_region` | |
| `boshName` | string | (stable) Name constructed from BOSH vcap metadata in form of name/id. | `mysql/fa96ff4c-8290-47ef-80c1-bbca9b4c699d` |
| `called_by` | record | (stable) Relationship field that contains all `called_by`-relationships as nested fields.Opposite direction: `calls`**Relationships:**`string[] dt.entity.aws_application_load_balancer``string[] dt.entity.aws_lambda_function``string[] dt.entity.aws_network_load_balancer``string[] dt.entity.azure_api_management_service``string[] dt.entity.azure_application_gateway``string[] dt.entity.azure_cosmos_db``string[] dt.entity.azure_event_hub_namespace``string[] dt.entity.azure_function_app``string[] dt.entity.azure_iot_hub``string[] dt.entity.azure_load_balancer``string[] dt.entity.azure_redis_cache``string[] dt.entity.azure_service_bus_namespace``string[] dt.entity.azure_sql_server``string[] dt.entity.azure_storage_account``string[] dt.entity.custom_device``string[] dt.entity.custom_device_group``string[] dt.entity.elastic_load_balancer``string[] dt.entity.host``string[] dt.entity.process_group``string[] dt.entity.process_group_instance``string[] dt.entity.relational_database_service` | |
| `calls` | record | (stable) Relationship field that contains all `calls`-relationships as nested fields.Opposite direction: `called_by`**Relationships:**`string[] dt.entity.aws_application_load_balancer``string[] dt.entity.aws_lambda_function``string[] dt.entity.aws_network_load_balancer``string[] dt.entity.azure_api_management_service``string[] dt.entity.azure_application_gateway``string[] dt.entity.azure_cosmos_db``string[] dt.entity.azure_event_hub_namespace``string[] dt.entity.azure_function_app``string[] dt.entity.azure_iot_hub``string[] dt.entity.azure_load_balancer``string[] dt.entity.azure_redis_cache``string[] dt.entity.azure_service_bus_namespace``string[] dt.entity.azure_sql_server``string[] dt.entity.azure_storage_account``string[] dt.entity.custom_device``string[] dt.entity.custom_device_group``string[] dt.entity.elastic_load_balancer``string[] dt.entity.host``string[] dt.entity.process_group``string[] dt.entity.process_group_instance``string[] dt.entity.relational_database_service` | |
| `customIconPath` | string | (stable) A custom icon property. | |
| `dnsNames` | array | (experimental) A dnsNames property. | |
| `entity.detected_name` | string | (resource) (stable) The entity name as detected by Dynatrace or defined by the data source of the entity. Depending on the entity type this can involve different heuristics. | `ip-10-100-200-5.eu-west-1.compute.internal` |
| `entity.name` | string | (resource) (stable) All entities have an entity.name field. The following fields will be considered in order to determine the value: `entity.customized_name`, `entity.conditional_name`, `entity.detected_name`. | `easyTravel` |
| `entity.type` | string | (resource) (stable) The entity type. | `host`; `service` |
| `icon` | string | (stable) An icon property. | |
| `id` | string | (stable) The entity ID. Tags: `entity-id` | |
| `ipAddress` | array | (stable) An array of IP addresses. | `10.150.160.2`; `10.150.160.3` |
| `lifetime` | timeframe | (stable) A complex record that contains two number fields start and end representing the timestamps of the entity being seen for the first time and for the last time. DQL datatype Duration. | |
| `listenPorts` | array | (stable) An array of open listen ports. | `50000`; `50001`; `50002`; `50003` |
| `managementZones` | array | (stable) Managment zones this entity belongs to. | `Cloud: Google` |
| `runs` | record | (stable) Relationship field that contains all `runs`-relationships as nested fields.Opposite direction: `runs_on`**Relationships:**`string[] dt.entity.custom_device``string[] dt.entity.queue_instance``string[] dt.entity.service``string[] dt.entity.service_instance` | |
| `tags` | string[] | (experimental) A string array containing all string representations of tags that are assigned to the entity. This includes manual tags and auto tags. The string represention contains Context, Key and Value. | `['[context]key:value', 'key:value', 'value']` |

## Azure Cosmos DB (Classic)

### Query

Query entities in Grail.

```dql
fetch dt.entity.azure_cosmos_db
| fieldsadd accessible_by, azureCosmosDbAccountType, azureResourceGroupName, belongs_to, called_by, calls, dnsNames, entity.detected_name, entity.name, entity.type, icon, id, lifetime, managementZones, runs, tags
```

### Azure Cosmos DB fields

| Attribute | Type | Description | Examples |
| --- | --- | --- | --- |
| `accessible_by` | record | (stable) Relationship field that contains all `accessible_by`-relationships as nested fields.Opposite direction: `can_access`**Relationships:**`string[] dt.entity.azure_subscription` | |
| `azureCosmosDbAccountType` | string | (deprecated) Azure Cosmos DB account type. | `AZURE_COSMOSDB_ACCOUNT_TYPE_MONGO_DB` |
| `azureResourceGroupName` | string | (deprecated) Azure Resource Group name. | `my-resource-group` |
| `belongs_to` | record | (stable) Relationship field that contains all `belongs_to`-relationships as nested fields.Opposite direction: `contains`**Relationships:**`string dt.entity.azure_region` | |
| `boshName` | string | (stable) Name constructed from BOSH vcap metadata in form of name/id. | `mysql/fa96ff4c-8290-47ef-80c1-bbca9b4c699d` |
| `called_by` | record | (stable) Relationship field that contains all `called_by`-relationships as nested fields.Opposite direction: `calls`**Relationships:**`string[] dt.entity.aws_application_load_balancer``string[] dt.entity.aws_lambda_function``string[] dt.entity.aws_network_load_balancer``string[] dt.entity.azure_api_management_service``string[] dt.entity.azure_application_gateway``string[] dt.entity.azure_cosmos_db``string[] dt.entity.azure_event_hub_namespace``string[] dt.entity.azure_function_app``string[] dt.entity.azure_iot_hub``string[] dt.entity.azure_load_balancer``string[] dt.entity.azure_redis_cache``string[] dt.entity.azure_service_bus_namespace``string[] dt.entity.azure_sql_server``string[] dt.entity.azure_storage_account``string[] dt.entity.custom_device``string[] dt.entity.custom_device_group``string[] dt.entity.elastic_load_balancer``string[] dt.entity.host``string[] dt.entity.process_group``string[] dt.entity.process_group_instance``string[] dt.entity.relational_database_service` | |
| `calls` | record | (stable) Relationship field that contains all `calls`-relationships as nested fields.Opposite direction: `called_by`**Relationships:**`string[] dt.entity.aws_application_load_balancer``string[] dt.entity.aws_lambda_function``string[] dt.entity.aws_network_load_balancer``string[] dt.entity.azure_api_management_service``string[] dt.entity.azure_application_gateway``string[] dt.entity.azure_cosmos_db``string[] dt.entity.azure_event_hub_namespace``string[] dt.entity.azure_function_app``string[] dt.entity.azure_iot_hub``string[] dt.entity.azure_load_balancer``string[] dt.entity.azure_redis_cache``string[] dt.entity.azure_service_bus_namespace``string[] dt.entity.azure_sql_server``string[] dt.entity.azure_storage_account``string[] dt.entity.custom_device``string[] dt.entity.custom_device_group``string[] dt.entity.elastic_load_balancer``string[] dt.entity.host``string[] dt.entity.process_group``string[] dt.entity.process_group_instance``string[] dt.entity.relational_database_service` | |
| `customIconPath` | string | (stable) A custom icon property. | |
| `dnsNames` | array | (experimental) A dnsNames property. | |
| `entity.detected_name` | string | (resource) (stable) The entity name as detected by Dynatrace or defined by the data source of the entity. Depending on the entity type this can involve different heuristics. | `ip-10-100-200-5.eu-west-1.compute.internal` |
| `entity.name` | string | (resource) (stable) All entities have an entity.name field. The following fields will be considered in order to determine the value: `entity.customized_name`, `entity.conditional_name`, `entity.detected_name`. | `easyTravel` |
| `entity.type` | string | (resource) (stable) The entity type. | `host`; `service` |
| `icon` | string | (stable) An icon property. | |
| `id` | string | (stable) The entity ID. Tags: `entity-id` | |
| `lifetime` | timeframe | (stable) A complex record that contains two number fields start and end representing the timestamps of the entity being seen for the first time and for the last time. DQL datatype Duration. | |
| `managementZones` | array | (stable) Managment zones this entity belongs to. | `Cloud: Google` |
| `runs` | record | (stable) Relationship field that contains all `runs`-relationships as nested fields.Opposite direction: `runs_on`**Relationships:**`string[] dt.entity.custom_device``string[] dt.entity.queue_instance``string[] dt.entity.service``string[] dt.entity.service_instance` | |
| `tags` | string[] | (experimental) A string array containing all string representations of tags that are assigned to the entity. This includes manual tags and auto tags. The string represention contains Context, Key and Value. | `['[context]key:value', 'key:value', 'value']` |

## Azure Credentials (Classic)

### Query

Query entities in Grail.

```dql
fetch dt.entity.azure_credentials
| fieldsadd azureResourceGroupName, belongs_to, can_access, entity.detected_name, entity.name, entity.type, icon, id, lifetime, managementZones, tags
```

### Azure Credentials fields

| Attribute | Type | Description | Examples |
| --- | --- | --- | --- |
| `azureResourceGroupName` | string | (deprecated) Azure Resource Group name. | `my-resource-group` |
| `belongs_to` | record | (stable) Relationship field that contains all `belongs_to`-relationships as nested fields.Opposite direction: `contains`**Relationships:**`string[] dt.entity.azure_subscription` | |
| `boshName` | string | (stable) Name constructed from BOSH vcap metadata in form of name/id. | `mysql/fa96ff4c-8290-47ef-80c1-bbca9b4c699d` |
| `can_access` | record | (stable) Relationship field that contains all `can_access`-relationships as nested fields.Opposite direction: `accessible_by`**Relationships:**`string[] dt.entity.custom_device``string[] dt.entity.custom_device_group` | |
| `customIconPath` | string | (stable) A custom icon property. | |
| `entity.detected_name` | string | (resource) (stable) The entity name as detected by Dynatrace or defined by the data source of the entity. Depending on the entity type this can involve different heuristics. | `ip-10-100-200-5.eu-west-1.compute.internal` |
| `entity.name` | string | (resource) (stable) All entities have an entity.name field. The following fields will be considered in order to determine the value: `entity.customized_name`, `entity.conditional_name`, `entity.detected_name`. | `easyTravel` |
| `entity.type` | string | (resource) (stable) The entity type. | `host`; `service` |
| `icon` | string | (stable) An icon property. | |
| `id` | string | (stable) The entity ID. Tags: `entity-id` | |
| `lifetime` | timeframe | (stable) A complex record that contains two number fields start and end representing the timestamps of the entity being seen for the first time and for the last time. DQL datatype Duration. | |
| `managementZones` | array | (stable) Managment zones this entity belongs to. | `Cloud: Google` |
| `tags` | string[] | (experimental) A string array containing all string representations of tags that are assigned to the entity. This includes manual tags and auto tags. The string represention contains Context, Key and Value. | `['[context]key:value', 'key:value', 'value']` |

## Azure Event Hub (Classic)

### Query

Query entities in Grail.

```dql
fetch dt.entity.azure_event_hub
| fieldsadd accessible_by, azureEventHubMessageRetentionDays, azureEventHubPartitionCount, azureResourceGroupName, belongs_to, entity.detected_name, entity.name, entity.type, icon, id, lifetime, managementZones, tags
```

### Azure Event Hub fields

| Attribute | Type | Description | Examples |
| --- | --- | --- | --- |
| `accessible_by` | record | (stable) Relationship field that contains all `accessible_by`-relationships as nested fields.Opposite direction: `can_access`**Relationships:**`string[] dt.entity.azure_subscription` | |
| `azureEventHubMessageRetentionDays` | long | (deprecated) Azure Event Hub message retention days. | `1` |
| `azureEventHubPartitionCount` | long | (deprecated) Azure Event Hub partition count. | `2` |
| `azureResourceGroupName` | string | (deprecated) Azure Resource Group name. | `my-resource-group` |
| `belongs_to` | record | (stable) Relationship field that contains all `belongs_to`-relationships as nested fields.Opposite direction: `contains`**Relationships:**`string dt.entity.azure_event_hub_namespace``string dt.entity.azure_storage_account` | |
| `customIconPath` | string | (stable) A custom icon property. | |
| `entity.detected_name` | string | (resource) (stable) The entity name as detected by Dynatrace or defined by the data source of the entity. Depending on the entity type this can involve different heuristics. | `ip-10-100-200-5.eu-west-1.compute.internal` |
| `entity.name` | string | (resource) (stable) All entities have an entity.name field. The following fields will be considered in order to determine the value: `entity.customized_name`, `entity.conditional_name`, `entity.detected_name`. | `easyTravel` |
| `entity.type` | string | (resource) (stable) The entity type. | `host`; `service` |
| `icon` | string | (stable) An icon property. | |
| `id` | string | (stable) The entity ID. Tags: `entity-id` | |
| `lifetime` | timeframe | (stable) A complex record that contains two number fields start and end representing the timestamps of the entity being seen for the first time and for the last time. DQL datatype Duration. | |
| `managementZones` | array | (stable) Managment zones this entity belongs to. | `Cloud: Google` |
| `tags` | string[] | (experimental) A string array containing all string representations of tags that are assigned to the entity. This includes manual tags and auto tags. The string represention contains Context, Key and Value. | `['[context]key:value', 'key:value', 'value']` |

## Azure Event Hub namespace (Classic)

### Query

Query entities in Grail.

```dql
fetch dt.entity.azure_event_hub_namespace
| fieldsadd accessible_by, azureEventHubNamespaceSku, azureResourceGroupName, belongs_to, called_by, calls, contains, dnsNames, entity.detected_name, entity.name, entity.type, icon, id, lifetime, managementZones, runs, tags
```

### Azure Event Hub namespace fields

| Attribute | Type | Description | Examples |
| --- | --- | --- | --- |
| `accessible_by` | record | (stable) Relationship field that contains all `accessible_by`-relationships as nested fields.Opposite direction: `can_access`**Relationships:**`string[] dt.entity.azure_subscription` | |
| `azureEventHubNamespaceSku` | string | (deprecated) Azure Event Hub Namespace SKU. | `AZURE_EVENT_HUB_NAMESPACE_SKU_BASIC` |
| `azureResourceGroupName` | string | (deprecated) Azure Resource Group name. | `my-resource-group` |
| `belongs_to` | record | (stable) Relationship field that contains all `belongs_to`-relationships as nested fields.Opposite direction: `contains`**Relationships:**`string dt.entity.azure_region` | |
| `called_by` | record | (stable) Relationship field that contains all `called_by`-relationships as nested fields.Opposite direction: `calls`**Relationships:**`string[] dt.entity.aws_application_load_balancer``string[] dt.entity.aws_lambda_function``string[] dt.entity.aws_network_load_balancer``string[] dt.entity.azure_api_management_service``string[] dt.entity.azure_application_gateway``string[] dt.entity.azure_cosmos_db``string[] dt.entity.azure_event_hub_namespace``string[] dt.entity.azure_function_app``string[] dt.entity.azure_iot_hub``string[] dt.entity.azure_load_balancer``string[] dt.entity.azure_redis_cache``string[] dt.entity.azure_service_bus_namespace``string[] dt.entity.azure_sql_server``string[] dt.entity.azure_storage_account``string[] dt.entity.custom_device``string[] dt.entity.custom_device_group``string[] dt.entity.elastic_load_balancer``string[] dt.entity.host``string[] dt.entity.process_group``string[] dt.entity.process_group_instance``string[] dt.entity.relational_database_service` | |
| `calls` | record | (stable) Relationship field that contains all `calls`-relationships as nested fields.Opposite direction: `called_by`**Relationships:**`string[] dt.entity.aws_application_load_balancer``string[] dt.entity.aws_lambda_function``string[] dt.entity.aws_network_load_balancer``string[] dt.entity.azure_api_management_service``string[] dt.entity.azure_application_gateway``string[] dt.entity.azure_cosmos_db``string[] dt.entity.azure_event_hub_namespace``string[] dt.entity.azure_function_app``string[] dt.entity.azure_iot_hub``string[] dt.entity.azure_load_balancer``string[] dt.entity.azure_redis_cache``string[] dt.entity.azure_service_bus_namespace``string[] dt.entity.azure_sql_server``string[] dt.entity.azure_storage_account``string[] dt.entity.custom_device``string[] dt.entity.custom_device_group``string[] dt.entity.elastic_load_balancer``string[] dt.entity.host``string[] dt.entity.process_group``string[] dt.entity.process_group_instance``string[] dt.entity.relational_database_service` | |
| `contains` | record | (stable) Relationship field that contains all `contains`-relationships as nested fields.Opposite direction: `belongs_to`**Relationships:**`string[] dt.entity.azure_event_hub` | |
| `customIconPath` | string | (stable) A custom icon property. | |
| `dnsNames` | array | (experimental) A dnsNames property. | |
| `entity.detected_name` | string | (resource) (stable) The entity name as detected by Dynatrace or defined by the data source of the entity. Depending on the entity type this can involve different heuristics. | `ip-10-100-200-5.eu-west-1.compute.internal` |
| `entity.name` | string | (resource) (stable) All entities have an entity.name field. The following fields will be considered in order to determine the value: `entity.customized_name`, `entity.conditional_name`, `entity.detected_name`. | `easyTravel` |
| `entity.type` | string | (resource) (stable) The entity type. | `host`; `service` |
| `icon` | string | (stable) An icon property. | |
| `id` | string | (stable) The entity ID. Tags: `entity-id` | |
| `lifetime` | timeframe | (stable) A complex record that contains two number fields start and end representing the timestamps of the entity being seen for the first time and for the last time. DQL datatype Duration. | |
| `managementZones` | array | (stable) Managment zones this entity belongs to. | `Cloud: Google` |
| `runs` | record | (stable) Relationship field that contains all `runs`-relationships as nested fields.Opposite direction: `runs_on`**Relationships:**`string[] dt.entity.custom_device``string[] dt.entity.queue_instance``string[] dt.entity.service``string[] dt.entity.service_instance` | |
| `tags` | string[] | (experimental) A string array containing all string representations of tags that are assigned to the entity. This includes manual tags and auto tags. The string represention contains Context, Key and Value. | `['[context]key:value', 'key:value', 'value']` |

## Azure Function (Classic)

### Query

Query entities in Grail.

```dql
fetch dt.entity.azure_function_app
| fieldsadd accessible_by, azureFunctionLanguage, azureResourceGroupName, azureResourceId, belongs_to, called_by, calls, dnsNames, entity.detected_name, entity.name, entity.type, icon, id, lifetime, managementZones, runs, sku, tags
```

### Azure Function fields

| Attribute | Type | Description | Examples |
| --- | --- | --- | --- |
| `accessible_by` | record | (stable) Relationship field that contains all `accessible_by`-relationships as nested fields.Opposite direction: `can_access`**Relationships:**`string[] dt.entity.azure_subscription` | |
| `azureFunctionLanguage` | string | (deprecated) Azure Function language. | `dotnet-isolated` |
| `azureResourceGroupName` | string | (deprecated) Azure Resource Group name. | `my-resource-group` |
| `azureResourceId` | string | (deprecated) Azure VM resource id. | `/subscriptions/000000000-0000-0000-0000-000000000000/resourceGroups/abc-rg/providers/Microsoft.Compute/virtualMachines/my-vm` |
| `belongs_to` | record | (stable) Relationship field that contains all `belongs_to`-relationships as nested fields.Opposite direction: `contains`**Relationships:**`string[] dt.entity.host``string[] dt.entity.process_group``string[] dt.entity.process_group_instance` | |
| `called_by` | record | (stable) Relationship field that contains all `called_by`-relationships as nested fields.Opposite direction: `calls`**Relationships:**`string[] dt.entity.aws_application_load_balancer``string[] dt.entity.aws_lambda_function``string[] dt.entity.aws_network_load_balancer``string[] dt.entity.azure_api_management_service``string[] dt.entity.azure_application_gateway``string[] dt.entity.azure_cosmos_db``string[] dt.entity.azure_event_hub_namespace``string[] dt.entity.azure_function_app``string[] dt.entity.azure_iot_hub``string[] dt.entity.azure_load_balancer``string[] dt.entity.azure_redis_cache``string[] dt.entity.azure_service_bus_namespace``string[] dt.entity.azure_sql_server``string[] dt.entity.azure_storage_account``string[] dt.entity.custom_device_group``string[] dt.entity.elastic_load_balancer``string[] dt.entity.process_group``string[] dt.entity.relational_database_service` | |
| `calls` | record | (stable) Relationship field that contains all `calls`-relationships as nested fields.Opposite direction: `called_by`**Relationships:**`string[] dt.entity.aws_application_load_balancer``string[] dt.entity.aws_lambda_function``string[] dt.entity.aws_network_load_balancer``string[] dt.entity.azure_api_management_service``string[] dt.entity.azure_application_gateway``string[] dt.entity.azure_cosmos_db``string[] dt.entity.azure_event_hub_namespace``string[] dt.entity.azure_function_app``string[] dt.entity.azure_iot_hub``string[] dt.entity.azure_load_balancer``string[] dt.entity.azure_redis_cache``string[] dt.entity.azure_service_bus_namespace``string[] dt.entity.azure_sql_server``string[] dt.entity.azure_storage_account``string[] dt.entity.custom_device_group``string[] dt.entity.elastic_load_balancer``string[] dt.entity.process_group``string[] dt.entity.relational_database_service` | |
| `customIconPath` | string | (stable) A custom icon property. | |
| `dnsNames` | array | (experimental) A dnsNames property. | |
| `entity.detected_name` | string | (resource) (stable) The entity name as detected by Dynatrace or defined by the data source of the entity. Depending on the entity type this can involve different heuristics. | `ip-10-100-200-5.eu-west-1.compute.internal` |
| `entity.name` | string | (resource) (stable) All entities have an entity.name field. The following fields will be considered in order to determine the value: `entity.customized_name`, `entity.conditional_name`, `entity.detected_name`. | `easyTravel` |
| `entity.type` | string | (resource) (stable) The entity type. | `host`; `service` |
| `icon` | string | (stable) An icon property. | |
| `id` | string | (stable) The entity ID. Tags: `entity-id` | |
| `lifetime` | timeframe | (stable) A complex record that contains two number fields start and end representing the timestamps of the entity being seen for the first time and for the last time. DQL datatype Duration. | |
| `managementZones` | array | (stable) Managment zones this entity belongs to. | `Cloud: Google` |
| `runs` | record | (stable) Relationship field that contains all `runs`-relationships as nested fields.Opposite direction: `runs_on`**Relationships:**`string[] dt.entity.service` | |
| `sku` | string | (stable) A sku property. | |
| `tags` | string[] | (experimental) A string array containing all string representations of tags that are assigned to the entity. This includes manual tags and auto tags. The string represention contains Context, Key and Value. | `['[context]key:value', 'key:value', 'value']` |

## Azure IoT Hub (Classic)

### Query

Query entities in Grail.

```dql
fetch dt.entity.azure_iot_hub
| fieldsadd accessible_by, azureIotHubBuildInEventHubEndpoint, azureIotHubCapacityProvisionedUnits, azurePricingTier, azureResourceGroupName, belongs_to, called_by, calls, dnsNames, entity.detected_name, entity.name, entity.type, icon, id, lifetime, managementZones, runs, sku, tags
```

### Azure IoT Hub fields

| Attribute | Type | Description | Examples |
| --- | --- | --- | --- |
| `accessible_by` | record | (stable) Relationship field that contains all `accessible_by`-relationships as nested fields.Opposite direction: `can_access`**Relationships:**`string[] dt.entity.azure_subscription` | |
| `azureIotHubBuildInEventHubEndpoint` | string | (deprecated) Aazure Iot Hub build in Event Hub endpoint. | `1231231231namespace.servicebus.windows.net` |
| `azureIotHubCapacityProvisionedUnits` | long | (deprecated) Azure IoT Hub capacity provisioned units. | `1` |
| `azurePricingTier` | string | (deprecated) Azure IoT Hub pricing tier. | `Free` |
| `azureResourceGroupName` | string | (deprecated) Azure Resource Group name. | `my-resource-group` |
| `belongs_to` | record | (stable) Relationship field that contains all `belongs_to`-relationships as nested fields.Opposite direction: `contains`**Relationships:**`string dt.entity.azure_region` | |
| `called_by` | record | (stable) Relationship field that contains all `called_by`-relationships as nested fields.Opposite direction: `calls`**Relationships:**`string[] dt.entity.aws_application_load_balancer``string[] dt.entity.aws_lambda_function``string[] dt.entity.aws_network_load_balancer``string[] dt.entity.azure_api_management_service``string[] dt.entity.azure_application_gateway``string[] dt.entity.azure_cosmos_db``string[] dt.entity.azure_event_hub_namespace``string[] dt.entity.azure_function_app``string[] dt.entity.azure_iot_hub``string[] dt.entity.azure_load_balancer``string[] dt.entity.azure_redis_cache``string[] dt.entity.azure_service_bus_namespace``string[] dt.entity.azure_sql_server``string[] dt.entity.azure_storage_account``string[] dt.entity.custom_device``string[] dt.entity.custom_device_group``string[] dt.entity.elastic_load_balancer``string[] dt.entity.host``string[] dt.entity.process_group``string[] dt.entity.process_group_instance``string[] dt.entity.relational_database_service` | |
| `calls` | record | (stable) Relationship field that contains all `calls`-relationships as nested fields.Opposite direction: `called_by`**Relationships:**`string[] dt.entity.aws_application_load_balancer``string[] dt.entity.aws_lambda_function``string[] dt.entity.aws_network_load_balancer``string[] dt.entity.azure_api_management_service``string[] dt.entity.azure_application_gateway``string[] dt.entity.azure_cosmos_db``string[] dt.entity.azure_event_hub_namespace``string[] dt.entity.azure_function_app``string[] dt.entity.azure_iot_hub``string[] dt.entity.azure_load_balancer``string[] dt.entity.azure_redis_cache``string[] dt.entity.azure_service_bus_namespace``string[] dt.entity.azure_sql_server``string[] dt.entity.azure_storage_account``string[] dt.entity.custom_device``string[] dt.entity.custom_device_group``string[] dt.entity.elastic_load_balancer``string[] dt.entity.host``string[] dt.entity.process_group``string[] dt.entity.process_group_instance``string[] dt.entity.relational_database_service` | |
| `customIconPath` | string | (stable) A custom icon property. | |
| `dnsNames` | array | (experimental) A dnsNames property. | |
| `entity.detected_name` | string | (resource) (stable) The entity name as detected by Dynatrace or defined by the data source of the entity. Depending on the entity type this can involve different heuristics. | `ip-10-100-200-5.eu-west-1.compute.internal` |
| `entity.name` | string | (resource) (stable) All entities have an entity.name field. The following fields will be considered in order to determine the value: `entity.customized_name`, `entity.conditional_name`, `entity.detected_name`. | `easyTravel` |
| `entity.type` | string | (resource) (stable) The entity type. | `host`; `service` |
| `icon` | string | (stable) An icon property. | |
| `id` | string | (stable) The entity ID. Tags: `entity-id` | |
| `lifetime` | timeframe | (stable) A complex record that contains two number fields start and end representing the timestamps of the entity being seen for the first time and for the last time. DQL datatype Duration. | |
| `managementZones` | array | (stable) Managment zones this entity belongs to. | `Cloud: Google` |
| `runs` | record | (stable) Relationship field that contains all `runs`-relationships as nested fields.Opposite direction: `runs_on`**Relationships:**`string[] dt.entity.custom_device``string[] dt.entity.queue_instance``string[] dt.entity.service``string[] dt.entity.service_instance` | |
| `sku` | string | (stable) A sku property. | |
| `tags` | string[] | (experimental) A string array containing all string representations of tags that are assigned to the entity. This includes manual tags and auto tags. The string represention contains Context, Key and Value. | `['[context]key:value', 'key:value', 'value']` |

## Azure Load Balancer (Classic)

### Query

Query entities in Grail.

```dql
fetch dt.entity.azure_load_balancer
| fieldsadd accessible_by, azureLoadBalancerSku, azureResourceGroupName, balances, belongs_to, called_by, calls, dnsNames, entity.detected_name, entity.name, entity.type, icon, id, ipAddress, lifetime, listenPorts, managementZones, runs, tags
```

### Azure Load Balancer fields

| Attribute | Type | Description | Examples |
| --- | --- | --- | --- |
| `accessible_by` | record | (stable) Relationship field that contains all `accessible_by`-relationships as nested fields.Opposite direction: `can_access`**Relationships:**`string[] dt.entity.azure_subscription` | |
| `azureLoadBalancerSku` | string | (deprecated) Azure Load Balancer SKU. | `AZURE_LB_STANDARD` |
| `azureResourceGroupName` | string | (deprecated) Azure Resource Group name. | `my-resource-group` |
| `balances` | record | (stable) Relationship field that contains all `balances`-relationships as nested fields.Opposite direction: `balanced_by`**Relationships:**`string[] dt.entity.azure_vm` | |
| `belongs_to` | record | (stable) Relationship field that contains all `belongs_to`-relationships as nested fields.Opposite direction: `contains`**Relationships:**`string dt.entity.azure_region` | |
| `called_by` | record | (stable) Relationship field that contains all `called_by`-relationships as nested fields.Opposite direction: `calls`**Relationships:**`string[] dt.entity.aws_application_load_balancer``string[] dt.entity.aws_lambda_function``string[] dt.entity.aws_network_load_balancer``string[] dt.entity.azure_api_management_service``string[] dt.entity.azure_application_gateway``string[] dt.entity.azure_cosmos_db``string[] dt.entity.azure_event_hub_namespace``string[] dt.entity.azure_function_app``string[] dt.entity.azure_iot_hub``string[] dt.entity.azure_load_balancer``string[] dt.entity.azure_redis_cache``string[] dt.entity.azure_service_bus_namespace``string[] dt.entity.azure_sql_server``string[] dt.entity.azure_storage_account``string[] dt.entity.custom_device``string[] dt.entity.custom_device_group``string[] dt.entity.elastic_load_balancer``string[] dt.entity.host``string[] dt.entity.process_group``string[] dt.entity.process_group_instance``string[] dt.entity.relational_database_service` | |
| `calls` | record | (stable) Relationship field that contains all `calls`-relationships as nested fields.Opposite direction: `called_by`**Relationships:**`string[] dt.entity.aws_application_load_balancer``string[] dt.entity.aws_lambda_function``string[] dt.entity.aws_network_load_balancer``string[] dt.entity.azure_api_management_service``string[] dt.entity.azure_application_gateway``string[] dt.entity.azure_cosmos_db``string[] dt.entity.azure_event_hub_namespace``string[] dt.entity.azure_function_app``string[] dt.entity.azure_iot_hub``string[] dt.entity.azure_load_balancer``string[] dt.entity.azure_redis_cache``string[] dt.entity.azure_service_bus_namespace``string[] dt.entity.azure_sql_server``string[] dt.entity.azure_storage_account``string[] dt.entity.custom_device``string[] dt.entity.custom_device_group``string[] dt.entity.elastic_load_balancer``string[] dt.entity.host``string[] dt.entity.process_group``string[] dt.entity.process_group_instance``string[] dt.entity.relational_database_service` | |
| `customIconPath` | string | (stable) A custom icon property. | |
| `dnsNames` | array | (experimental) A dnsNames property. | |
| `entity.detected_name` | string | (resource) (stable) The entity name as detected by Dynatrace or defined by the data source of the entity. Depending on the entity type this can involve different heuristics. | `ip-10-100-200-5.eu-west-1.compute.internal` |
| `entity.name` | string | (resource) (stable) All entities have an entity.name field. The following fields will be considered in order to determine the value: `entity.customized_name`, `entity.conditional_name`, `entity.detected_name`. | `easyTravel` |
| `entity.type` | string | (resource) (stable) The entity type. | `host`; `service` |
| `icon` | string | (stable) An icon property. | |
| `id` | string | (stable) The entity ID. Tags: `entity-id` | |
| `ipAddress` | array | (stable) An array of IP addresses. | `10.150.160.2`; `10.150.160.3` |
| `lifetime` | timeframe | (stable) A complex record that contains two number fields start and end representing the timestamps of the entity being seen for the first time and for the last time. DQL datatype Duration. | |
| `listenPorts` | array | (stable) An array of open listen ports. | `50000`; `50001`; `50002`; `50003` |
| `managementZones` | array | (stable) Managment zones this entity belongs to. | `Cloud: Google` |
| `runs` | record | (stable) Relationship field that contains all `runs`-relationships as nested fields.Opposite direction: `runs_on`**Relationships:**`string[] dt.entity.custom_device``string[] dt.entity.queue_instance``string[] dt.entity.service``string[] dt.entity.service_instance` | |
| `tags` | string[] | (experimental) A string array containing all string representations of tags that are assigned to the entity. This includes manual tags and auto tags. The string represention contains Context, Key and Value. | `['[context]key:value', 'key:value', 'value']` |

## Azure Management Group (Classic)

### Query

Query entities in Grail.

```dql
fetch dt.entity.azure_mgmt_group
| fieldsadd azureManagementGroupUuid, azureResourceGroupName, belongs_to, contains, entity.detected_name, entity.name, entity.type, icon, id, lifetime, managementZones, tags
```

### Azure Management Group fields

| Attribute | Type | Description | Examples |
| --- | --- | --- | --- |
| `azureManagementGroupUuid` | string | (deprecated) Azure Management Group UUID. | |
| `azureResourceGroupName` | string | (deprecated) Azure Resource Group name. | `my-resource-group` |
| `belongs_to` | record | (stable) Relationship field that contains all `belongs_to`-relationships as nested fields.Opposite direction: `contains`**Relationships:**`string dt.entity.azure_tenant` | |
| `contains` | record | (stable) Relationship field that contains all `contains`-relationships as nested fields.Opposite direction: `belongs_to`**Relationships:**`string[] dt.entity.azure_subscription` | |
| `customIconPath` | string | (stable) A custom icon property. | |
| `entity.detected_name` | string | (resource) (stable) The entity name as detected by Dynatrace or defined by the data source of the entity. Depending on the entity type this can involve different heuristics. | `ip-10-100-200-5.eu-west-1.compute.internal` |
| `entity.name` | string | (resource) (stable) All entities have an entity.name field. The following fields will be considered in order to determine the value: `entity.customized_name`, `entity.conditional_name`, `entity.detected_name`. | `easyTravel` |
| `entity.type` | string | (resource) (stable) The entity type. | `host`; `service` |
| `icon` | string | (stable) An icon property. | |
| `id` | string | (stable) The entity ID. Tags: `entity-id` | |
| `lifetime` | timeframe | (stable) A complex record that contains two number fields start and end representing the timestamps of the entity being seen for the first time and for the last time. DQL datatype Duration. | |
| `managementZones` | array | (stable) Managment zones this entity belongs to. | `Cloud: Google` |
| `tags` | string[] | (experimental) A string array containing all string representations of tags that are assigned to the entity. This includes manual tags and auto tags. The string represention contains Context, Key and Value. | `['[context]key:value', 'key:value', 'value']` |

## Azure Redis Cache (Classic)

### Query

Query entities in Grail.

```dql
fetch dt.entity.azure_redis_cache
| fieldsadd accessible_by, azureResourceGroupName, belongs_to, called_by, calls, dnsNames, entity.detected_name, entity.name, entity.type, icon, id, lifetime, listenPorts, managementZones, runs, tags
```

### Azure Redis Cache fields

| Attribute | Type | Description | Examples |
| --- | --- | --- | --- |
| `accessible_by` | record | (stable) Relationship field that contains all `accessible_by`-relationships as nested fields.Opposite direction: `can_access`**Relationships:**`string[] dt.entity.azure_subscription` | |
| `azureResourceGroupName` | string | (deprecated) Azure Resource Group name. | `my-resource-group` |
| `belongs_to` | record | (stable) Relationship field that contains all `belongs_to`-relationships as nested fields.Opposite direction: `contains`**Relationships:**`string dt.entity.azure_region` | |
| `boshName` | string | (stable) Name constructed from BOSH vcap metadata in form of name/id. | `mysql/fa96ff4c-8290-47ef-80c1-bbca9b4c699d` |
| `called_by` | record | (stable) Relationship field that contains all `called_by`-relationships as nested fields.Opposite direction: `calls`**Relationships:**`string[] dt.entity.aws_application_load_balancer``string[] dt.entity.aws_lambda_function``string[] dt.entity.aws_network_load_balancer``string[] dt.entity.azure_api_management_service``string[] dt.entity.azure_application_gateway``string[] dt.entity.azure_cosmos_db``string[] dt.entity.azure_event_hub_namespace``string[] dt.entity.azure_function_app``string[] dt.entity.azure_iot_hub``string[] dt.entity.azure_load_balancer``string[] dt.entity.azure_redis_cache``string[] dt.entity.azure_service_bus_namespace``string[] dt.entity.azure_sql_server``string[] dt.entity.azure_storage_account``string[] dt.entity.custom_device``string[] dt.entity.custom_device_group``string[] dt.entity.elastic_load_balancer``string[] dt.entity.host``string[] dt.entity.process_group``string[] dt.entity.process_group_instance``string[] dt.entity.relational_database_service` | |
| `calls` | record | (stable) Relationship field that contains all `calls`-relationships as nested fields.Opposite direction: `called_by`**Relationships:**`string[] dt.entity.aws_application_load_balancer``string[] dt.entity.aws_lambda_function``string[] dt.entity.aws_network_load_balancer``string[] dt.entity.azure_api_management_service``string[] dt.entity.azure_application_gateway``string[] dt.entity.azure_cosmos_db``string[] dt.entity.azure_event_hub_namespace``string[] dt.entity.azure_function_app``string[] dt.entity.azure_iot_hub``string[] dt.entity.azure_load_balancer``string[] dt.entity.azure_redis_cache``string[] dt.entity.azure_service_bus_namespace``string[] dt.entity.azure_sql_server``string[] dt.entity.azure_storage_account``string[] dt.entity.custom_device``string[] dt.entity.custom_device_group``string[] dt.entity.elastic_load_balancer``string[] dt.entity.host``string[] dt.entity.process_group``string[] dt.entity.process_group_instance``string[] dt.entity.relational_database_service` | |
| `customIconPath` | string | (stable) A custom icon property. | |
| `dnsNames` | array | (experimental) A dnsNames property. | |
| `entity.detected_name` | string | (resource) (stable) The entity name as detected by Dynatrace or defined by the data source of the entity. Depending on the entity type this can involve different heuristics. | `ip-10-100-200-5.eu-west-1.compute.internal` |
| `entity.name` | string | (resource) (stable) All entities have an entity.name field. The following fields will be considered in order to determine the value: `entity.customized_name`, `entity.conditional_name`, `entity.detected_name`. | `easyTravel` |
| `entity.type` | string | (resource) (stable) The entity type. | `host`; `service` |
| `icon` | string | (stable) An icon property. | |
| `id` | string | (stable) The entity ID. Tags: `entity-id` | |
| `lifetime` | timeframe | (stable) A complex record that contains two number fields start and end representing the timestamps of the entity being seen for the first time and for the last time. DQL datatype Duration. | |
| `listenPorts` | array | (stable) An array of open listen ports. | `50000`; `50001`; `50002`; `50003` |
| `managementZones` | array | (stable) Managment zones this entity belongs to. | `Cloud: Google` |
| `runs` | record | (stable) Relationship field that contains all `runs`-relationships as nested fields.Opposite direction: `runs_on`**Relationships:**`string[] dt.entity.custom_device``string[] dt.entity.queue_instance``string[] dt.entity.service``string[] dt.entity.service_instance` | |
| `tags` | string[] | (experimental) A string array containing all string representations of tags that are assigned to the entity. This includes manual tags and auto tags. The string represention contains Context, Key and Value. | `['[context]key:value', 'key:value', 'value']` |

## Azure Region (Classic)

### Query

Query entities in Grail.

```dql
fetch dt.entity.azure_region
| fieldsadd accessible_by, contains, entity.detected_name, entity.name, entity.type, icon, id, lifetime, tags
```

### Azure Region fields

| Attribute | Type | Description | Examples |
| --- | --- | --- | --- |
| `accessible_by` | record | (stable) Relationship field that contains all `accessible_by`-relationships as nested fields.Opposite direction: `can_access`**Relationships:**`string[] dt.entity.azure_subscription` | |
| `contains` | record | (stable) Relationship field that contains all `contains`-relationships as nested fields.Opposite direction: `belongs_to`**Relationships:**`string[] dt.entity.azure_api_management_service``string[] dt.entity.azure_application_gateway``string[] dt.entity.azure_cosmos_db``string[] dt.entity.azure_event_hub_namespace``string[] dt.entity.azure_iot_hub``string[] dt.entity.azure_load_balancer``string[] dt.entity.azure_redis_cache``string[] dt.entity.azure_service_bus_namespace``string[] dt.entity.azure_sql_server``string[] dt.entity.azure_storage_account``string[] dt.entity.azure_vm``string[] dt.entity.custom_device``string[] dt.entity.host` | |
| `customIconPath` | string | (stable) A custom icon property. | |
| `entity.detected_name` | string | (resource) (stable) The entity name as detected by Dynatrace or defined by the data source of the entity. Depending on the entity type this can involve different heuristics. | `ip-10-100-200-5.eu-west-1.compute.internal` |
| `entity.name` | string | (resource) (stable) All entities have an entity.name field. The following fields will be considered in order to determine the value: `entity.customized_name`, `entity.conditional_name`, `entity.detected_name`. | `easyTravel` |
| `entity.type` | string | (resource) (stable) The entity type. | `host`; `service` |
| `icon` | string | (stable) An icon property. | |
| `id` | string | (stable) The entity ID. Tags: `entity-id` | |
| `lifetime` | timeframe | (stable) A complex record that contains two number fields start and end representing the timestamps of the entity being seen for the first time and for the last time. DQL datatype Duration. | |
| `tags` | string[] | (experimental) A string array containing all string representations of tags that are assigned to the entity. This includes manual tags and auto tags. The string represention contains Context, Key and Value. | `['[context]key:value', 'key:value', 'value']` |

## Azure SQL Database (Classic)

### Query

Query entities in Grail.

```dql
fetch dt.entity.azure_sql_database
| fieldsadd accessible_by, azureResourceGroupName, azureSqlDbId, azureSqlDbMaxSizeBytes, azureSqlDbSecondaryRegion, belongs_to, entity.detected_name, entity.name, entity.type, icon, id, lifetime, managementZones, tags
```

### Azure SQL Database fields

| Attribute | Type | Description | Examples |
| --- | --- | --- | --- |
| `accessible_by` | record | (stable) Relationship field that contains all `accessible_by`-relationships as nested fields.Opposite direction: `can_access`**Relationships:**`string[] dt.entity.azure_subscription` | |
| `azureResourceGroupName` | string | (deprecated) Azure Resource Group name. | `my-resource-group` |
| `azureSqlDbId` | string | (deprecated) Azure SQL DB ID. | `00000000-0000-0000-0000-000000000000` |
| `azureSqlDbMaxSizeBytes` | long | (deprecated) Azure SQL DB max size bytes. | `42` |
| `azureSqlDbSecondaryRegion` | string | (deprecated) Azure SQL DB secondary region. | |
| `belongs_to` | record | (stable) Relationship field that contains all `belongs_to`-relationships as nested fields.Opposite direction: `contains`**Relationships:**`string dt.entity.azure_sql_elastic_pool``string dt.entity.azure_sql_server` | |
| `customIconPath` | string | (stable) A custom icon property. | |
| `entity.detected_name` | string | (resource) (stable) The entity name as detected by Dynatrace or defined by the data source of the entity. Depending on the entity type this can involve different heuristics. | `ip-10-100-200-5.eu-west-1.compute.internal` |
| `entity.name` | string | (resource) (stable) All entities have an entity.name field. The following fields will be considered in order to determine the value: `entity.customized_name`, `entity.conditional_name`, `entity.detected_name`. | `easyTravel` |
| `entity.type` | string | (resource) (stable) The entity type. | `host`; `service` |
| `icon` | string | (stable) An icon property. | |
| `id` | string | (stable) The entity ID. Tags: `entity-id` | |
| `lifetime` | timeframe | (stable) A complex record that contains two number fields start and end representing the timestamps of the entity being seen for the first time and for the last time. DQL datatype Duration. | |
| `managementZones` | array | (stable) Managment zones this entity belongs to. | `Cloud: Google` |
| `tags` | string[] | (experimental) A string array containing all string representations of tags that are assigned to the entity. This includes manual tags and auto tags. The string represention contains Context, Key and Value. | `['[context]key:value', 'key:value', 'value']` |

## Azure SQL Elastic Pool (Classic)

### Query

Query entities in Grail.

```dql
fetch dt.entity.azure_sql_elastic_pool
| fieldsadd accessible_by, azureResourceGroupName, azureSqlElasticPoolDatabaseMaxCapacity, azureSqlElasticPoolDatabaseMinCapacity, azureSqlElasticPoolDtu, azureSqlElasticPoolStorageLimitMb, azureSqlElasticPoolTier, contains, entity.detected_name, entity.name, entity.type, icon, id, lifetime, managementZones, tags
```

### Azure SQL Elastic Pool fields

| Attribute | Type | Description | Examples |
| --- | --- | --- | --- |
| `accessible_by` | record | (stable) Relationship field that contains all `accessible_by`-relationships as nested fields.Opposite direction: `can_access`**Relationships:**`string[] dt.entity.azure_subscription` | |
| `azureResourceGroupName` | string | (deprecated) Azure Resource Group name. | `my-resource-group` |
| `azureSqlElasticPoolDatabaseMaxCapacity` | double | (deprecated) Azure SQL Elastic Pool database max capacity. | `2.0` |
| `azureSqlElasticPoolDatabaseMinCapacity` | double | (deprecated) Azure SQL ElasticPool database min capacity. | `0.0` |
| `azureSqlElasticPoolDtu` | long | (deprecated) Azure SQL Elastic Pool DTU. | `2` |
| `azureSqlElasticPoolStorageLimitMb` | long | (deprecated) Azure SQL Elastic Pool storage limit Mb. | `1073741824` |
| `azureSqlElasticPoolTier` | string | (deprecated) Azure SQL Elastic Pool tier. | `GeneralPurpose` |
| `contains` | record | (stable) Relationship field that contains all `contains`-relationships as nested fields.Opposite direction: `belongs_to`**Relationships:**`string[] dt.entity.azure_sql_database``string dt.entity.azure_sql_server` | |
| `customIconPath` | string | (stable) A custom icon property. | |
| `entity.detected_name` | string | (resource) (stable) The entity name as detected by Dynatrace or defined by the data source of the entity. Depending on the entity type this can involve different heuristics. | `ip-10-100-200-5.eu-west-1.compute.internal` |
| `entity.name` | string | (resource) (stable) All entities have an entity.name field. The following fields will be considered in order to determine the value: `entity.customized_name`, `entity.conditional_name`, `entity.detected_name`. | `easyTravel` |
| `entity.type` | string | (resource) (stable) The entity type. | `host`; `service` |
| `icon` | string | (stable) An icon property. | |
| `id` | string | (stable) The entity ID. Tags: `entity-id` | |
| `lifetime` | timeframe | (stable) A complex record that contains two number fields start and end representing the timestamps of the entity being seen for the first time and for the last time. DQL datatype Duration. | |
| `managementZones` | array | (stable) Managment zones this entity belongs to. | `Cloud: Google` |
| `tags` | string[] | (experimental) A string array containing all string representations of tags that are assigned to the entity. This includes manual tags and auto tags. The string represention contains Context, Key and Value. | `['[context]key:value', 'key:value', 'value']` |

## Azure SQL Server (Classic)

### Query

Query entities in Grail.

```dql
fetch dt.entity.azure_sql_server
| fieldsadd accessible_by, azureResourceGroupName, belongs_to, called_by, calls, contains, dnsNames, entity.detected_name, entity.name, entity.type, icon, id, lifetime, managementZones, runs, softwareTechnologies, tags
```

### Azure SQL Server fields

| Attribute | Type | Description | Examples |
| --- | --- | --- | --- |
| `accessible_by` | record | (stable) Relationship field that contains all `accessible_by`-relationships as nested fields.Opposite direction: `can_access`**Relationships:**`string[] dt.entity.azure_subscription` | |
| `azureResourceGroupName` | string | (deprecated) Azure Resource Group name. | `my-resource-group` |
| `belongs_to` | record | (stable) Relationship field that contains all `belongs_to`-relationships as nested fields.Opposite direction: `contains`**Relationships:**`string dt.entity.azure_region``string[] dt.entity.azure_sql_elastic_pool` | |
| `called_by` | record | (stable) Relationship field that contains all `called_by`-relationships as nested fields.Opposite direction: `calls`**Relationships:**`string[] dt.entity.aws_application_load_balancer``string[] dt.entity.aws_lambda_function``string[] dt.entity.aws_network_load_balancer``string[] dt.entity.azure_api_management_service``string[] dt.entity.azure_application_gateway``string[] dt.entity.azure_cosmos_db``string[] dt.entity.azure_event_hub_namespace``string[] dt.entity.azure_function_app``string[] dt.entity.azure_iot_hub``string[] dt.entity.azure_load_balancer``string[] dt.entity.azure_redis_cache``string[] dt.entity.azure_service_bus_namespace``string[] dt.entity.azure_sql_server``string[] dt.entity.azure_storage_account``string[] dt.entity.custom_device``string[] dt.entity.custom_device_group``string[] dt.entity.elastic_load_balancer``string[] dt.entity.host``string[] dt.entity.process_group``string[] dt.entity.process_group_instance``string[] dt.entity.relational_database_service` | |
| `calls` | record | (stable) Relationship field that contains all `calls`-relationships as nested fields.Opposite direction: `called_by`**Relationships:**`string[] dt.entity.aws_application_load_balancer``string[] dt.entity.aws_lambda_function``string[] dt.entity.aws_network_load_balancer``string[] dt.entity.azure_api_management_service``string[] dt.entity.azure_application_gateway``string[] dt.entity.azure_cosmos_db``string[] dt.entity.azure_event_hub_namespace``string[] dt.entity.azure_function_app``string[] dt.entity.azure_iot_hub``string[] dt.entity.azure_load_balancer``string[] dt.entity.azure_redis_cache``string[] dt.entity.azure_service_bus_namespace``string[] dt.entity.azure_sql_server``string[] dt.entity.azure_storage_account``string[] dt.entity.custom_device``string[] dt.entity.custom_device_group``string[] dt.entity.elastic_load_balancer``string[] dt.entity.host``string[] dt.entity.process_group``string[] dt.entity.process_group_instance``string[] dt.entity.relational_database_service` | |
| `contains` | record | (stable) Relationship field that contains all `contains`-relationships as nested fields.Opposite direction: `belongs_to`**Relationships:**`string[] dt.entity.azure_sql_database` | |
| `customIconPath` | string | (stable) A custom icon property. | |
| `dnsNames` | array | (experimental) A dnsNames property. | |
| `entity.detected_name` | string | (resource) (stable) The entity name as detected by Dynatrace or defined by the data source of the entity. Depending on the entity type this can involve different heuristics. | `ip-10-100-200-5.eu-west-1.compute.internal` |
| `entity.name` | string | (resource) (stable) All entities have an entity.name field. The following fields will be considered in order to determine the value: `entity.customized_name`, `entity.conditional_name`, `entity.detected_name`. | `easyTravel` |
| `entity.type` | string | (resource) (stable) The entity type. | `host`; `service` |
| `icon` | string | (stable) An icon property. | |
| `id` | string | (stable) The entity ID. Tags: `entity-id` | |
| `lifetime` | timeframe | (stable) A complex record that contains two number fields start and end representing the timestamps of the entity being seen for the first time and for the last time. DQL datatype Duration. | |
| `managementZones` | array | (stable) Managment zones this entity belongs to. | `Cloud: Google` |
| `runs` | record | (stable) Relationship field that contains all `runs`-relationships as nested fields.Opposite direction: `runs_on`**Relationships:**`string[] dt.entity.custom_device``string[] dt.entity.queue_instance``string[] dt.entity.service``string[] dt.entity.service_instance` | |
| `softwareTechnologies` | array | (stable) A collection of software technologies relevant for given entity. It can describe role of given entity, but also includes supplementary technologies used, such as known third party libraries. Each technology is a triplet of type, edition and version. | `type:DOTNET,edition:.NET Framework,version:4.8.9139.0`; `type:KUBERNETES,edition:worker,version:null` |
| `tags` | string[] | (experimental) A string array containing all string representations of tags that are assigned to the entity. This includes manual tags and auto tags. The string represention contains Context, Key and Value. | `['[context]key:value', 'key:value', 'value']` |

## Azure Service Bus namespace (Classic)

### Query

Query entities in Grail.

```dql
fetch dt.entity.azure_service_bus_namespace
| fieldsadd accessible_by, azureResourceGroupName, belongs_to, called_by, calls, contains, dnsNames, entity.detected_name, entity.name, entity.type, icon, id, lifetime, managementZones, runs, tags
```

### Azure Service Bus namespace fields

| Attribute | Type | Description | Examples |
| --- | --- | --- | --- |
| `accessible_by` | record | (stable) Relationship field that contains all `accessible_by`-relationships as nested fields.Opposite direction: `can_access`**Relationships:**`string[] dt.entity.azure_subscription` | |
| `azureResourceGroupName` | string | (deprecated) Azure Resource Group name. | `my-resource-group` |
| `belongs_to` | record | (stable) Relationship field that contains all `belongs_to`-relationships as nested fields.Opposite direction: `contains`**Relationships:**`string dt.entity.azure_region` | |
| `called_by` | record | (stable) Relationship field that contains all `called_by`-relationships as nested fields.Opposite direction: `calls`**Relationships:**`string[] dt.entity.aws_application_load_balancer``string[] dt.entity.aws_lambda_function``string[] dt.entity.aws_network_load_balancer``string[] dt.entity.azure_api_management_service``string[] dt.entity.azure_application_gateway``string[] dt.entity.azure_cosmos_db``string[] dt.entity.azure_event_hub_namespace``string[] dt.entity.azure_function_app``string[] dt.entity.azure_iot_hub``string[] dt.entity.azure_load_balancer``string[] dt.entity.azure_redis_cache``string[] dt.entity.azure_service_bus_namespace``string[] dt.entity.azure_sql_server``string[] dt.entity.azure_storage_account``string[] dt.entity.custom_device``string[] dt.entity.custom_device_group``string[] dt.entity.elastic_load_balancer``string[] dt.entity.host``string[] dt.entity.process_group``string[] dt.entity.process_group_instance``string[] dt.entity.relational_database_service` | |
| `calls` | record | (stable) Relationship field that contains all `calls`-relationships as nested fields.Opposite direction: `called_by`**Relationships:**`string[] dt.entity.aws_application_load_balancer``string[] dt.entity.aws_lambda_function``string[] dt.entity.aws_network_load_balancer``string[] dt.entity.azure_api_management_service``string[] dt.entity.azure_application_gateway``string[] dt.entity.azure_cosmos_db``string[] dt.entity.azure_event_hub_namespace``string[] dt.entity.azure_function_app``string[] dt.entity.azure_iot_hub``string[] dt.entity.azure_load_balancer``string[] dt.entity.azure_redis_cache``string[] dt.entity.azure_service_bus_namespace``string[] dt.entity.azure_sql_server``string[] dt.entity.azure_storage_account``string[] dt.entity.custom_device``string[] dt.entity.custom_device_group``string[] dt.entity.elastic_load_balancer``string[] dt.entity.host``string[] dt.entity.process_group``string[] dt.entity.process_group_instance``string[] dt.entity.relational_database_service` | |
| `contains` | record | (stable) Relationship field that contains all `contains`-relationships as nested fields.Opposite direction: `belongs_to`**Relationships:**`string[] dt.entity.azure_service_bus_queue``string[] dt.entity.azure_service_bus_topic` | |
| `customIconPath` | string | (stable) A custom icon property. | |
| `dnsNames` | array | (experimental) A dnsNames property. | |
| `entity.detected_name` | string | (resource) (stable) The entity name as detected by Dynatrace or defined by the data source of the entity. Depending on the entity type this can involve different heuristics. | `ip-10-100-200-5.eu-west-1.compute.internal` |
| `entity.name` | string | (resource) (stable) All entities have an entity.name field. The following fields will be considered in order to determine the value: `entity.customized_name`, `entity.conditional_name`, `entity.detected_name`. | `easyTravel` |
| `entity.type` | string | (resource) (stable) The entity type. | `host`; `service` |
| `icon` | string | (stable) An icon property. | |
| `id` | string | (stable) The entity ID. Tags: `entity-id` | |
| `lifetime` | timeframe | (stable) A complex record that contains two number fields start and end representing the timestamps of the entity being seen for the first time and for the last time. DQL datatype Duration. | |
| `managementZones` | array | (stable) Managment zones this entity belongs to. | `Cloud: Google` |
| `runs` | record | (stable) Relationship field that contains all `runs`-relationships as nested fields.Opposite direction: `runs_on`**Relationships:**`string[] dt.entity.custom_device``string[] dt.entity.queue_instance``string[] dt.entity.service``string[] dt.entity.service_instance` | |
| `tags` | string[] | (experimental) A string array containing all string representations of tags that are assigned to the entity. This includes manual tags and auto tags. The string represention contains Context, Key and Value. | `['[context]key:value', 'key:value', 'value']` |

## Azure Service Bus queue (Classic)

### Query

Query entities in Grail.

```dql
fetch dt.entity.azure_service_bus_queue
| fieldsadd accessible_by, azureResourceGroupName, azureServiceBusLastAccessTimestamp, azureServiceBusMaxSizeMb, belongs_to, entity.detected_name, entity.name, entity.type, icon, id, lifetime, managementZones, tags
```

### Azure Service Bus queue fields

| Attribute | Type | Description | Examples |
| --- | --- | --- | --- |
| `accessible_by` | record | (stable) Relationship field that contains all `accessible_by`-relationships as nested fields.Opposite direction: `can_access`**Relationships:**`string[] dt.entity.azure_subscription` | |
| `azureResourceGroupName` | string | (deprecated) Azure Resource Group name. | `my-resource-group` |
| `azureServiceBusLastAccessTimestamp` | timestamp | (deprecated) Azure Service Bus queue last access timestamp. | `-62135596800000` |
| `azureServiceBusMaxSizeMb` | long | (deprecated) Azure Service Bus queue max size Mb. | `1024` |
| `belongs_to` | record | (stable) Relationship field that contains all `belongs_to`-relationships as nested fields.Opposite direction: `contains`**Relationships:**`string dt.entity.azure_service_bus_namespace` | |
| `customIconPath` | string | (stable) A custom icon property. | |
| `entity.detected_name` | string | (resource) (stable) The entity name as detected by Dynatrace or defined by the data source of the entity. Depending on the entity type this can involve different heuristics. | `ip-10-100-200-5.eu-west-1.compute.internal` |
| `entity.name` | string | (resource) (stable) All entities have an entity.name field. The following fields will be considered in order to determine the value: `entity.customized_name`, `entity.conditional_name`, `entity.detected_name`. | `easyTravel` |
| `entity.type` | string | (resource) (stable) The entity type. | `host`; `service` |
| `icon` | string | (stable) An icon property. | |
| `id` | string | (stable) The entity ID. Tags: `entity-id` | |
| `lifetime` | timeframe | (stable) A complex record that contains two number fields start and end representing the timestamps of the entity being seen for the first time and for the last time. DQL datatype Duration. | |
| `managementZones` | array | (stable) Managment zones this entity belongs to. | `Cloud: Google` |
| `tags` | string[] | (experimental) A string array containing all string representations of tags that are assigned to the entity. This includes manual tags and auto tags. The string represention contains Context, Key and Value. | `['[context]key:value', 'key:value', 'value']` |

## Azure Service Bus topic (Classic)

### Query

Query entities in Grail.

```dql
fetch dt.entity.azure_service_bus_topic
| fieldsadd accessible_by, azureResourceGroupName, azureServiceBusLastAccessTimestamp, azureServiceBusMaxSizeMb, azureServiceBusTopicSubscriptionCount, belongs_to, entity.detected_name, entity.name, entity.type, icon, id, lifetime, managementZones, tags
```

### Azure Service Bus topic fields

| Attribute | Type | Description | Examples |
| --- | --- | --- | --- |
| `accessible_by` | record | (stable) Relationship field that contains all `accessible_by`-relationships as nested fields.Opposite direction: `can_access`**Relationships:**`string[] dt.entity.azure_subscription` | |
| `azureResourceGroupName` | string | (deprecated) Azure Resource Group name. | `my-resource-group` |
| `azureServiceBusLastAccessTimestamp` | timestamp | (deprecated) Azure Service Bus queue last access timestamp. | `-62135596800000` |
| `azureServiceBusMaxSizeMb` | long | (deprecated) Azure Service Bus queue max size Mb. | `1024` |
| `azureServiceBusTopicSubscriptionCount` | long | (deprecated) Azure Service Bus Topic subscription count. | `42` |
| `belongs_to` | record | (stable) Relationship field that contains all `belongs_to`-relationships as nested fields.Opposite direction: `contains`**Relationships:**`string dt.entity.azure_service_bus_namespace` | |
| `customIconPath` | string | (stable) A custom icon property. | |
| `entity.detected_name` | string | (resource) (stable) The entity name as detected by Dynatrace or defined by the data source of the entity. Depending on the entity type this can involve different heuristics. | `ip-10-100-200-5.eu-west-1.compute.internal` |
| `entity.name` | string | (resource) (stable) All entities have an entity.name field. The following fields will be considered in order to determine the value: `entity.customized_name`, `entity.conditional_name`, `entity.detected_name`. | `easyTravel` |
| `entity.type` | string | (resource) (stable) The entity type. | `host`; `service` |
| `icon` | string | (stable) An icon property. | |
| `id` | string | (stable) The entity ID. Tags: `entity-id` | |
| `lifetime` | timeframe | (stable) A complex record that contains two number fields start and end representing the timestamps of the entity being seen for the first time and for the last time. DQL datatype Duration. | |
| `managementZones` | array | (stable) Managment zones this entity belongs to. | `Cloud: Google` |
| `tags` | string[] | (experimental) A string array containing all string representations of tags that are assigned to the entity. This includes manual tags and auto tags. The string represention contains Context, Key and Value. | `['[context]key:value', 'key:value', 'value']` |

## Azure Storage account (Classic)

### Query

Query entities in Grail.

```dql
fetch dt.entity.azure_storage_account
| fieldsadd accessible_by, azureResourceGroupName, azureStorageAccountPrimaryRegion, azureStorageAccountSecondaryRegion, belongs_to, called_by, calls, contains, dnsNames, entity.detected_name, entity.name, entity.type, icon, id, lifetime, managementZones, runs, tags
```

### Azure Storage account fields

| Attribute | Type | Description | Examples |
| --- | --- | --- | --- |
| `accessible_by` | record | (stable) Relationship field that contains all `accessible_by`-relationships as nested fields.Opposite direction: `can_access`**Relationships:**`string[] dt.entity.azure_subscription` | |
| `azureResourceGroupName` | string | (deprecated) Azure Resource Group name. | `my-resource-group` |
| `azureStorageAccountPrimaryRegion` | string | (deprecated) Azure Storage Account primary region. | |
| `azureStorageAccountSecondaryRegion` | string | (deprecated) Azure Storage Account secondary region. | |
| `belongs_to` | record | (stable) Relationship field that contains all `belongs_to`-relationships as nested fields.Opposite direction: `contains`**Relationships:**`string dt.entity.azure_region` | |
| `called_by` | record | (stable) Relationship field that contains all `called_by`-relationships as nested fields.Opposite direction: `calls`**Relationships:**`string[] dt.entity.aws_application_load_balancer``string[] dt.entity.aws_lambda_function``string[] dt.entity.aws_network_load_balancer``string[] dt.entity.azure_api_management_service``string[] dt.entity.azure_application_gateway``string[] dt.entity.azure_cosmos_db``string[] dt.entity.azure_event_hub_namespace``string[] dt.entity.azure_function_app``string[] dt.entity.azure_iot_hub``string[] dt.entity.azure_load_balancer``string[] dt.entity.azure_redis_cache``string[] dt.entity.azure_service_bus_namespace``string[] dt.entity.azure_sql_server``string[] dt.entity.azure_storage_account``string[] dt.entity.custom_device``string[] dt.entity.custom_device_group``string[] dt.entity.elastic_load_balancer``string[] dt.entity.host``string[] dt.entity.process_group``string[] dt.entity.process_group_instance``string[] dt.entity.relational_database_service` | |
| `calls` | record | (stable) Relationship field that contains all `calls`-relationships as nested fields.Opposite direction: `called_by`**Relationships:**`string[] dt.entity.aws_application_load_balancer``string[] dt.entity.aws_lambda_function``string[] dt.entity.aws_network_load_balancer``string[] dt.entity.azure_api_management_service``string[] dt.entity.azure_application_gateway``string[] dt.entity.azure_cosmos_db``string[] dt.entity.azure_event_hub_namespace``string[] dt.entity.azure_function_app``string[] dt.entity.azure_iot_hub``string[] dt.entity.azure_load_balancer``string[] dt.entity.azure_redis_cache``string[] dt.entity.azure_service_bus_namespace``string[] dt.entity.azure_sql_server``string[] dt.entity.azure_storage_account``string[] dt.entity.custom_device``string[] dt.entity.custom_device_group``string[] dt.entity.elastic_load_balancer``string[] dt.entity.host``string[] dt.entity.process_group``string[] dt.entity.process_group_instance``string[] dt.entity.relational_database_service` | |
| `contains` | record | (stable) Relationship field that contains all `contains`-relationships as nested fields.Opposite direction: `belongs_to`**Relationships:**`string[] dt.entity.azure_event_hub` | |
| `customIconPath` | string | (stable) A custom icon property. | |
| `dnsNames` | array | (experimental) A dnsNames property. | |
| `entity.detected_name` | string | (resource) (stable) The entity name as detected by Dynatrace or defined by the data source of the entity. Depending on the entity type this can involve different heuristics. | `ip-10-100-200-5.eu-west-1.compute.internal` |
| `entity.name` | string | (resource) (stable) All entities have an entity.name field. The following fields will be considered in order to determine the value: `entity.customized_name`, `entity.conditional_name`, `entity.detected_name`. | `easyTravel` |
| `entity.type` | string | (resource) (stable) The entity type. | `host`; `service` |
| `icon` | string | (stable) An icon property. | |
| `id` | string | (stable) The entity ID. Tags: `entity-id` | |
| `lifetime` | timeframe | (stable) A complex record that contains two number fields start and end representing the timestamps of the entity being seen for the first time and for the last time. DQL datatype Duration. | |
| `managementZones` | array | (stable) Managment zones this entity belongs to. | `Cloud: Google` |
| `runs` | record | (stable) Relationship field that contains all `runs`-relationships as nested fields.Opposite direction: `runs_on`**Relationships:**`string[] dt.entity.custom_device``string[] dt.entity.queue_instance``string[] dt.entity.service``string[] dt.entity.service_instance` | |
| `tags` | string[] | (experimental) A string array containing all string representations of tags that are assigned to the entity. This includes manual tags and auto tags. The string represention contains Context, Key and Value. | `['[context]key:value', 'key:value', 'value']` |

## Azure Subscription (Classic)

### Query

Query entities in Grail.

```dql
fetch dt.entity.azure_subscription
| fieldsadd azureSubscriptionUuid, belongs_to, can_access, contains, entity.detected_name, entity.name, entity.type, icon, id, lifetime, managementZones, tags
```

### Azure Subscription fields

| Attribute | Type | Description | Examples |
| --- | --- | --- | --- |
| `azureSubscriptionUuid` | string | (deprecated) Azure Subscription UUID. | `00000000-0000-0000-0000-000000000000` |
| `belongs_to` | record | (stable) Relationship field that contains all `belongs_to`-relationships as nested fields.Opposite direction: `contains`**Relationships:**`string[] dt.entity.azure_mgmt_group``string dt.entity.azure_tenant` | |
| `can_access` | record | (stable) Relationship field that contains all `can_access`-relationships as nested fields.Opposite direction: `accessible_by`**Relationships:**`string[] dt.entity.azure_api_management_service``string[] dt.entity.azure_application_gateway``string[] dt.entity.azure_cosmos_db``string[] dt.entity.azure_event_hub``string[] dt.entity.azure_event_hub_namespace``string[] dt.entity.azure_function_app``string[] dt.entity.azure_iot_hub``string[] dt.entity.azure_load_balancer``string[] dt.entity.azure_redis_cache``string[] dt.entity.azure_region``string[] dt.entity.azure_service_bus_namespace``string[] dt.entity.azure_service_bus_queue``string[] dt.entity.azure_service_bus_topic``string[] dt.entity.azure_sql_database``string[] dt.entity.azure_sql_elastic_pool``string[] dt.entity.azure_sql_server``string[] dt.entity.azure_storage_account``string[] dt.entity.azure_vm``string[] dt.entity.azure_vm_scale_set``string[] dt.entity.azure_web_app` | |
| `contains` | record | (stable) Relationship field that contains all `contains`-relationships as nested fields.Opposite direction: `belongs_to`**Relationships:**`string[] dt.entity.azure_credentials``string[] dt.entity.custom_device``string[] dt.entity.custom_device_group` | |
| `customIconPath` | string | (stable) A custom icon property. | |
| `entity.detected_name` | string | (resource) (stable) The entity name as detected by Dynatrace or defined by the data source of the entity. Depending on the entity type this can involve different heuristics. | `ip-10-100-200-5.eu-west-1.compute.internal` |
| `entity.name` | string | (resource) (stable) All entities have an entity.name field. The following fields will be considered in order to determine the value: `entity.customized_name`, `entity.conditional_name`, `entity.detected_name`. | `easyTravel` |
| `entity.type` | string | (resource) (stable) The entity type. | `host`; `service` |
| `icon` | string | (stable) An icon property. | |
| `id` | string | (stable) The entity ID. Tags: `entity-id` | |
| `lifetime` | timeframe | (stable) A complex record that contains two number fields start and end representing the timestamps of the entity being seen for the first time and for the last time. DQL datatype Duration. | |
| `managementZones` | array | (stable) Managment zones this entity belongs to. | `Cloud: Google` |
| `tags` | string[] | (experimental) A string array containing all string representations of tags that are assigned to the entity. This includes manual tags and auto tags. The string represention contains Context, Key and Value. | `['[context]key:value', 'key:value', 'value']` |

## Azure Tenant (Classic)

### Query

Query entities in Grail.

```dql
fetch dt.entity.azure_tenant
| fieldsadd azureResourceGroupName, azureTenantUuid, contains, entity.detected_name, entity.name, entity.type, icon, id, lifetime, managementZones, tags
```

### Azure Tenant fields

| Attribute | Type | Description | Examples |
| --- | --- | --- | --- |
| `azureResourceGroupName` | string | (deprecated) Azure Resource Group name. | `my-resource-group` |
| `azureTenantUuid` | string | (deprecated) Azure Entra Tenant UUID. | `00000000-0000-0000-0000-000000000000` |
| `contains` | record | (stable) Relationship field that contains all `contains`-relationships as nested fields.Opposite direction: `belongs_to`**Relationships:**`string[] dt.entity.azure_mgmt_group``string[] dt.entity.azure_subscription` | |
| `customIconPath` | string | (stable) A custom icon property. | |
| `entity.detected_name` | string | (resource) (stable) The entity name as detected by Dynatrace or defined by the data source of the entity. Depending on the entity type this can involve different heuristics. | `ip-10-100-200-5.eu-west-1.compute.internal` |
| `entity.name` | string | (resource) (stable) All entities have an entity.name field. The following fields will be considered in order to determine the value: `entity.customized_name`, `entity.conditional_name`, `entity.detected_name`. | `easyTravel` |
| `entity.type` | string | (resource) (stable) The entity type. | `host`; `service` |
| `icon` | string | (stable) An icon property. | |
| `id` | string | (stable) The entity ID. Tags: `entity-id` | |
| `lifetime` | timeframe | (stable) A complex record that contains two number fields start and end representing the timestamps of the entity being seen for the first time and for the last time. DQL datatype Duration. | |
| `managementZones` | array | (stable) Managment zones this entity belongs to. | `Cloud: Google` |
| `tags` | string[] | (experimental) A string array containing all string representations of tags that are assigned to the entity. This includes manual tags and auto tags. The string represention contains Context, Key and Value. | `['[context]key:value', 'key:value', 'value']` |

## Azure VM (Classic)

### Query

Query entities in Grail.

```dql
fetch dt.entity.azure_vm
| fieldsadd accessible_by, azureResourceGroupName, azureResourceId, azureVmAvailabilitySetName, azureVmSize, balanced_by, belongs_to, dnsNames, entity.detected_name, entity.name, entity.type, icon, id, ipAddress, lifetime, managementZones, osType, runs, tags
```

### Azure VM fields

| Attribute | Type | Description | Examples |
| --- | --- | --- | --- |
| `accessible_by` | record | (stable) Relationship field that contains all `accessible_by`-relationships as nested fields.Opposite direction: `can_access`**Relationships:**`string[] dt.entity.azure_subscription` | |
| `azureResourceGroupName` | string | (deprecated) Azure Resource Group name. | `my-resource-group` |
| `azureResourceId` | string | (deprecated) Azure VM resource id. | `/subscriptions/000000000-0000-0000-0000-000000000000/resourceGroups/abc-rg/providers/Microsoft.Compute/virtualMachines/my-vm` |
| `azureVmAvailabilitySetName` | string | (deprecated) Azure VM Availability Set name. | `my-availability-set` |
| `azureVmSize` | record | (deprecated) Azure VM size. | |
| `balanced_by` | record | (stable) Relationship field that contains all `balanced_by`-relationships as nested fields.Opposite direction: `balances`**Relationships:**`string[] dt.entity.azure_application_gateway``string[] dt.entity.azure_load_balancer` | |
| `belongs_to` | record | (stable) Relationship field that contains all `belongs_to`-relationships as nested fields.Opposite direction: `contains`**Relationships:**`string dt.entity.azure_region``string dt.entity.azure_vm_scale_set` | |
| `customIconPath` | string | (stable) A custom icon property. | |
| `dnsNames` | array | (experimental) A dnsNames property. | |
| `entity.detected_name` | string | (resource) (stable) The entity name as detected by Dynatrace or defined by the data source of the entity. Depending on the entity type this can involve different heuristics. | `ip-10-100-200-5.eu-west-1.compute.internal` |
| `entity.name` | string | (resource) (stable) All entities have an entity.name field. The following fields will be considered in order to determine the value: `entity.customized_name`, `entity.conditional_name`, `entity.detected_name`. | `easyTravel` |
| `entity.type` | string | (resource) (stable) The entity type. | `host`; `service` |
| `gcpZone` | string | (stable) GCP zone, retrieved from instance metadata service. | |
| `id` | string | (stable) The entity ID. Tags: `entity-id` | |
| `ipAddress` | array | (stable) An array of IP addresses. | `10.150.160.2`; `10.150.160.3` |
| `lifetime` | timeframe | (stable) A complex record that contains two number fields start and end representing the timestamps of the entity being seen for the first time and for the last time. DQL datatype Duration. | |
| `oneAgentCustomHostName` | string | (stable) The custom name defined in OneAgent config. | |
| `osType` | string | (stable) Type of discovered operating system. | `LINUX`; `WINDOWS` |
| `runs` | record | (stable) Relationship field that contains all `runs`-relationships as nested fields.Opposite direction: `runs_on`**Relationships:**`string dt.entity.host` | |
| `tags` | string[] | (experimental) A string array containing all string representations of tags that are assigned to the entity. This includes manual tags and auto tags. The string represention contains Context, Key and Value. | `['[context]key:value', 'key:value', 'value']` |

## Azure VM Scale Set (Classic)

### Query

Query entities in Grail.

```dql
fetch dt.entity.azure_vm_scale_set
| fieldsadd accessible_by, azureResourceGroupName, azureScaleSetCapacity, azureVmSize, contains, entity.detected_name, entity.name, entity.type, icon, id, lifetime, managementZones, tags
```

### Azure VM Scale Set fields

| Attribute | Type | Description | Examples |
| --- | --- | --- | --- |
| `accessible_by` | record | (stable) Relationship field that contains all `accessible_by`-relationships as nested fields.Opposite direction: `can_access`**Relationships:**`string[] dt.entity.azure_subscription` | |
| `azureResourceGroupName` | string | (deprecated) Azure Resource Group name. | `my-resource-group` |
| `azureScaleSetCapacity` | long | (deprecated) Azure VM Scale Set capacity. | `1` |
| `azureVmSize` | record | (deprecated) Azure VM size. | |
| `contains` | record | (stable) Relationship field that contains all `contains`-relationships as nested fields.Opposite direction: `belongs_to`**Relationships:**`string[] dt.entity.azure_vm``string[] dt.entity.host` | |
| `customIconPath` | string | (stable) A custom icon property. | |
| `entity.detected_name` | string | (resource) (stable) The entity name as detected by Dynatrace or defined by the data source of the entity. Depending on the entity type this can involve different heuristics. | `ip-10-100-200-5.eu-west-1.compute.internal` |
| `entity.name` | string | (resource) (stable) All entities have an entity.name field. The following fields will be considered in order to determine the value: `entity.customized_name`, `entity.conditional_name`, `entity.detected_name`. | `easyTravel` |
| `entity.type` | string | (resource) (stable) The entity type. | `host`; `service` |
| `icon` | string | (stable) An icon property. | |
| `id` | string | (stable) The entity ID. Tags: `entity-id` | |
| `lifetime` | timeframe | (stable) A complex record that contains two number fields start and end representing the timestamps of the entity being seen for the first time and for the last time. DQL datatype Duration. | |
| `oneAgentCustomHostName` | string | (stable) The custom name defined in OneAgent config. | |
| `tags` | string[] | (experimental) A string array containing all string representations of tags that are assigned to the entity. This includes manual tags and auto tags. The string represention contains Context, Key and Value. | `['[context]key:value', 'key:value', 'value']` |

## Azure Web App (Classic)

### Query

Query entities in Grail.

```dql
fetch dt.entity.azure_web_app
| fieldsadd accessible_by, belongs_to, entity.detected_name, entity.name, entity.type, icon, id, lifetime, managementZones, tags
```

### Azure Web App fields

| Attribute | Type | Description | Examples |
| --- | --- | --- | --- |
| `accessible_by` | record | (stable) Relationship field that contains all `accessible_by`-relationships as nested fields.Opposite direction: `can_access`**Relationships:**`string[] dt.entity.azure_subscription` | |
| `belongs_to` | record | (stable) Relationship field that contains all `belongs_to`-relationships as nested fields.Opposite direction: `contains`**Relationships:**`string[] dt.entity.host``string[] dt.entity.process_group``string[] dt.entity.process_group_instance` | |
| `customIconPath` | string | (stable) A custom icon property. | |
| `entity.conditional_name` | string | (resource) (stable) The entity name as defined by conditional naming rules. This name will be calculated based on a rules on the cluster side. | `Cl-Prod1 Ser-1` |
| `entity.customized_name` | string | (resource) (stable) The entity name as defined in the entity settings screen. This name is statically defined by the user for a particular entity. | `Host 1234` |
| `entity.detected_name` | string | (resource) (stable) The entity name as detected by Dynatrace or defined by the data source of the entity. Depending on the entity type this can involve different heuristics. | `ip-10-100-200-5.eu-west-1.compute.internal` |
| `entity.name` | string | (resource) (stable) All entities have an entity.name field. The following fields will be considered in order to determine the value: `entity.customized_name`, `entity.conditional_name`, `entity.detected_name`. | `easyTravel` |
| `entity.type` | string | (resource) (stable) The entity type. | `host`; `service` |
| `icon` | string | (stable) An icon property. | |
| `id` | string | (stable) The entity ID. Tags: `entity-id` | |
| `lifetime` | timeframe | (stable) A complex record that contains two number fields start and end representing the timestamps of the entity being seen for the first time and for the last time. DQL datatype Duration. | |
| `managementZones` | array | (stable) Managment zones this entity belongs to. | `Cloud: Google` |
| `tags` | string[] | (experimental) A string array containing all string representations of tags that are assigned to the entity. This includes manual tags and auto tags. The string represention contains Context, Key and Value. | `['[context]key:value', 'key:value', 'value']` |

## Bosh deployment

Fields used for dt.entity.bosh_deployment.

### Bosh deployment fields

| Attribute | Type | Description | Examples |
| --- | --- | --- | --- |
| `awsNameTag` | string | (deprecated) AWS name tag. | |
| `boshName` | string | (stable) Name constructed from BOSH vcap metadata in form of name/id. | `mysql/fa96ff4c-8290-47ef-80c1-bbca9b4c699d` |
| `contains` | record | (stable) Relationship field that contains all `contains`-relationships as nested fields.Opposite direction: `belongs_to`**Relationships:**`string[] dt.entity.host` | |
| `customIconPath` | string | (stable) A custom icon property. | |
| `entity.conditional_name` | string | (resource) (stable) The entity name as defined by conditional naming rules. This name will be calculated based on a rules on the cluster side. | `Cl-Prod1 Ser-1` |
| `entity.customized_name` | string | (resource) (stable) The entity name as defined in the entity settings screen. This name is statically defined by the user for a particular entity. | `Host 1234` |
| `entity.detected_name` | string | (resource) (stable) The entity name as detected by Dynatrace or defined by the data source of the entity. Depending on the entity type this can involve different heuristics. | `ip-10-100-200-5.eu-west-1.compute.internal` |
| `entity.name` | string | (resource) (stable) All entities have an entity.name field. The following fields will be considered in order to determine the value: `entity.customized_name`, `entity.conditional_name`, `entity.detected_name`. | `easyTravel` |
| `entity.type` | string | (resource) (stable) The entity type. | `host`; `service` |
| `gcpZone` | string | (stable) GCP zone, retrieved from instance metadata service. | |
| `icon` | string | (stable) An icon property. | |
| `id` | string | (stable) The entity ID. Tags: `entity-id` | |
| `lifetime` | timeframe | (stable) A complex record that contains two number fields start and end representing the timestamps of the entity being seen for the first time and for the last time. DQL datatype Duration. | |
| `oneAgentCustomHostName` | string | (stable) The custom name defined in OneAgent config. | |
| `tags` | string[] | (experimental) A string array containing all string representations of tags that are assigned to the entity. This includes manual tags and auto tags. The string represention contains Context, Key and Value. | `['[context]key:value', 'key:value', 'value']` |

## Browser

Discontinued entity type for browsers. Only used by Dynatrace classic's problem analysis and root cause detection.

### Browser fields

| Attribute | Type | Description | Examples |
| --- | --- | --- | --- |
| `browserDetail` | string | (stable) Browser entities are hierarchical structured into type, family and majorVersion. | `FAMILY` |
| `child_of` | record | (stable) Relationship field that contains all `child_of`-relationships as nested fields.Opposite direction: `parent_of`**Relationships:**`string dt.entity.browser` | |
| `customIconPath` | string | (stable) A custom icon property. | |
| `entity.name` | string | (resource) (stable) All entities have an entity.name field. The following fields will be considered in order to determine the value: `entity.customized_name`, `entity.conditional_name`, `entity.detected_name`. | `easyTravel` |
| `entity.type` | string | (resource) (stable) The entity type. | `host`; `service` |
| `id` | string | (stable) The entity ID. Tags: `entity-id` | |
| `lifetime` | timeframe | (stable) A complex record that contains two number fields start and end representing the timestamps of the entity being seen for the first time and for the last time. DQL datatype Duration. | |
| `parent_of` | record | (stable) Relationship field that contains all `parent_of`-relationships as nested fields.Opposite direction: `child_of`**Relationships:**`string[] dt.entity.browser` | |
| `tags` | string[] | (experimental) A string array containing all string representations of tags that are assigned to the entity. This includes manual tags and auto tags. The string represention contains Context, Key and Value. | `['[context]key:value', 'key:value', 'value']` |

## Cf Foundation

Fields used for dt.entity.cf_foundation.

### Cf Foundation fields

| Attribute | Type | Description | Examples |
| --- | --- | --- | --- |
| `awsNameTag` | string | (deprecated) AWS name tag. | |
| `boshName` | string | (stable) Name constructed from BOSH vcap metadata in form of name/id. | `mysql/fa96ff4c-8290-47ef-80c1-bbca9b4c699d` |
| `contains` | record | (stable) Relationship field that contains all `contains`-relationships as nested fields.Opposite direction: `belongs_to`**Relationships:**`string[] dt.entity.host` | |
| `customIconPath` | string | (stable) A custom icon property. | |
| `entity.conditional_name` | string | (resource) (stable) The entity name as defined by conditional naming rules. This name will be calculated based on a rules on the cluster side. | `Cl-Prod1 Ser-1` |
| `entity.customized_name` | string | (resource) (stable) The entity name as defined in the entity settings screen. This name is statically defined by the user for a particular entity. | `Host 1234` |
| `entity.detected_name` | string | (resource) (stable) The entity name as detected by Dynatrace or defined by the data source of the entity. Depending on the entity type this can involve different heuristics. | `ip-10-100-200-5.eu-west-1.compute.internal` |
| `entity.name` | string | (resource) (stable) All entities have an entity.name field. The following fields will be considered in order to determine the value: `entity.customized_name`, `entity.conditional_name`, `entity.detected_name`. | `easyTravel` |
| `entity.type` | string | (resource) (stable) The entity type. | `host`; `service` |
| `gcpZone` | string | (stable) GCP zone, retrieved from instance metadata service. | |
| `icon` | string | (stable) An icon property. | |
| `id` | string | (stable) The entity ID. Tags: `entity-id` | |
| `lifetime` | timeframe | (stable) A complex record that contains two number fields start and end representing the timestamps of the entity being seen for the first time and for the last time. DQL datatype Duration. | |
| `managementZones` | array | (stable) Managment zones this entity belongs to. | `Cloud: Google` |
| `oneAgentCustomHostName` | string | (stable) The custom name defined in OneAgent config. | |
| `tags` | string[] | (experimental) A string array containing all string representations of tags that are assigned to the entity. This includes manual tags and auto tags. The string represention contains Context, Key and Value. | `['[context]key:value', 'key:value', 'value']` |

## Cloud application

Kubernetes workloads (e.g., Deployments, Statefulsets, Daemonsets, Jobs, Cronjobs, …) are modeled as cloud applications.

### Cloud application fields

| Attribute | Type | Description | Examples |
| --- | --- | --- | --- |
| `awsNameTag` | string | (deprecated) AWS name tag. | |
| `balanced_by` | record | (stable) Relationship field that contains all `balanced_by`-relationships as nested fields.Opposite direction: `balances`**Relationships:**`string[] dt.entity.kubernetes_service` | |
| `belongs_to` | record | (stable) Relationship field that contains all `belongs_to`-relationships as nested fields.Opposite direction: `contains`**Relationships:**`string dt.entity.cloud_application_namespace` | |
| `boshName` | string | (stable) Name constructed from BOSH vcap metadata in form of name/id. | `mysql/fa96ff4c-8290-47ef-80c1-bbca9b4c699d` |
| `called_by` | record | (stable) Relationship field that contains all `called_by`-relationships as nested fields.Opposite direction: `calls`**Relationships:**`string[] dt.entity.cloud_application` | |
| `calls` | record | (stable) Relationship field that contains all `calls`-relationships as nested fields.Opposite direction: `called_by`**Relationships:**`string[] dt.entity.cloud_application``string[] dt.entity.kubernetes_service` | |
| `cloudApplicationDeploymentTypes` | array | (stable) A cloudApplicationDeploymentTypes property. | |
| `cloudApplicationLabels` | record | (stable) A cloudApplicationLabels property. | |
| `clustered_by` | record | (stable) Relationship field that contains all `clustered_by`-relationships as nested fields.Opposite direction: `cluster_of`**Relationships:**`string dt.entity.kubernetes_cluster` | |
| `contains` | record | (stable) Relationship field that contains all `contains`-relationships as nested fields.Opposite direction: `belongs_to`**Relationships:**`string[] dt.entity.container_group_instance``string[] dt.entity.process_group``string[] dt.entity.service` | |
| `customIconPath` | string | (stable) A custom icon property. | |
| `entity.conditional_name` | string | (resource) (stable) The entity name as defined by conditional naming rules. This name will be calculated based on a rules on the cluster side. | `Cl-Prod1 Ser-1` |
| `entity.customized_name` | string | (resource) (stable) The entity name as defined in the entity settings screen. This name is statically defined by the user for a particular entity. | `Host 1234` |
| `entity.detected_name` | string | (resource) (stable) The entity name as detected by Dynatrace or defined by the data source of the entity. Depending on the entity type this can involve different heuristics. | `ip-10-100-200-5.eu-west-1.compute.internal` |
| `entity.name` | string | (resource) (stable) All entities have an entity.name field. The following fields will be considered in order to determine the value: `entity.customized_name`, `entity.conditional_name`, `entity.detected_name`. | `easyTravel` |
| `entity.type` | string | (resource) (stable) The entity type. | `host`; `service` |
| `gcpZone` | string | (stable) GCP zone, retrieved from instance metadata service. | |
| `icon` | string | (stable) An icon property. | |
| `id` | string | (stable) The entity ID. Tags: `entity-id` | |
| `instantiates` | record | (stable) Relationship field that contains all `instantiates`-relationships as nested fields.Opposite direction: `instance_of`**Relationships:**`string[] dt.entity.cloud_application_instance` | |
| `kubernetesConditions` | record | (stable) A kubernetesConditions property. | |
| `lifetime` | timeframe | (stable) A complex record that contains two number fields start and end representing the timestamps of the entity being seen for the first time and for the last time. DQL datatype Duration. | |
| `managementZones` | array | (stable) Managment zones this entity belongs to. | `Cloud: Google` |
| `namespaceName` | string | (stable) The k8s namespace name. See also 'k8s.namespace.name'. | |
| `observedBy` | array | (stable) An observedBy property. | |
| `oneAgentCustomHostName` | string | (stable) The custom name defined in OneAgent config. | |
| `resourceUid` | string | (stable) A resourceUid property. | |
| `tags` | string[] | (experimental) A string array containing all string representations of tags that are assigned to the entity. This includes manual tags and auto tags. The string represention contains Context, Key and Value. | `['[context]key:value', 'key:value', 'value']` |

## Cloud application instance

Kubernetes pods are modeled as cloud application instances.

### Cloud application instance fields

| Attribute | Type | Description | Examples |
| --- | --- | --- | --- |
| `awsNameTag` | string | (deprecated) AWS name tag. | |
| `balanced_by` | record | (stable) Relationship field that contains all `balanced_by`-relationships as nested fields.Opposite direction: `balances`**Relationships:**`string[] dt.entity.kubernetes_service` | |
| `belongs_to` | record | (stable) Relationship field that contains all `belongs_to`-relationships as nested fields.Opposite direction: `contains`**Relationships:**`string dt.entity.cloud_application_namespace` | |
| `boshName` | string | (stable) Name constructed from BOSH vcap metadata in form of name/id. | `mysql/fa96ff4c-8290-47ef-80c1-bbca9b4c699d` |
| `cloudApplicationInstancePhase` | string | (stable) A cloudApplicationInstancePhase property. | |
| `cloudApplicationLabels` | record | (stable) A cloudApplicationLabels property. | |
| `clustered_by` | record | (stable) Relationship field that contains all `clustered_by`-relationships as nested fields.Opposite direction: `cluster_of`**Relationships:**`string dt.entity.kubernetes_cluster` | |
| `containerRestartCount` | long | (experimental) A containerRestartCount property. | `42` |
| `contains` | record | (stable) Relationship field that contains all `contains`-relationships as nested fields.Opposite direction: `belongs_to`**Relationships:**`string[] dt.entity.container_group_instance``string[] dt.entity.process_group` | |
| `customIconPath` | string | (stable) A custom icon property. | |
| `desiredContainersCount` | long | (experimental) A desiredContainersCount property. | `42` |
| `entity.conditional_name` | string | (resource) (stable) The entity name as defined by conditional naming rules. This name will be calculated based on a rules on the cluster side. | `Cl-Prod1 Ser-1` |
| `entity.customized_name` | string | (resource) (stable) The entity name as defined in the entity settings screen. This name is statically defined by the user for a particular entity. | `Host 1234` |
| `entity.detected_name` | string | (resource) (stable) The entity name as detected by Dynatrace or defined by the data source of the entity. Depending on the entity type this can involve different heuristics. | `ip-10-100-200-5.eu-west-1.compute.internal` |
| `entity.name` | string | (resource) (stable) All entities have an entity.name field. The following fields will be considered in order to determine the value: `entity.customized_name`, `entity.conditional_name`, `entity.detected_name`. | `easyTravel` |
| `entity.type` | string | (resource) (stable) The entity type. | `host`; `service` |
| `gcpZone` | string | (stable) GCP zone, retrieved from instance metadata service. | |
| `icon` | string | (stable) An icon property. | |
| `id` | string | (stable) The entity ID. Tags: `entity-id` | |
| `instance_of` | record | (stable) Relationship field that contains all `instance_of`-relationships as nested fields.Opposite direction: `instantiates`**Relationships:**`string dt.entity.cloud_application` | |
| `internalIpAddresses` | array | (stable) An internalIpAddresses property. | |
| `lifetime` | timeframe | (stable) A complex record that contains two number fields start and end representing the timestamps of the entity being seen for the first time and for the last time. DQL datatype Duration. | |
| `limitsCPU` | long | (experimental) A limitsCPU property. | `42` |
| `limitsMemory` | long | (experimental) A limitsMemory property. | `42` |
| `managementZones` | array | (stable) Managment zones this entity belongs to. | `Cloud: Google` |
| `namespaceName` | string | (stable) The k8s namespace name. See also 'k8s.namespace.name'. | |
| `nodeName` | string | (stable) The k8s node name. See also 'k8s.node.name'. | |
| `oneAgentCustomHostName` | string | (stable) The custom name defined in OneAgent config. | |
| `requestsCPU` | long | (experimental) A requestsCPU property. | `42` |
| `requestsMemory` | long | (experimental) A requestsMemory property. | `42` |
| `resourceCreationTimestamp` | timestamp | (stable) A resourceCreationTimestamp property. | |
| `resourceDeletionTimestamp` | timestamp | (stable) A resourceDeletionTimestamp property. | |
| `resourceUid` | string | (stable) A resourceUid property. | |
| `runningContainersCount` | long | (experimental) A runningContainersCount property. | `42` |
| `runs_on` | record | (stable) Relationship field that contains all `runs_on`-relationships as nested fields.Opposite direction: `runs`**Relationships:**`string dt.entity.kubernetes_node` | |
| `tags` | string[] | (experimental) A string array containing all string representations of tags that are assigned to the entity. This includes manual tags and auto tags. The string represention contains Context, Key and Value. | `['[context]key:value', 'key:value', 'value']` |
| `workloadName` | string | (stable) The k8s workload name. See also 'k8s.workload.name'. | |
| `workloadType` | string | (stable) A workloadType property. | |

## Cloud application namespace

Kubernetes namespaces are modeled as cloud application namespaces.

### Cloud application namespace fields

| Attribute | Type | Description | Examples |
| --- | --- | --- | --- |
| `awsNameTag` | string | (deprecated) AWS name tag. | |
| `boshName` | string | (stable) Name constructed from BOSH vcap metadata in form of name/id. | `mysql/fa96ff4c-8290-47ef-80c1-bbca9b4c699d` |
| `cloudApplicationLabels` | record | (stable) A cloudApplicationLabels property. | |
| `clustered_by` | record | (stable) Relationship field that contains all `clustered_by`-relationships as nested fields.Opposite direction: `cluster_of`**Relationships:**`string dt.entity.kubernetes_cluster` | |
| `contains` | record | (stable) Relationship field that contains all `contains`-relationships as nested fields.Opposite direction: `belongs_to`**Relationships:**`string[] dt.entity.cloud_application``string[] dt.entity.cloud_application_instance``string[] dt.entity.container_group_instance``string[] dt.entity.kubernetes_service``string[] dt.entity.process_group``string[] dt.entity.service` | |
| `customIconPath` | string | (stable) A custom icon property. | |
| `entity.conditional_name` | string | (resource) (stable) The entity name as defined by conditional naming rules. This name will be calculated based on a rules on the cluster side. | `Cl-Prod1 Ser-1` |
| `entity.customized_name` | string | (resource) (stable) The entity name as defined in the entity settings screen. This name is statically defined by the user for a particular entity. | `Host 1234` |
| `entity.detected_name` | string | (resource) (stable) The entity name as detected by Dynatrace or defined by the data source of the entity. Depending on the entity type this can involve different heuristics. | `ip-10-100-200-5.eu-west-1.compute.internal` |
| `entity.name` | string | (resource) (stable) All entities have an entity.name field. The following fields will be considered in order to determine the value: `entity.customized_name`, `entity.conditional_name`, `entity.detected_name`. | `easyTravel` |
| `entity.type` | string | (resource) (stable) The entity type. | `host`; `service` |
| `gcpZone` | string | (stable) GCP zone, retrieved from instance metadata service. | |
| `icon` | string | (stable) An icon property. | |
| `id` | string | (stable) The entity ID. Tags: `entity-id` | |
| `lifetime` | timeframe | (stable) A complex record that contains two number fields start and end representing the timestamps of the entity being seen for the first time and for the last time. DQL datatype Duration. | |
| `managementZones` | array | (stable) Managment zones this entity belongs to. | `Cloud: Google` |
| `oneAgentCustomHostName` | string | (stable) The custom name defined in OneAgent config. | |
| `resourceUid` | string | (stable) A resourceUid property. | |
| `tags` | string[] | (experimental) A string array containing all string representations of tags that are assigned to the entity. This includes manual tags and auto tags. The string represention contains Context, Key and Value. | `['[context]key:value', 'key:value', 'value']` |

## Container group

Fields used for dt.entity.container_group.

### Container group fields

| Attribute | Type | Description | Examples |
| --- | --- | --- | --- |
| `contains` | record | (stable) Relationship field that contains all `contains`-relationships as nested fields.Opposite direction: `belongs_to`**Relationships:**`string[] dt.entity.process_group` | |
| `customIconPath` | string | (stable) A custom icon property. | |
| `entity.conditional_name` | string | (resource) (stable) The entity name as defined by conditional naming rules. This name will be calculated based on a rules on the cluster side. | `Cl-Prod1 Ser-1` |
| `entity.customized_name` | string | (resource) (stable) The entity name as defined in the entity settings screen. This name is statically defined by the user for a particular entity. | `Host 1234` |
| `entity.detected_name` | string | (resource) (stable) The entity name as detected by Dynatrace or defined by the data source of the entity. Depending on the entity type this can involve different heuristics. | `ip-10-100-200-5.eu-west-1.compute.internal` |
| `entity.name` | string | (resource) (stable) All entities have an entity.name field. The following fields will be considered in order to determine the value: `entity.customized_name`, `entity.conditional_name`, `entity.detected_name`. | `easyTravel` |
| `entity.type` | string | (resource) (stable) The entity type. | `host`; `service` |
| `id` | string | (stable) The entity ID. Tags: `entity-id` | |
| `instantiates` | record | (stable) Relationship field that contains all `instantiates`-relationships as nested fields.Opposite direction: `instance_of`**Relationships:**`string[] dt.entity.container_group_instance` | |
| `lifetime` | timeframe | (stable) A complex record that contains two number fields start and end representing the timestamps of the entity being seen for the first time and for the last time. DQL datatype Duration. | |
| `managementZones` | array | (stable) Managment zones this entity belongs to. | `Cloud: Google` |
| `metadata` | array | (stable) Contains a diagnostic collection of input parameters that were used or could have been used in creation of this Container Group. | `KUBERNETES_CONTAINER_NAME:netd`; `KUBERNETES_BASE_POD_NAME:netd`; `KUBERNETES_NAMESPACE:kube-system` |
| `tags` | string[] | (experimental) A string array containing all string representations of tags that are assigned to the entity. This includes manual tags and auto tags. The string represention contains Context, Key and Value. | `['[context]key:value', 'key:value', 'value']` |

## Container group instance

Containers are modeled as container group instances.

### Container group instance fields

| Attribute | Type | Description | Examples |
| --- | --- | --- | --- |
| `belongs_to` | record | (stable) Relationship field that contains all `belongs_to`-relationships as nested fields.Opposite direction: `contains`**Relationships:**`string dt.entity.cloud_application``string dt.entity.cloud_application_instance``string dt.entity.cloud_application_namespace``string dt.entity.host``string dt.entity.kubernetes_cluster` | |
| `containerImageDigest` | string | (stable) A container runtime specific hash of OCI-image. | `sha256:c7b48b077bf9130a6bd3b2fcb6d473e88eafc488262256f38fd663e890133af9` |
| `containerImageId` | string | (stable) A container runtime specific OCI-image identifier. | `6b344b222ca01944f96315337dac9a5fa09d6e17a9445f2154b704ebf9759aa0a` |
| `containerImageName` | string | (stable) A container runtime specific name of OCI-image. | `guu84124.live.dynatrace.com/linux/oneagent:latest` |
| `containerNames` | array | (stable) A container runtime specific collection of container names. | `keen_payne`; `silly_mestorf"` |
| `containerNamesTruncated` | boolean | (stable) True if container names were truncated in processing. | `true` |
| `containerOCIImageRevision` | string | (stable) A container runtime specific revision of OCI-image. | `e78cf70ce7b73a0c9ea734c9cf8aaaa283c1cc5a` |
| `containerOCIImageSource` | string | (stable) A container runtime specific source of OCI-image. | `https://github.com/docker-library/hello-world.git#3fb6ebca4163bf5b9cc496ac3e8f11cb1e754aee:amd64/hello-world` |
| `containerProperties` | record | (stable) A collection of per-container properties in given CGI. | `[{containerName=keen_payne, containerId=88304d82ea86d845fcd32e38b2d0afc97a3dd75bbe0e9eb54ebabc46bc4ea5c7}, {containerName=silly_mestorf, containerId=ddb08c4cc76f41be213828eaea5a417d6d7ad46d0252f02d1c610aeca6ac54e8}]` |
| `containerizationType` | string | (stable) A runtime used to execute standalone containers or used by orchestration platform to run containers. Note this is not the low-level runtime (runC), but a level above it, such as Docker, CRI-O, Garden, etc. | `DOCKER` |
| `contains` | record | (stable) Relationship field that contains all `contains`-relationships as nested fields.Opposite direction: `belongs_to`**Relationships:**`string[] dt.entity.process_group_instance` | |
| `customIconPath` | string | (stable) A custom icon property. | |
| `entity.conditional_name` | string | (resource) (stable) The entity name as defined by conditional naming rules. This name will be calculated based on a rules on the cluster side. | `Cl-Prod1 Ser-1` |
| `entity.customized_name` | string | (resource) (stable) The entity name as defined in the entity settings screen. This name is statically defined by the user for a particular entity. | `Host 1234` |
| `entity.detected_name` | string | (resource) (stable) The entity name as detected by Dynatrace or defined by the data source of the entity. Depending on the entity type this can involve different heuristics. | `ip-10-100-200-5.eu-west-1.compute.internal` |
| `entity.name` | string | (resource) (stable) All entities have an entity.name field. The following fields will be considered in order to determine the value: `entity.customized_name`, `entity.conditional_name`, `entity.detected_name`. | `easyTravel` |
| `entity.type` | string | (resource) (stable) The entity type. | `host`; `service` |
| `id` | string | (stable) The entity ID. Tags: `entity-id` | |
| `instance_of` | record | (stable) Relationship field that contains all `instance_of`-relationships as nested fields.Opposite direction: `instantiates`**Relationships:**`string dt.entity.container_group` | |
| `ipAddress` | array | (stable) An array of IP addresses. | `10.150.160.2`; `10.150.160.3` |
| `lifetime` | timeframe | (stable) A complex record that contains two number fields start and end representing the timestamps of the entity being seen for the first time and for the last time. DQL datatype Duration. | |
| `managementZones` | array | (stable) Managment zones this entity belongs to. | `Cloud: Google` |
| `metadata` | array | (stable) Contains a diagnostic collection of input parameters that were used or could have been used in creation of this Container Group Instance. | `KUBERNETES_CLUSTER_ID:31170620-3655-4e4d-900f-42c760e34820`; `KUBERNETES_FULL_POD_NAME:netd-4hr47`; `KUBERNETES_POD_UID:7307c1f4-7b8c-4358-9235-0e9eba651088`; `KUBERNETES_CONTAINER_NAME:netd`; `KUBERNETES_BASE_POD_NAME:netd`; `KUBERNETES_NAMESPACE:kube-system` |
| `namespaceName` | string | (stable) The k8s namespace name. See also 'k8s.namespace.name'. | |
| `nodeName` | string | (stable) The k8s node name. See also 'k8s.node.name'. | |
| `podName` | string | (stable) The k8s pod name. 'See also k8s.pod.name'. | |
| `tags` | string[] | (experimental) A string array containing all string representations of tags that are assigned to the entity. This includes manual tags and auto tags. The string represention contains Context, Key and Value. | `['[context]key:value', 'key:value', 'value']` |
| `workloadName` | string | (stable) The k8s workload name. See also 'k8s.workload.name'. | |

## Custom application

Entity of a RUM custom application.

### Custom application fields

| Attribute | Type | Description | Examples |
| --- | --- | --- | --- |
| `calls` | record | (stable) Relationship field that contains all `calls`-relationships as nested fields.Opposite direction: `called_by`**Relationships:**`string[] dt.entity.service` | |
| `customIconPath` | string | (stable) A custom icon property. | |
| `entity.name` | string | (resource) (stable) All entities have an entity.name field. The following fields will be considered in order to determine the value: `entity.customized_name`, `entity.conditional_name`, `entity.detected_name`. | `easyTravel` |
| `entity.type` | string | (resource) (stable) The entity type. | `host`; `service` |
| `id` | string | (stable) The entity ID. Tags: `entity-id` | |
| `lifetime` | timeframe | (stable) A complex record that contains two number fields start and end representing the timestamps of the entity being seen for the first time and for the last time. DQL datatype Duration. | |
| `managementZones` | array | (stable) Managment zones this entity belongs to. | `Cloud: Google` |
| `mobileOsFamily` | array | (stable) Contains the operating systems detected on the mobile application. Possible values are ANDROID, IOS, WINDOWS, OTHER, LINUX, MAC_OS, TVOS. | `['ANDROID', 'IOS', 'TVOS']` |
| `tags` | string[] | (experimental) A string array containing all string representations of tags that are assigned to the entity. This includes manual tags and auto tags. The string represention contains Context, Key and Value. | `['[context]key:value', 'key:value', 'value']` |

## Custom device

### Query

Query entities in Grail.

```dql
fetch dt.entity.custom_device
| fieldsadd accessible_by, belongs_to, called_by, calls, child_of, contains, customFavicon, customProperties, dnsNames, entity.detected_name, entity.name, entity.type, icon, id, instance_of, instantiates, ipAddress, lifetime, listenPorts, managementZones, parent_of, runs, runs_on, same_as, tags
```

### Custom device fields

| Attribute | Type | Description | Examples |
| --- | --- | --- | --- |
| `accessible_by` | record | (stable) Relationship field that contains all `accessible_by`-relationships as nested fields.Opposite direction: `can_access`**Relationships:**`string[] dt.entity.aws_credentials``string[] dt.entity.azure_credentials` | |
| `belongs_to` | record | (stable) Relationship field that contains all `belongs_to`-relationships as nested fields.Opposite direction: `contains`**Relationships:**`string[] dt.entity.azure_region``string dt.entity.azure_subscription``string[] dt.entity.custom_device` | |
| `called_by` | record | (stable) Relationship field that contains all `called_by`-relationships as nested fields.Opposite direction: `calls`**Relationships:**`string[] dt.entity.aws_application_load_balancer``string[] dt.entity.aws_lambda_function``string[] dt.entity.aws_network_load_balancer``string[] dt.entity.azure_api_management_service``string[] dt.entity.azure_application_gateway``string[] dt.entity.azure_cosmos_db``string[] dt.entity.azure_event_hub_namespace``string[] dt.entity.azure_iot_hub``string[] dt.entity.azure_load_balancer``string[] dt.entity.azure_redis_cache``string[] dt.entity.azure_service_bus_namespace``string[] dt.entity.azure_sql_server``string[] dt.entity.azure_storage_account``string[] dt.entity.custom_device``string[] dt.entity.elastic_load_balancer``string[] dt.entity.host``string[] dt.entity.process_group_instance``string[] dt.entity.relational_database_service` | |
| `calls` | record | (stable) Relationship field that contains all `calls`-relationships as nested fields.Opposite direction: `called_by`**Relationships:**`string[] dt.entity.aws_application_load_balancer``string[] dt.entity.aws_lambda_function``string[] dt.entity.aws_network_load_balancer``string[] dt.entity.azure_api_management_service``string[] dt.entity.azure_application_gateway``string[] dt.entity.azure_cosmos_db``string[] dt.entity.azure_event_hub_namespace``string[] dt.entity.azure_iot_hub``string[] dt.entity.azure_load_balancer``string[] dt.entity.azure_redis_cache``string[] dt.entity.azure_service_bus_namespace``string[] dt.entity.azure_sql_server``string[] dt.entity.azure_storage_account``string[] dt.entity.custom_device``string[] dt.entity.elastic_load_balancer``string[] dt.entity.host``string[] dt.entity.process_group_instance``string[] dt.entity.relational_database_service` | |
| `child_of` | record | (stable) Relationship field that contains all `child_of`-relationships as nested fields.Opposite direction: `parent_of`**Relationships:**`string dt.entity.custom_device` | |
| `contains` | record | (stable) Relationship field that contains all `contains`-relationships as nested fields.Opposite direction: `belongs_to`**Relationships:**`string[] dt.entity.custom_device` | |
| `customFavicon` | string | (stable) A customFavicon property. | |
| `customIconPath` | string | (stable) A custom icon property. | |
| `customProperties` | record | (stable) A customProperties property. | |
| `dnsNames` | array | (experimental) A dnsNames property. | |
| `entity.conditional_name` | string | (resource) (stable) The entity name as defined by conditional naming rules. This name will be calculated based on a rules on the cluster side. | `Cl-Prod1 Ser-1` |
| `entity.customized_name` | string | (resource) (stable) The entity name as defined in the entity settings screen. This name is statically defined by the user for a particular entity. | `Host 1234` |
| `entity.detected_name` | string | (resource) (stable) The entity name as detected by Dynatrace or defined by the data source of the entity. Depending on the entity type this can involve different heuristics. | `ip-10-100-200-5.eu-west-1.compute.internal` |
| `entity.name` | string | (resource) (stable) All entities have an entity.name field. The following fields will be considered in order to determine the value: `entity.customized_name`, `entity.conditional_name`, `entity.detected_name`. | `easyTravel` |
| `entity.type` | string | (resource) (stable) The entity type. | `host`; `service` |
| `icon` | string | (stable) An icon property. | |
| `id` | string | (stable) The entity ID. Tags: `entity-id` | |
| `instance_of` | record | (stable) Relationship field that contains all `instance_of`-relationships as nested fields.Opposite direction: `instantiates`**Relationships:**`string dt.entity.custom_device``string dt.entity.custom_device_group` | |
| `instantiates` | record | (stable) Relationship field that contains all `instantiates`-relationships as nested fields.Opposite direction: `instance_of`**Relationships:**`string[] dt.entity.custom_device` | |
| `ipAddress` | array | (stable) An array of IP addresses. | `10.150.160.2`; `10.150.160.3` |
| `lifetime` | timeframe | (stable) A complex record that contains two number fields start and end representing the timestamps of the entity being seen for the first time and for the last time. DQL datatype Duration. | |
| `listenPorts` | array | (stable) An array of open listen ports. | `50000`; `50001`; `50002`; `50003` |
| `managementZones` | array | (stable) Managment zones this entity belongs to. | `Cloud: Google` |
| `oneAgentCustomHostName` | string | (stable) The custom name defined in OneAgent config. | |
| `parent_of` | record | (stable) Relationship field that contains all `parent_of`-relationships as nested fields.Opposite direction: `child_of`**Relationships:**`string[] dt.entity.custom_device` | |
| `runs` | record | (stable) Relationship field that contains all `runs`-relationships as nested fields.Opposite direction: `runs_on`**Relationships:**`string[] dt.entity.custom_device``string[] dt.entity.host``string[] dt.entity.process_group``string[] dt.entity.process_group_instance``string[] dt.entity.queue_instance``string[] dt.entity.service``string[] dt.entity.service_instance` | |
| `runs_on` | record | (stable) Relationship field that contains all `runs_on`-relationships as nested fields.Opposite direction: `runs`**Relationships:**`string[] dt.entity.aws_application_load_balancer``string[] dt.entity.aws_lambda_function``string[] dt.entity.aws_network_load_balancer``string[] dt.entity.azure_api_management_service``string[] dt.entity.azure_application_gateway``string[] dt.entity.azure_cosmos_db``string[] dt.entity.azure_event_hub_namespace``string[] dt.entity.azure_iot_hub``string[] dt.entity.azure_load_balancer``string[] dt.entity.azure_redis_cache``string[] dt.entity.azure_service_bus_namespace``string[] dt.entity.azure_sql_server``string[] dt.entity.azure_storage_account``string[] dt.entity.custom_device``string[] dt.entity.elastic_load_balancer``string[] dt.entity.process_group_instance``string[] dt.entity.relational_database_service` | |
| `same_as` | record | (stable) Relationship field that contains all `same_as`-relationships as nested fields. This is a bidirectional relationship**Relationships:**`string[] dt.entity.custom_device` | |
| `tags` | string[] | (experimental) A string array containing all string representations of tags that are assigned to the entity. This includes manual tags and auto tags. The string represention contains Context, Key and Value. | `['[context]key:value', 'key:value', 'value']` |

## Custom device group

### Query

Query entities in Grail.

```dql
fetch dt.entity.custom_device_group
| fieldsadd accessible_by, belongs_to, called_by, calls, customFavicon, customProperties, entity.detected_name, entity.name, entity.type, icon, id, instantiates, lifetime, managementZones, pluginsRunning, runs, softwareTechnologies, tags
```

### Custom device group fields

| Attribute | Type | Description | Examples |
| --- | --- | --- | --- |
| `accessible_by` | record | (stable) Relationship field that contains all `accessible_by`-relationships as nested fields.Opposite direction: `can_access`**Relationships:**`string[] dt.entity.aws_credentials``string[] dt.entity.azure_credentials` | |
| `belongs_to` | record | (stable) Relationship field that contains all `belongs_to`-relationships as nested fields.Opposite direction: `contains`**Relationships:**`string[] dt.entity.azure_subscription` | |
| `boshName` | string | (stable) Name constructed from BOSH vcap metadata in form of name/id. | `mysql/fa96ff4c-8290-47ef-80c1-bbca9b4c699d` |
| `called_by` | record | (stable) Relationship field that contains all `called_by`-relationships as nested fields.Opposite direction: `calls`**Relationships:**`string[] dt.entity.aws_application_load_balancer``string[] dt.entity.aws_lambda_function``string[] dt.entity.aws_network_load_balancer``string[] dt.entity.azure_api_management_service``string[] dt.entity.azure_application_gateway``string[] dt.entity.azure_cosmos_db``string[] dt.entity.azure_event_hub_namespace``string[] dt.entity.azure_function_app``string[] dt.entity.azure_iot_hub``string[] dt.entity.azure_load_balancer``string[] dt.entity.azure_redis_cache``string[] dt.entity.azure_service_bus_namespace``string[] dt.entity.azure_sql_server``string[] dt.entity.azure_storage_account``string[] dt.entity.custom_device_group``string[] dt.entity.elastic_load_balancer``string[] dt.entity.process_group``string[] dt.entity.relational_database_service` | |
| `calls` | record | (stable) Relationship field that contains all `calls`-relationships as nested fields.Opposite direction: `called_by`**Relationships:**`string[] dt.entity.aws_application_load_balancer``string[] dt.entity.aws_lambda_function``string[] dt.entity.aws_network_load_balancer``string[] dt.entity.azure_api_management_service``string[] dt.entity.azure_application_gateway``string[] dt.entity.azure_cosmos_db``string[] dt.entity.azure_event_hub_namespace``string[] dt.entity.azure_function_app``string[] dt.entity.azure_iot_hub``string[] dt.entity.azure_load_balancer``string[] dt.entity.azure_redis_cache``string[] dt.entity.azure_service_bus_namespace``string[] dt.entity.azure_sql_server``string[] dt.entity.azure_storage_account``string[] dt.entity.custom_device_group``string[] dt.entity.elastic_load_balancer``string[] dt.entity.process_group``string[] dt.entity.relational_database_service` | |
| `customFavicon` | string | (stable) A customFavicon property. | |
| `customIconPath` | string | (stable) A custom icon property. | |
| `customProperties` | record | (stable) A customProperties property. | |
| `entity.conditional_name` | string | (resource) (stable) The entity name as defined by conditional naming rules. This name will be calculated based on a rules on the cluster side. | `Cl-Prod1 Ser-1` |
| `entity.customized_name` | string | (resource) (stable) The entity name as defined in the entity settings screen. This name is statically defined by the user for a particular entity. | `Host 1234` |
| `entity.detected_name` | string | (resource) (stable) The entity name as detected by Dynatrace or defined by the data source of the entity. Depending on the entity type this can involve different heuristics. | `ip-10-100-200-5.eu-west-1.compute.internal` |
| `entity.name` | string | (resource) (stable) All entities have an entity.name field. The following fields will be considered in order to determine the value: `entity.customized_name`, `entity.conditional_name`, `entity.detected_name`. | `easyTravel` |
| `entity.type` | string | (resource) (stable) The entity type. | `host`; `service` |
| `icon` | string | (stable) An icon property. | |
| `id` | string | (stable) The entity ID. Tags: `entity-id` | |
| `instantiates` | record | (stable) Relationship field that contains all `instantiates`-relationships as nested fields.Opposite direction: `instance_of`**Relationships:**`string[] dt.entity.custom_device` | |
| `lifetime` | timeframe | (stable) A complex record that contains two number fields start and end representing the timestamps of the entity being seen for the first time and for the last time. DQL datatype Duration. | |
| `managementZones` | array | (stable) Managment zones this entity belongs to. | `Cloud: Google` |
| `oneAgentCustomHostName` | string | (stable) The custom name defined in OneAgent config. | |
| `pluginsRunning` | array | (stable) A pluginsRunning property. | |
| `runs` | record | (stable) Relationship field that contains all `runs`-relationships as nested fields.Opposite direction: `runs_on`**Relationships:**`string[] dt.entity.service` | |
| `softwareTechnologies` | array | (stable) A collection of software technologies relevant for given entity. It can describe role of given entity, but also includes supplementary technologies used, such as known third party libraries. Each technology is a triplet of type, edition and version. | `type:DOTNET,edition:.NET Framework,version:4.8.9139.0`; `type:KUBERNETES,edition:worker,version:null` |
| `tags` | string[] | (experimental) A string array containing all string representations of tags that are assigned to the entity. This includes manual tags and auto tags. The string represention contains Context, Key and Value. | `['[context]key:value', 'key:value', 'value']` |

## Datastore

Fields used for dt.entity.datastore.

### Datastore fields

| Attribute | Type | Description | Examples |
| --- | --- | --- | --- |
| `awsNameTag` | string | (deprecated) AWS name tag. | |
| `belongs_to` | record | (stable) Relationship field that contains all `belongs_to`-relationships as nested fields.Opposite direction: `contains`**Relationships:**`string[] dt.entity.hypervisor``string[] dt.entity.virtualmachine``string[] dt.entity.vmware_datacenter` | |
| `boshName` | string | (stable) Name constructed from BOSH vcap metadata in form of name/id. | `mysql/fa96ff4c-8290-47ef-80c1-bbca9b4c699d` |
| `customIconPath` | string | (stable) A custom icon property. | |
| `datastoreFreeSpace` | long | (experimental) A datastoreFreeSpace property. | `42` |
| `datastoreTotalSpace` | long | (experimental) A datastoreTotalSpace property. | `42` |
| `datastoreUrl` | string | (stable) A datastoreUrl property. | |
| `entity.conditional_name` | string | (resource) (stable) The entity name as defined by conditional naming rules. This name will be calculated based on a rules on the cluster side. | `Cl-Prod1 Ser-1` |
| `entity.customized_name` | string | (resource) (stable) The entity name as defined in the entity settings screen. This name is statically defined by the user for a particular entity. | `Host 1234` |
| `entity.detected_name` | string | (resource) (stable) The entity name as detected by Dynatrace or defined by the data source of the entity. Depending on the entity type this can involve different heuristics. | `ip-10-100-200-5.eu-west-1.compute.internal` |
| `entity.name` | string | (resource) (stable) All entities have an entity.name field. The following fields will be considered in order to determine the value: `entity.customized_name`, `entity.conditional_name`, `entity.detected_name`. | `easyTravel` |
| `entity.type` | string | (resource) (stable) The entity type. | `host`; `service` |
| `gcpZone` | string | (stable) GCP zone, retrieved from instance metadata service. | |
| `icon` | string | (stable) An icon property. | |
| `id` | string | (stable) The entity ID. Tags: `entity-id` | |
| `lifetime` | timeframe | (stable) A complex record that contains two number fields start and end representing the timestamps of the entity being seen for the first time and for the last time. DQL datatype Duration. | |
| `oneAgentCustomHostName` | string | (stable) The custom name defined in OneAgent config. | |
| `tags` | string[] | (experimental) A string array containing all string representations of tags that are assigned to the entity. This includes manual tags and auto tags. The string represention contains Context, Key and Value. | `['[context]key:value', 'key:value', 'value']` |

## Device application method

Discontinued entity type for RUM mobile and custom user actions. Only used by Dynatrace classic's problem analysis and root cause detection.

### Device application method fields

| Attribute | Type | Description | Examples |
| --- | --- | --- | --- |
| `belongs_to` | record | (stable) Relationship field that contains all `belongs_to`-relationships as nested fields.Opposite direction: `contains`**Relationships:**`string dt.entity.custom_application``string dt.entity.device_application_method_group``string dt.entity.mobile_application` | |
| `customIconPath` | string | (stable) A custom icon property. | |
| `entity.name` | string | (resource) (stable) All entities have an entity.name field. The following fields will be considered in order to determine the value: `entity.customized_name`, `entity.conditional_name`, `entity.detected_name`. | `easyTravel` |
| `entity.type` | string | (resource) (stable) The entity type. | `host`; `service` |
| `id` | string | (stable) The entity ID. Tags: `entity-id` | |
| `lifetime` | timeframe | (stable) A complex record that contains two number fields start and end representing the timestamps of the entity being seen for the first time and for the last time. DQL datatype Duration. | |
| `tags` | string[] | (experimental) A string array containing all string representations of tags that are assigned to the entity. This includes manual tags and auto tags. The string represention contains Context, Key and Value. | `['[context]key:value', 'key:value', 'value']` |

## Device application method group

Discontinued entity type for grouping device_application_method entities. Only used by Dynatrace classic's problem analysis and root cause detection.

### Device application method group fields

| Attribute | Type | Description | Examples |
| --- | --- | --- | --- |
| `contains` | record | (stable) Relationship field that contains all `contains`-relationships as nested fields.Opposite direction: `belongs_to`**Relationships:**`string[] dt.entity.device_application_method` | |
| `customIconPath` | string | (stable) A custom icon property. | |
| `entity.name` | string | (resource) (stable) All entities have an entity.name field. The following fields will be considered in order to determine the value: `entity.customized_name`, `entity.conditional_name`, `entity.detected_name`. | `easyTravel` |
| `entity.type` | string | (resource) (stable) The entity type. | `host`; `service` |
| `group_of` | record | (stable) Relationship field that contains all `group_of`-relationships as nested fields.Opposite direction: `groups`**Relationships:**`string dt.entity.custom_application``string dt.entity.mobile_application` | |
| `id` | string | (stable) The entity ID. Tags: `entity-id` | |
| `lifetime` | timeframe | (stable) A complex record that contains two number fields start and end representing the timestamps of the entity being seen for the first time and for the last time. DQL datatype Duration. | |
| `tags` | string[] | (experimental) A string array containing all string representations of tags that are assigned to the entity. This includes manual tags and auto tags. The string represention contains Context, Key and Value. | `['[context]key:value', 'key:value', 'value']` |

## Disk

Fields used for dt.entity.disk.

### Disk fields

| Attribute | Type | Description | Examples |
| --- | --- | --- | --- |
| `belongs_to` | record | (stable) Relationship field that contains all `belongs_to`-relationships as nested fields.Opposite direction: `contains`**Relationships:**`string dt.entity.host` | |
| `contains` | record | (stable) Relationship field that contains all `contains`-relationships as nested fields.Opposite direction: `belongs_to`**Relationships:**`string[] dt.entity.ebs_volume` | |
| `customIconPath` | string | (stable) A custom icon property. | |
| `entity.customized_name` | string | (resource) (stable) The entity name as defined in the entity settings screen. This name is statically defined by the user for a particular entity. | `Host 1234` |
| `entity.detected_name` | string | (resource) (stable) The entity name as detected by Dynatrace or defined by the data source of the entity. Depending on the entity type this can involve different heuristics. | `ip-10-100-200-5.eu-west-1.compute.internal` |
| `entity.name` | string | (resource) (stable) All entities have an entity.name field. The following fields will be considered in order to determine the value: `entity.customized_name`, `entity.conditional_name`, `entity.detected_name`. | `easyTravel` |
| `entity.type` | string | (resource) (stable) The entity type. | `host`; `service` |
| `id` | string | (stable) The entity ID. Tags: `entity-id` | |
| `lifetime` | timeframe | (stable) A complex record that contains two number fields start and end representing the timestamps of the entity being seen for the first time and for the last time. DQL datatype Duration. | |
| `remoteDiskId` | long | (stable) Unique identifier of remote disk | `0`; `16864135562327138441`; `18446744073709551615` |
| `tags` | string[] | (experimental) A string array containing all string representations of tags that are assigned to the entity. This includes manual tags and auto tags. The string represention contains Context, Key and Value. | `['[context]key:value', 'key:value', 'value']` |

## Environment

Fields used for dt.entity.environment.

### Environment fields

| Attribute | Type | Description | Examples |
| --- | --- | --- | --- |
| `awsNameTag` | string | (deprecated) AWS name tag. | |
| `boshName` | string | (stable) Name constructed from BOSH vcap metadata in form of name/id. | `mysql/fa96ff4c-8290-47ef-80c1-bbca9b4c699d` |
| `customIconPath` | string | (stable) A custom icon property. | |
| `entity.conditional_name` | string | (resource) (stable) The entity name as defined by conditional naming rules. This name will be calculated based on a rules on the cluster side. | `Cl-Prod1 Ser-1` |
| `entity.customized_name` | string | (resource) (stable) The entity name as defined in the entity settings screen. This name is statically defined by the user for a particular entity. | `Host 1234` |
| `entity.detected_name` | string | (resource) (stable) The entity name as detected by Dynatrace or defined by the data source of the entity. Depending on the entity type this can involve different heuristics. | `ip-10-100-200-5.eu-west-1.compute.internal` |
| `entity.name` | string | (resource) (stable) All entities have an entity.name field. The following fields will be considered in order to determine the value: `entity.customized_name`, `entity.conditional_name`, `entity.detected_name`. | `easyTravel` |
| `entity.type` | string | (resource) (stable) The entity type. | `host`; `service` |
| `gcpZone` | string | (stable) GCP zone, retrieved from instance metadata service. | |
| `icon` | string | (stable) An icon property. | |
| `id` | string | (stable) The entity ID. Tags: `entity-id` | |
| `lifetime` | timeframe | (stable) A complex record that contains two number fields start and end representing the timestamps of the entity being seen for the first time and for the last time. DQL datatype Duration. | |
| `oneAgentCustomHostName` | string | (stable) The custom name defined in OneAgent config. | |
| `tags` | string[] | (experimental) A string array containing all string representations of tags that are assigned to the entity. This includes manual tags and auto tags. The string represention contains Context, Key and Value. | `['[context]key:value', 'key:value', 'value']` |

## External Synthetic test

Fields used for dt.entity.external_synthetic_test.

### External Synthetic test fields

| Attribute | Type | Description | Examples |
| --- | --- | --- | --- |
| `assignedLocations` | array | (experimental) A list of assigned locations. | `['SYNTHETIC_LOCATION-22AAF80F0E2CAF4B', 'SYNTHETIC_LOCATION-0000000000000064']` |
| `contains` | record | (stable) Relationship field that contains all `contains`-relationships as nested fields.Opposite direction: `belongs_to`**Relationships:**`string[] dt.entity.external_synthetic_test_step` | |
| `createdBy` | string | (experimental) A string identifying the creator. | `jane.doe@dynatrace.com` |
| `customIconPath` | string | (stable) A custom icon property. | |
| `entity.name` | string | (resource) (stable) All entities have an entity.name field. The following fields will be considered in order to determine the value: `entity.customized_name`, `entity.conditional_name`, `entity.detected_name`. | `Workflow test` |
| `entity.type` | string | (resource) (stable) The entity type. | `EXTERNAL_SYNTHETIC_TEST` |
| `externalSyntheticTestSubtype` | string | (experimental) The subtype of a third-party Synthetic monitor. | `customType` |
| `id` | string | (stable) The entity ID. Tags: `entity-id` | `EXTERNAL_SYNTHETIC_TEST-AB02C9D0A9E18B99` |
| `isEnabled` | boolean | (stable) If false, the corresponding entity is disabled. | `true` |
| `lastExecutionTimestamp` | long | (experimental) the timestamp of the latest execution. | `42` |
| `lastModificationSource` | string | (experimental) The source of the latest modification operation. | `webui`; `rest` |
| `lastModifiedBy` | string | (experimental) Identifies the one who made the latest modification. | `jane.doe@dynatrace.com` |
| `lifetime` | timeframe | (stable) A complex record that contains two number fields start and end representing the timestamps of the entity being seen for the first time and for the last time. DQL datatype Duration. | |
| `modificationTimestamp` | long | (experimental) The timestamp of the latest modification. | `42` |
| `monitors` | record | (stable) Relationship field that contains all `monitors`-relationships as nested fields.Opposite direction: `monitored_by`**Relationships:**`string[] dt.entity.application` | |
| `runs_on` | record | (stable) Relationship field that contains all `runs_on`-relationships as nested fields.Opposite direction: `runs`**Relationships:**`string[] dt.entity.synthetic_location` | |
| `steps` | array | (experimental) A list of steps. | `['EXTERNAL_SYNTHETIC_TEST_STEP-E3B7B18230E88471', 'EXTERNAL_SYNTHETIC_TEST_STEP-E3B7B18230E88488']` |
| `syntheticMonitorFrequency` | long | (experimental) The frequency of a Synthetic monitor in minutes. | `5` |
| `tags` | string[] | (experimental) A string array containing all string representations of tags that are assigned to the entity. This includes manual tags and auto tags. The string represention contains Context, Key and Value. | `['[context]key:value', 'key:value', 'value']` |

## External Synthetic test step

Fields used for dt.entity.external_synthetic_test_step.

### External Synthetic test step fields

| Attribute | Type | Description | Examples |
| --- | --- | --- | --- |
| `belongs_to` | record | (stable) Relationship field that contains all `belongs_to`-relationships as nested fields.Opposite direction: `contains`**Relationships:**`string dt.entity.external_synthetic_test` | |
| `customIconPath` | string | (stable) A custom icon property. | |
| `entity.name` | string | (resource) (stable) All entities have an entity.name field. The following fields will be considered in order to determine the value: `entity.customized_name`, `entity.conditional_name`, `entity.detected_name`. | `easyTravel` |
| `entity.type` | string | (resource) (stable) The entity type. | `host`; `service` |
| `id` | string | (stable) The entity ID. Tags: `entity-id` | |
| `lifetime` | timeframe | (stable) A complex record that contains two number fields start and end representing the timestamps of the entity being seen for the first time and for the last time. DQL datatype Duration. | |
| `tags` | string[] | (experimental) A string array containing all string representations of tags that are assigned to the entity. This includes manual tags and auto tags. The string represention contains Context, Key and Value. | `['[context]key:value', 'key:value', 'value']` |

## GCP Zone (Classic)

### Query

Query entities in Grail.

```dql
fetch dt.entity.gcp_zone
| fieldsadd contains, entity.detected_name, entity.name, entity.type, icon, id, lifetime, tags
```

### GCP Zone fields

| Attribute | Type | Description | Examples |
| --- | --- | --- | --- |
| `contains` | record | (stable) Relationship field that contains all `contains`-relationships as nested fields.Opposite direction: `belongs_to`**Relationships:**`string[] dt.entity.google_compute_engine``string[] dt.entity.host` | |
| `customIconPath` | string | (stable) A custom icon property. | |
| `entity.conditional_name` | string | (resource) (stable) The entity name as defined by conditional naming rules. This name will be calculated based on a rules on the cluster side. | `Cl-Prod1 Ser-1` |
| `entity.customized_name` | string | (resource) (stable) The entity name as defined in the entity settings screen. This name is statically defined by the user for a particular entity. | `Host 1234` |
| `entity.detected_name` | string | (resource) (stable) The entity name as detected by Dynatrace or defined by the data source of the entity. Depending on the entity type this can involve different heuristics. | `ip-10-100-200-5.eu-west-1.compute.internal` |
| `entity.name` | string | (resource) (stable) All entities have an entity.name field. The following fields will be considered in order to determine the value: `entity.customized_name`, `entity.conditional_name`, `entity.detected_name`. | `easyTravel` |
| `entity.type` | string | (resource) (stable) The entity type. | `host`; `service` |
| `icon` | string | (stable) An icon property. | |
| `id` | string | (stable) The entity ID. Tags: `entity-id` | |
| `lifetime` | timeframe | (stable) A complex record that contains two number fields start and end representing the timestamps of the entity being seen for the first time and for the last time. DQL datatype Duration. | |
| `oneAgentCustomHostName` | string | (stable) The custom name defined in OneAgent config. | |
| `tags` | string[] | (experimental) A string array containing all string representations of tags that are assigned to the entity. This includes manual tags and auto tags. The string represention contains Context, Key and Value. | `['[context]key:value', 'key:value', 'value']` |

## Geoloc Site

Fields used for dt.entity.geoloc_site.

### Geoloc Site fields

| Attribute | Type | Description | Examples |
| --- | --- | --- | --- |
| `awsNameTag` | string | (deprecated) AWS name tag. | |
| `boshName` | string | (stable) Name constructed from BOSH vcap metadata in form of name/id. | `mysql/fa96ff4c-8290-47ef-80c1-bbca9b4c699d` |
| `contains` | record | (stable) Relationship field that contains all `contains`-relationships as nested fields.Opposite direction: `belongs_to`**Relationships:**`string[] dt.entity.host` | |
| `customIconPath` | string | (stable) A custom icon property. | |
| `entity.conditional_name` | string | (resource) (stable) The entity name as defined by conditional naming rules. This name will be calculated based on a rules on the cluster side. | `Cl-Prod1 Ser-1` |
| `entity.customized_name` | string | (resource) (stable) The entity name as defined in the entity settings screen. This name is statically defined by the user for a particular entity. | `Host 1234` |
| `entity.detected_name` | string | (resource) (stable) The entity name as detected by Dynatrace or defined by the data source of the entity. Depending on the entity type this can involve different heuristics. | `ip-10-100-200-5.eu-west-1.compute.internal` |
| `entity.name` | string | (resource) (stable) All entities have an entity.name field. The following fields will be considered in order to determine the value: `entity.customized_name`, `entity.conditional_name`, `entity.detected_name`. | `easyTravel` |
| `entity.type` | string | (resource) (stable) The entity type. | `host`; `service` |
| `gcpZone` | string | (stable) GCP zone, retrieved from instance metadata service. | |
| `icon` | string | (stable) An icon property. | |
| `id` | string | (stable) The entity ID. Tags: `entity-id` | |
| `lifetime` | timeframe | (stable) A complex record that contains two number fields start and end representing the timestamps of the entity being seen for the first time and for the last time. DQL datatype Duration. | |
| `oneAgentCustomHostName` | string | (stable) The custom name defined in OneAgent config. | |
| `tags` | string[] | (experimental) A string array containing all string representations of tags that are assigned to the entity. This includes manual tags and auto tags. The string represention contains Context, Key and Value. | `['[context]key:value', 'key:value', 'value']` |

## Geolocation

Discontinued entity type for geolocations. Only used by Dynatrace classic's problem analysis and root cause detection.

### Geolocation fields

| Attribute | Type | Description | Examples |
| --- | --- | --- | --- |
| `child_of` | record | (stable) Relationship field that contains all `child_of`-relationships as nested fields.Opposite direction: `parent_of`**Relationships:**`string dt.entity.geolocation` | |
| `customIconPath` | string | (stable) A custom icon property. | |
| `entity.name` | string | (resource) (stable) All entities have an entity.name field. The following fields will be considered in order to determine the value: `entity.customized_name`, `entity.conditional_name`, `entity.detected_name`. | `easyTravel` |
| `entity.type` | string | (resource) (stable) The entity type. | `host`; `service` |
| `geolocationType` | string | (stable) Geolocation entities are hierarchical structured into continent, country, region and city. | `CITY` |
| `id` | string | (stable) The entity ID. Tags: `entity-id` | |
| `latitude` | double | (stable) Decimal latitude of a city geolocation. | `48.3074` |
| `lifetime` | timeframe | (stable) A complex record that contains two number fields start and end representing the timestamps of the entity being seen for the first time and for the last time. DQL datatype Duration. | |
| `longitude` | double | (stable) Decimal longitude of a city geolocation. | `14.285` |
| `parent_of` | record | (stable) Relationship field that contains all `parent_of`-relationships as nested fields.Opposite direction: `child_of`**Relationships:**`string[] dt.entity.geolocation` | |
| `tags` | string[] | (experimental) A string array containing all string representations of tags that are assigned to the entity. This includes manual tags and auto tags. The string represention contains Context, Key and Value. | `['[context]key:value', 'key:value', 'value']` |

## Google AlloyDB Database

### Query

Query entities in Grail.

```dql
fetch `dt.entity.cloud:gcp:alloydb_database`
| fieldsadd gcp.resource.name=entity.name, entity.type, icon, id, managementZones
| fieldsadd gcp.alloydb_database.project_id = project_id, gcp.alloydb_database.location = location, gcp.alloydb_database.instance_id = instance_id, gcp.alloydb_database.cluster_id = cluster_id, gcp.alloydb_database.database = database
```

### Google AlloyDB Database fields

| Attribute | Type | Description | Examples |
| --- | --- | --- | --- |
| `child_of` | record | (stable) Relationship field that contains all `child_of`-relationships as nested fields.Opposite direction: `parent_of`**Relationships:**`string dt.entity.cloud:gcp:project` | |
| `cluster_id` | string | (stable) The identifier of the cluster. | `test-autopilot-cluster` |
| `customIconPath` | string | (stable) A custom icon property. | |
| `database` | string | (stable) The name of the database. | `mna-deleteme` |
| `icon` | string | (stable) An icon property. | |
| `id` | string | (stable) The entity ID. Tags: `entity-id` | |
| `instance_id` | string | (stable) The numeric VM instance identifier assigned by Compute Engine. | `4043249715513101616`; `6807016761191161008` |
| `location` | string | (stable) The zone or region for the autoscaler | `us-central1` |
| `managementZones` | array | (stable) Managment zones this entity belongs to. | `Cloud: Google` |
| `project_id` | string | (stable) The identifier of the GCP project associated with this resource. | `my-gcp-project-id` |

## Google AlloyDB instance

### Query

Query entities in Grail.

```dql
fetch `dt.entity.cloud:gcp:alloydb_instance`
| fieldsadd gcp.resource.name=entity.name, entity.type, icon, id, managementZones
| fieldsadd gcp.alloydb_instance.project_id = project_id, gcp.alloydb_instance.location = location, gcp.alloydb_instance.instance_id = instance_id, gcp.alloydb_database.cluster_id = cluster_id
```

### Google AlloyDB instance fields

| Attribute | Type | Description | Examples |
| --- | --- | --- | --- |
| `child_of` | record | (stable) Relationship field that contains all `child_of`-relationships as nested fields.Opposite direction: `parent_of`**Relationships:**`string dt.entity.cloud:gcp:project` | |
| `cluster_id` | string | (stable) The identifier of the cluster. | `test-autopilot-cluster` |
| `customIconPath` | string | (stable) A custom icon property. | |
| `icon` | string | (stable) An icon property. | |
| `id` | string | (stable) The entity ID. Tags: `entity-id` | |
| `instance_id` | string | (stable) The numeric VM instance identifier assigned by Compute Engine. | `4043249715513101616`; `6807016761191161008` |
| `location` | string | (stable) The zone or region for the autoscaler | `us-central1` |
| `managementZones` | array | (stable) Managment zones this entity belongs to. | `Cloud: Google` |
| `project_id` | string | (stable) The identifier of the GCP project associated with this resource. | `my-gcp-project-id` |

## Google Apigee proxy

### Query

Query entities in Grail.

```dql
fetch `dt.entity.cloud:gcp:apigee_proxy`
| fieldsadd gcp.resource.name=entity.name, entity.type, icon, id, managementZones
| fieldsadd gcp.apigee_proxy.project_id = project_id, gcp.apigee_proxy.location = location, gcp.apigee_proxy.org = org, gcp.apigee_proxy.env = env, gcp.apigee_proxy.proxy_name = proxy_name
```

### Google Apigee proxy fields

| Attribute | Type | Description | Examples |
| --- | --- | --- | --- |
| `child_of` | record | (stable) Relationship field that contains all `child_of`-relationships as nested fields.Opposite direction: `parent_of`**Relationships:**`string dt.entity.cloud:gcp:project` | |
| `customIconPath` | string | (stable) A custom icon property. | |
| `env` | string | (stable) Runtime execution context for the proxies in an organization in an Google Apigee account. | |
| `icon` | string | (stable) An icon property. | |
| `id` | string | (stable) The entity ID. Tags: `entity-id` | |
| `location` | string | (stable) The zone or region for the autoscaler | `us-central1` |
| `managementZones` | array | (stable) Managment zones this entity belongs to. | `Cloud: Google` |
| `org` | string | (stable) Container for all the objects in an Google Apigee account. | |
| `project_id` | string | (stable) The identifier of the GCP project associated with this resource. | `my-gcp-project-id` |
| `proxy_name` | string | (stable) The name of Apigee proxy deployed to the environment. | |

## Google Apigee target

### Query

Query entities in Grail.

```dql
fetch `dt.entity.cloud:gcp:apigee_target`
| fieldsadd gcp.resource.name=entity.name, entity.type, icon, id, managementZones
| fieldsadd gcp.apigee_target.project_id = project_id, gcp.apigee_target.location = location, gcp.apigee_target.org = org, gcp.apigee_target.env = env, gcp.apigee_target.proxy_name = proxy_name, gcp.apigee_target.endpoint = endpoint
```

### Google Apigee target fields

| Attribute | Type | Description | Examples |
| --- | --- | --- | --- |
| `child_of` | record | (stable) Relationship field that contains all `child_of`-relationships as nested fields.Opposite direction: `parent_of`**Relationships:**`string dt.entity.cloud:gcp:project` | |
| `customIconPath` | string | (stable) A custom icon property. | |
| `endpoint` | string | (stable) Statically defined hostnames or target servers in an Google Apigee account. | |
| `env` | string | (stable) Runtime execution context for the proxies in an organization in an Google Apigee account. | |
| `icon` | string | (stable) An icon property. | |
| `id` | string | (stable) The entity ID. Tags: `entity-id` | |
| `location` | string | (stable) The zone or region for the autoscaler | `us-central1` |
| `managementZones` | array | (stable) Managment zones this entity belongs to. | `Cloud: Google` |
| `org` | string | (stable) Container for all the objects in an Google Apigee account. | |
| `project_id` | string | (stable) The identifier of the GCP project associated with this resource. | `my-gcp-project-id` |
| `proxy_name` | string | (stable) The name of Apigee proxy deployed to the environment. | |

## Google App Engine application

### Query

Query entities in Grail.

```dql
fetch `dt.entity.cloud:gcp:gae_app`
| fieldsadd gcp.resource.name=entity.name, entity.type, icon, id, managementZones
| fieldsadd gcp.zone = zone, gcp.gae_app.version_id = version_id, gcp.gae_app.module_id = module_id, gcp.gae_app.project_id = project_id
```

### Google App Engine application fields

| Attribute | Type | Description | Examples |
| --- | --- | --- | --- |
| `child_of` | record | (stable) Relationship field that contains all `child_of`-relationships as nested fields.Opposite direction: `parent_of`**Relationships:**`string dt.entity.cloud:gcp:project` | |
| `customIconPath` | string | (stable) A custom icon property. | |
| `icon` | string | (stable) An icon property. | |
| `id` | string | (stable) The entity ID. Tags: `entity-id` | |
| `lifetime` | timeframe | (stable) A complex record that contains two number fields start and end representing the timestamps of the entity being seen for the first time and for the last time. DQL datatype Duration. | |
| `managementZones` | array | (stable) Managment zones this entity belongs to. | `Cloud: Google` |
| `module_id` | string | (stable) The service/module name. | `default` |
| `project_id` | string | (stable) The identifier of the GCP project associated with this resource. | `my-gcp-project-id` |
| `version_id` | string | (stable) The version name. | `20210527t141714`; `20231220t210134` |
| `zone` | string | (stable) The GAE zone where the application is running. | `asia-south1-4`; `us12` |

## Google Autoscaler

### Query

Query entities in Grail.

```dql
fetch `dt.entity.cloud:gcp:autoscaler`
| fieldsadd gcp.resource.name=entity.name, entity.type, icon, id, managementZones
| fieldsadd gcp.region = location, gcp.autoscaler.autoscaler_id = autoscaler_id, gcp.autoscaler.autoscaler_name = autoscaler_name, gcp.autoscaler.project_id = project_id
```

### Google Autoscaler fields

| Attribute | Type | Description | Examples |
| --- | --- | --- | --- |
| `autoscaler_id` | string | (stable) The identifier for the autoscaler. | `9119968825502707496` |
| `autoscaler_name` | string | (stable) The name of the autoscaler. | `bcd-uscentral1-ymc--streaming--connector` |
| `child_of` | record | (stable) Relationship field that contains all `child_of`-relationships as nested fields.Opposite direction: `parent_of`**Relationships:**`string dt.entity.cloud:gcp:project` | |
| `customIconPath` | string | (stable) A custom icon property. | |
| `icon` | string | (stable) An icon property. | |
| `id` | string | (stable) The entity ID. Tags: `entity-id` | |
| `lifetime` | timeframe | (stable) A complex record that contains two number fields start and end representing the timestamps of the entity being seen for the first time and for the last time. DQL datatype Duration. | |
| `location` | string | (stable) The zone or region for the autoscaler | `us-central1` |
| `managementZones` | array | (stable) Managment zones this entity belongs to. | `Cloud: Google` |
| `project_id` | string | (stable) The identifier of the GCP project associated with this resource. | `my-gcp-project-id` |

## Google BigQuery BI Engine Model

### Query

Query entities in Grail.

```dql
fetch `dt.entity.cloud:gcp:bigquery_biengine_model`
| fieldsadd gcp.resource.name=entity.name, entity.type, icon, id, managementZones
| fieldsadd gcp.bigquery_biengine_model.project_id = project_id, gcp.bigquery_biengine_model.location = location, gcp.bigquery_biengine_model.model_id = model_id
```

### Google BigQuery BI Engine Model fields

| Attribute | Type | Description | Examples |
| --- | --- | --- | --- |
| `child_of` | record | (stable) Relationship field that contains all `child_of`-relationships as nested fields.Opposite direction: `parent_of`**Relationships:**`string dt.entity.cloud:gcp:project` | |
| `customIconPath` | string | (stable) A custom icon property. | |
| `icon` | string | (stable) An icon property. | |
| `id` | string | (stable) The entity ID. Tags: `entity-id` | |
| `location` | string | (stable) The zone or region for the autoscaler | `us-central1` |
| `managementZones` | array | (stable) Managment zones this entity belongs to. | `Cloud: Google` |
| `model_id` | string | (stable) The identifier of the BI model. | |
| `project_id` | string | (stable) The identifier of the GCP project associated with this resource. | `my-gcp-project-id` |

## Google Bigtable Cluster

### Query

Query entities in Grail.

```dql
fetch `dt.entity.cloud:gcp:bigtable_cluster`
| fieldsadd gcp.resource.name=entity.name, entity.type, icon, id, managementZones
| fieldsadd gcp.bigtable_cluster.project_id = project_id, gcp.bigtable_cluster.zone = zone, gcp.bigtable_cluster.instance = instance, gcp.bigtable_cluster.cluster = cluster
```

### Google Bigtable Cluster fields

| Attribute | Type | Description | Examples |
| --- | --- | --- | --- |
| `child_of` | record | (stable) Relationship field that contains all `child_of`-relationships as nested fields.Opposite direction: `parent_of`**Relationships:**`string dt.entity.cloud:gcp:project` | |
| `cluster` | string | (stable) The identifier of the BigTable cluster. | `test-autopilot-cluster` |
| `customIconPath` | string | (stable) A custom icon property. | |
| `icon` | string | (stable) An icon property. | |
| `id` | string | (stable) The entity ID. Tags: `entity-id` | |
| `instance` | string | (stable) The identifier of a BigTable instance. | `4043249715513101616`; `6807016761191161008` |
| `managementZones` | array | (stable) Managment zones this entity belongs to. | `Cloud: Google` |
| `project_id` | string | (stable) The identifier of the GCP project associated with this resource. | `my-gcp-project-id` |
| `zone` | string | (stable) The GAE zone where the application is running. | `asia-south1-4`; `us12` |

## Google Bigtable table

### Query

Query entities in Grail.

```dql
fetch `dt.entity.cloud:gcp:bigtable_table`
| fieldsadd gcp.resource.name=entity.name, entity.type, icon, id, managementZones
| fieldsadd gcp.bigtable_table.project_id = project_id, gcp.bigtable_table.zone = zone, gcp.bigtable_table.instance = instance, gcp.bigtable_table.cluster = cluster, gcp.bigtable_table.table = table
```

### Google Bigtable table fields

| Attribute | Type | Description | Examples |
| --- | --- | --- | --- |
| `child_of` | record | (stable) Relationship field that contains all `child_of`-relationships as nested fields.Opposite direction: `parent_of`**Relationships:**`string dt.entity.cloud:gcp:project` | |
| `cluster` | string | (stable) The identifier of the BigTable cluster. | `test-autopilot-cluster` |
| `customIconPath` | string | (stable) A custom icon property. | |
| `icon` | string | (stable) An icon property. | |
| `id` | string | (stable) The entity ID. Tags: `entity-id` | |
| `instance` | string | (stable) The identifier of a BigTable instance. | `4043249715513101616`; `6807016761191161008` |
| `managementZones` | array | (stable) Managment zones this entity belongs to. | `Cloud: Google` |
| `project_id` | string | (stable) The identifier of the GCP project associated with this resource. | `my-gcp-project-id` |
| `table` | string | (stable) The name of the BitgTable table. | |
| `zone` | string | (stable) The GAE zone where the application is running. | `asia-south1-4`; `us12` |

## Google Cloud Composer environment

### Query

Query entities in Grail.

```dql
fetch `dt.entity.cloud:gcp:cloud_composer_environment`
| fieldsadd gcp.resource.name=entity.name, entity.type, icon, id, managementZones
| fieldsadd gcp.cloud_composer_environment.project_id = project_id, gcp.cloud_composer_environment.region = region, gcp.cloud_composer_environment.environment_name = environment_name
```

### Google Cloud Composer environment fields

| Attribute | Type | Description | Examples |
| --- | --- | --- | --- |
| `child_of` | record | (stable) Relationship field that contains all `child_of`-relationships as nested fields.Opposite direction: `parent_of`**Relationships:**`string dt.entity.cloud:gcp:project` | |
| `customIconPath` | string | (stable) A custom icon property. | |
| `environment_name` | string | (stable) The user-specified Cloud Composer environment name. | |
| `icon` | string | (stable) An icon property. | |
| `id` | string | (stable) The entity ID. Tags: `entity-id` | |
| `managementZones` | array | (stable) Managment zones this entity belongs to. | `Cloud: Google` |
| `project_id` | string | (stable) The identifier of the GCP project associated with this resource. | `my-gcp-project-id` |
| `region` | string | (stable) The region in which the function is running. | |

## Google Cloud Function

### Query

Query entities in Grail.

```dql
fetch `dt.entity.cloud:gcp:cloud_function`
| fieldsAdd gcp.resource.name=entity.name, entity.type, icon, id, managementZones
| fieldsAdd gcp.project.id = project_id, gcp.cloud_function.function_name = function_name, gcp.cloud_function.region = region, gcp.cloud_function.resource_name = resource_name, gcp.cloud_function.project_id = project_id
```

### Google Cloud Function fields

| Attribute | Type | Description | Examples |
| --- | --- | --- | --- |
| `child_of` | record | (stable) Relationship field that contains all `child_of`-relationships as nested fields.Opposite direction: `parent_of`**Relationships:**`string dt.entity.cloud:gcp:project` | |
| `customIconPath` | string | (stable) A custom icon property. | |
| `function_name` | string | (stable) The short function name. | |
| `icon` | string | (stable) An icon property. | |
| `id` | string | (stable) The entity ID. Tags: `entity-id` | |
| `lifetime` | timeframe | (stable) A complex record that contains two number fields start and end representing the timestamps of the entity being seen for the first time and for the last time. DQL datatype Duration. | |
| `managementZones` | array | (stable) Managment zones this entity belongs to. | `Cloud: Google` |
| `project_id` | string | (stable) The identifier of the GCP project associated with this resource. | `my-gcp-project-id` |
| `region` | string | (stable) The region in which the function is running. | |

## Google Cloud Interconnect

### Query

Query entities in Grail.

```dql
fetch `dt.entity.cloud:gcp:interconnect`
| fieldsadd gcp.resource.name=entity.name, entity.type, icon, id, managementZones
| fieldsadd gcp.interconnect.project_id = project_id, gcp.interconnect.interconnect_id = interconnect_id
```

### Google Cloud Interconnect fields

| Attribute | Type | Description | Examples |
| --- | --- | --- | --- |
| `child_of` | record | (stable) Relationship field that contains all `child_of`-relationships as nested fields.Opposite direction: `parent_of`**Relationships:**`string dt.entity.cloud:gcp:project` | |
| `customIconPath` | string | (stable) A custom icon property. | |
| `icon` | string | (stable) An icon property. | |
| `id` | string | (stable) The entity ID. Tags: `entity-id` | |
| `interconnect_id` | string | (stable) The identifier of the Google Cloud Interconnect resource. | |
| `managementZones` | array | (stable) Managment zones this entity belongs to. | `Cloud: Google` |
| `project_id` | string | (stable) The identifier of the GCP project associated with this resource. | `my-gcp-project-id` |

## Google Cloud Interconnect attachment

### Query

Query entities in Grail.

```dql
fetch `dt.entity.cloud:gcp:interconnect_attachment`
| fieldsadd gcp.resource.name=entity.name, entity.type, icon, id, managementZones
| fieldsadd gcp.interconnect_attachment.project_id = project_id, gcp.interconnect_attachment.region = region, gcp.interconnect_attachment.attachment_id = attachment_id, gcp.interconnect_attachment.interconnect_id = interconnect_id, gcp.interconnect_attachment.interconnect_project = interconnect_project
```

### Google Cloud Interconnect attachment fields

| Attribute | Type | Description | Examples |
| --- | --- | --- | --- |
| `attachment_id` | string | (stable) The unique identifier of the Google Cloud attachment. | |
| `child_of` | record | (stable) Relationship field that contains all `child_of`-relationships as nested fields.Opposite direction: `parent_of`**Relationships:**`string dt.entity.cloud:gcp:project` | |
| `customIconPath` | string | (stable) A custom icon property. | |
| `icon` | string | (stable) An icon property. | |
| `id` | string | (stable) The entity ID. Tags: `entity-id` | |
| `interconnect_id` | string | (stable) The identifier of the Google Cloud Interconnect resource. | |
| `interconnect_project` | string | (stable) The name of the project that owns the interconnect that the attachment connects to. | |
| `managementZones` | array | (stable) Managment zones this entity belongs to. | `Cloud: Google` |
| `project_id` | string | (stable) The identifier of the GCP project associated with this resource. | `my-gcp-project-id` |
| `region` | string | (stable) The region in which the function is running. | |

## Google Cloud NAT gateway

### Query

Query entities in Grail.

```dql
fetch `dt.entity.cloud:gcp:nat_gateway`
| fieldsadd gcp.resource.name=entity.name, entity.type, icon, id, managementZones
| fieldsadd gcp.nat_gateway.region = region, gcp.nat_gateway.gateway_name = gateway_name, gcp.nat_gateway.project_id = project_id, gcp.nat_gateway.router_id = router_id
```

### Google Cloud NAT gateway fields

| Attribute | Type | Description | Examples |
| --- | --- | --- | --- |
| `child_of` | record | (stable) Relationship field that contains all `child_of`-relationships as nested fields.Opposite direction: `parent_of`**Relationships:**`string dt.entity.cloud:gcp:project` | |
| `customIconPath` | string | (stable) A custom icon property. | |
| `gateway_name` | string | (stable) The name of the NAT gateway. | `my-gateway` |
| `icon` | string | (stable) An icon property. | |
| `id` | string | (stable) The entity ID. Tags: `entity-id` | |
| `lifetime` | timeframe | (stable) A complex record that contains two number fields start and end representing the timestamps of the entity being seen for the first time and for the last time. DQL datatype Duration. | |
| `managementZones` | array | (stable) Managment zones this entity belongs to. | `Cloud: Google` |
| `project_id` | string | (stable) The identifier of the GCP project associated with this resource. | `my-gcp-project-id` |
| `region` | string | (stable) The region where the NAT gateway is located. | `asia-northeast1`; `europe-north1` |
| `router_id` | string | (stable) Identifier of the router under which the NAT gateway is defined. | `1102348796056853363`; `121333026606236500` |

## Google Cloud NetApp Replication

### Query

Query entities in Grail.

```dql
fetch `dt.entity.cloud:gcp:netapp_volumes_replication`
| fieldsadd gcp.resource.name=entity.name, entity.type, icon, id, managementZones
| fieldsadd gcp.netapp_volumes_replication.project_id = project_id, gcp.netapp_volumes_replication.region = region, gcp.netapp_volumes_replication.replication_name = replication_name
```

### Google Cloud NetApp Replication fields

| Attribute | Type | Description | Examples |
| --- | --- | --- | --- |
| `child_of` | record | (stable) Relationship field that contains all `child_of`-relationships as nested fields.Opposite direction: `parent_of`**Relationships:**`string dt.entity.cloud:gcp:project` | |
| `customIconPath` | string | (stable) A custom icon property. | |
| `icon` | string | (stable) An icon property. | |
| `id` | string | (stable) The entity ID. Tags: `entity-id` | |
| `managementZones` | array | (stable) Managment zones this entity belongs to. | `Cloud: Google` |
| `project_id` | string | (stable) The identifier of the GCP project associated with this resource. | `my-gcp-project-id` |
| `region` | string | (stable) The region in which the function is running. | |
| `replication_name` | string | (stable) The name of the Google Cloud NetApp Replication. | |

## Google Cloud NetApp Storage Pool

### Query

Query entities in Grail.

```dql
fetch `dt.entity.cloud:gcp:netapp_volumes_storage_pool`
| fieldsadd gcp.resource.name=entity.name, entity.type, icon, id, managementZones
| fieldsadd gcp.netapp_volumes_storage_pool.project_id = project_id, gcp.netapp_volumes_storage_pool.region = region, gcp.netapp_volumes_storage_pool.storage_pool_name = storage_pool_name
```

### Google Cloud NetApp Storage Pool fields

| Attribute | Type | Description | Examples |
| --- | --- | --- | --- |
| `child_of` | record | (stable) Relationship field that contains all `child_of`-relationships as nested fields.Opposite direction: `parent_of`**Relationships:**`string dt.entity.cloud:gcp:project` | |
| `customIconPath` | string | (stable) A custom icon property. | |
| `icon` | string | (stable) An icon property. | |
| `id` | string | (stable) The entity ID. Tags: `entity-id` | |
| `managementZones` | array | (stable) Managment zones this entity belongs to. | `Cloud: Google` |
| `project_id` | string | (stable) The identifier of the GCP project associated with this resource. | `my-gcp-project-id` |
| `region` | string | (stable) The region in which the function is running. | |
| `storage_pool_name` | string | (stable) The name of the Google Cloud NetApp Storage Pool. | |

## Google Cloud NetApp Volume

### Query

Query entities in Grail.

```dql
fetch `dt.entity.cloud:gcp:netapp_volumes_volume`
| fieldsadd gcp.resource.name=entity.name, entity.type, icon, id, managementZones
| fieldsadd gcp.netapp_volumes_volume.project_id = project_id, gcp.netapp_volumes_volume.region = region, gcp.netapp_volumes_volume.volume_name = volume_name
```

### Google Cloud NetApp Volume fields

| Attribute | Type | Description | Examples |
| --- | --- | --- | --- |
| `child_of` | record | (stable) Relationship field that contains all `child_of`-relationships as nested fields.Opposite direction: `parent_of`**Relationships:**`string dt.entity.cloud:gcp:project` | |
| `customIconPath` | string | (stable) A custom icon property. | |
| `icon` | string | (stable) An icon property. | |
| `id` | string | (stable) The entity ID. Tags: `entity-id` | |
| `managementZones` | array | (stable) Managment zones this entity belongs to. | `Cloud: Google` |
| `project_id` | string | (stable) The identifier of the GCP project associated with this resource. | `my-gcp-project-id` |
| `region` | string | (stable) The region in which the function is running. | |
| `volume_name` | string | (stable) The name of the Google Cloud NetApp Volume. | |

## Google Cloud Router

### Query

Query entities in Grail.

```dql
fetch `dt.entity.cloud:gcp:gce_router`
| fieldsadd gcp.resource.name=entity.name, entity.type, icon, id, managementZones
| fieldsadd gcp.gce_router.project_id = project_id, gcp.gce_router.region = region, gcp.gce_router.router_id = router_id
```

### Google Cloud Router fields

| Attribute | Type | Description | Examples |
| --- | --- | --- | --- |
| `child_of` | record | (stable) Relationship field that contains all `child_of`-relationships as nested fields.Opposite direction: `parent_of`**Relationships:**`string dt.entity.cloud:gcp:project` | |
| `customIconPath` | string | (stable) A custom icon property. | |
| `icon` | string | (stable) An icon property. | |
| `id` | string | (stable) The entity ID. Tags: `entity-id` | |
| `managementZones` | array | (stable) Managment zones this entity belongs to. | `Cloud: Google` |
| `project_id` | string | (stable) The identifier of the GCP project associated with this resource. | `my-gcp-project-id` |
| `region` | string | (stable) The region in which the function is running. | |
| `router_id` | string | (stable) Identifier of the router under which the NAT gateway is defined. | `1102348796056853363`; `121333026606236500` |

## Google Cloud Run Revision

### Query

Query entities in Grail.

```dql
fetch `dt.entity.cloud:gcp:cloud_run_revision`
| fieldsadd gcp.resource.name=entity.name, entity.type, icon, id, managementZones
| fieldsadd gcp.region = location, gcp.cloud_run_revision.project_id = project_id, gcp.cloud_run_revision.service_name = service_name, gcp.cloud_run_revision.configuration_name = configuration_name, gcp.cloud_run_revision.revision_name = revision_name
```

### Google Cloud Run Revision

| Attribute | Type | Description | Examples |
| --- | --- | --- | --- |
| `child_of` | record | (stable) Relationship field that contains all `child_of`-relationships as nested fields.Opposite direction: `parent_of`**Relationships:**`string dt.entity.cloud:gcp:project` | |
| `configuration_name` | string | (stable) Name of the configuration which created the monitored revision. | `e2e-test-sample-service` |
| `customIconPath` | string | (stable) A custom icon property. | |
| `icon` | string | (stable) An icon property. | |
| `id` | string | (stable) The entity ID. Tags: `entity-id` | |
| `lifetime` | timeframe | (stable) A complex record that contains two number fields start and end representing the timestamps of the entity being seen for the first time and for the last time. DQL datatype Duration. | |
| `location` | string | (stable) Region where the service is running. | `europe-central2`; `us-central1` |
| `managementZones` | array | (stable) Managment zones this entity belongs to. | `Cloud: Google` |
| `project_id` | string | (stable) The identifier of the GCP project associated with this resource. | `my-gcp-project-id` |
| `revision_name` | string | (stable) Name of the monitored revision. | `e2e-test-sample-service-00002-bif` |

## Google Cloud SQL database

### Query

Query entities in Grail.

```dql
fetch `dt.entity.cloud:gcp:cloudsql_database`
| fieldsadd gcp.resource.name=entity.name, entity.type, icon, id, managementZones
| fieldsadd gcp.project.id = project_id, gcp.cloudsql_database.database_id = database_id, gcp.cloudsql_database.region = region
```

### Google Cloud SQL database fields

| Attribute | Type | Description | Examples |
| --- | --- | --- | --- |
| `child_of` | record | (stable) Relationship field that contains all `child_of`-relationships as nested fields.Opposite direction: `parent_of`**Relationships:**`string dt.entity.cloud:gcp:project` | |
| `customIconPath` | string | (stable) A custom icon property. | |
| `database_id` | string | (stable) The ID of the database. | `dynatrace-gcp-extension:mna-deleteme` |
| `icon` | string | (stable) An icon property. | |
| `id` | string | (stable) The entity ID. Tags: `entity-id` | |
| `lifetime` | timeframe | (stable) A complex record that contains two number fields start and end representing the timestamps of the entity being seen for the first time and for the last time. DQL datatype Duration. | |
| `managementZones` | array | (stable) Managment zones this entity belongs to. | `Cloud: Google` |
| `project_id` | string | (stable) The identifier of the GCP project associated with this resource. | `my-gcp-project-id` |
| `region` | string | (stable) The Google Cloud SQL region in which the database is running. | `US_CENTRAL` |

## Google Cloud Spanner instance

### Query

Query entities in Grail.

```dql
fetch `dt.entity.cloud:gcp:spanner_instance`
| fieldsadd gcp.resource.name=entity.name, entity.type, icon, id, managementZones
| fieldsadd gcp.region = location, gcp.spanner_instance.instance_id = instance_id, gcp.spanner_instance.project_id = project_id, gcp.spanner_instance.instance_config = instance_config
```

### Google Cloud Spanner instance fields

| Attribute | Type | Description | Examples |
| --- | --- | --- | --- |
| `child_of` | record | (stable) Relationship field that contains all `child_of`-relationships as nested fields.Opposite direction: `parent_of`**Relationships:**`string dt.entity.cloud:gcp:project` | |
| `customIconPath` | string | (stable) A custom icon property. | |
| `icon` | string | (stable) An icon property. | |
| `id` | string | (stable) The entity ID. Tags: `entity-id` | |
| `instance_config` | string | (stable) Instance config for the instance. | |
| `instance_id` | string | (stable) An immutable identifier for an instance. | |
| `lifetime` | timeframe | (stable) A complex record that contains two number fields start and end representing the timestamps of the entity being seen for the first time and for the last time. DQL datatype Duration. | |
| `location` | string | (stable) Cloud Spanner region. | |
| `managementZones` | array | (stable) Managment zones this entity belongs to. | `Cloud: Google` |
| `project_id` | string | (stable) The identifier of the GCP project associated with this resource. | `my-gcp-project-id` |

## Google Cloud Storage bucket

### Query

Query entities in Grail.

```dql
fetch `dt.entity.cloud:gcp:gcs_bucket`
| fieldsadd gcp.resource.name=entity.name, entity.type, icon, id, managementZones
| fieldsadd gcp.project.id = project_id, gcp.gcs_bucket.location = location, gcp.gcs_bucket.bucket_name = bucket_name
```

### Google Cloud Storage bucket fields

| Attribute | Type | Description | Examples |
| --- | --- | --- | --- |
| `bucket_name` | string | (stable) An immutable name of the bucket. | `gcf-sources-18202722272-us-east1`; `my-gcs-bucket` |
| `child_of` | record | (stable) Relationship field that contains all `child_of`-relationships as nested fields.Opposite direction: `parent_of`**Relationships:**`string dt.entity.cloud:gcp:project` | |
| `customIconPath` | string | (stable) A custom icon property. | |
| `icon` | string | (stable) An icon property. | |
| `id` | string | (stable) The entity ID. Tags: `entity-id` | |
| `lifetime` | timeframe | (stable) A complex record that contains two number fields start and end representing the timestamps of the entity being seen for the first time and for the last time. DQL datatype Duration. | |
| `location` | string | (stable) Location of the bucket. | `us-west2`; `europe-central2`; `eu`; `asia`; `us` |
| `managementZones` | array | (stable) Managment zones this entity belongs to. | `Cloud: Google` |
| `project_id` | string | (stable) The identifier of the GCP project associated with this resource. | `my-gcp-project-id` |

## Google Cloud TPU worker

### Query

Query entities in Grail.

```dql
fetch `dt.entity.cloud:gcp:tpu_worker`
| fieldsadd gcp.resource.name=entity.name, entity.type, icon, id, managementZones
| fieldsadd gcp.zone = zone, gcp.tpu_worker.worker_id = worker_id, gcp.tpu_worker.project_id = project_id, gcp.tpu_worker.node_id = node_id
```

### Google Cloud TPU worker fields

| Attribute | Type | Description | Examples |
| --- | --- | --- | --- |
| `child_of` | record | (stable) Relationship field that contains all `child_of`-relationships as nested fields.Opposite direction: `parent_of`**Relationships:**`string dt.entity.cloud:gcp:project` | |
| `customIconPath` | string | (stable) A custom icon property. | |
| `icon` | string | (stable) An icon property. | |
| `id` | string | (stable) The entity ID. Tags: `entity-id` | |
| `lifetime` | timeframe | (stable) A complex record that contains two number fields start and end representing the timestamps of the entity being seen for the first time and for the last time. DQL datatype Duration. | |
| `managementZones` | array | (stable) Managment zones this entity belongs to. | `Cloud: Google` |
| `node_id` | string | (stable) The ID of the TPU Node. | |
| `project_id` | string | (stable) The identifier of the GCP project associated with this resource. | `my-gcp-project-id` |
| `worker_id` | string | (stable) The ID of a TPU Worker within the TPU Node. | |
| `zone` | string | (stable) The Google Cloud zone in which the TPU Worker is running. | |

## Google Cloud Tasks Queue

### Query

Query entities in Grail.

```dql
fetch `dt.entity.cloud:gcp:cloud_tasks_queue`
| fieldsadd gcp.resource.name=entity.name, entity.type, icon, id, managementZones
| fieldsadd gcp.project.id = project_id, gcp.cloud_tasks_queue.queue_id = queue_id, gcp.cloud_tasks_queue.target_type = target_type, gcp.cloud_tasks_queue.region = region
```

### Google Cloud Tasks Queue fields

| Attribute | Type | Description | Examples |
| --- | --- | --- | --- |
| `child_of` | record | (stable) Relationship field that contains all `child_of`-relationships as nested fields.Opposite direction: `parent_of`**Relationships:**`string dt.entity.cloud:gcp:project` | |
| `customIconPath` | string | (stable) A custom icon property. | |
| `icon` | string | (stable) An icon property. | |
| `id` | string | (stable) The entity ID. Tags: `entity-id` | |
| `lifetime` | timeframe | (stable) A complex record that contains two number fields start and end representing the timestamps of the entity being seen for the first time and for the last time. DQL datatype Duration. | |
| `managementZones` | array | (stable) Managment zones this entity belongs to. | `Cloud: Google` |
| `project_id` | string | (stable) The identifier of the GCP project associated with this resource. | `my-gcp-project-id` |
| `queue_id` | string | (stable) The name of the queue. | `sample-queue` |
| `region` | string | (stable) The zone or region where the application is running. | `us-central1` |
| `target_type` | string | (stable) The target type the queue is dispatching to. | `app_engine` |

## Google Cloud VPN gateway

### Query

Query entities in Grail.

```dql
fetch `dt.entity.cloud:gcp:vpn_gateway`
| fieldsadd gcp.resource.name=entity.name, entity.type, icon, id, managementZones
| fieldsadd gcp.vpn_gateway.project_id = project_id, gcp.vpn_gateway.region = region, gcp.vpn_gateway.vpn_gateway_id = vpn_gateway_id
```

### Google Cloud VPN gateway fields

| Attribute | Type | Description | Examples |
| --- | --- | --- | --- |
| `child_of` | record | (stable) Relationship field that contains all `child_of`-relationships as nested fields.Opposite direction: `parent_of`**Relationships:**`string dt.entity.cloud:gcp:project` | |
| `customIconPath` | string | (stable) A custom icon property. | |
| `icon` | string | (stable) An icon property. | |
| `id` | string | (stable) The entity ID. Tags: `entity-id` | |
| `managementZones` | array | (stable) Managment zones this entity belongs to. | `Cloud: Google` |
| `project_id` | string | (stable) The identifier of the GCP project associated with this resource. | `my-gcp-project-id` |
| `region` | string | (stable) The region in which the function is running. | |
| `vpn_gateway_id` | string | (stable) The identifier of the Google VPN Gateway. | |

## Google Cloud project

### Query

Query entities in Grail.

```dql
fetch `dt.entity.cloud:gcp:project`
| fieldsadd gcp.project = entity.name, entity.type, icon, id, managementZones
```

### Google Cloud project fields

| Attribute | Type | Description | Examples |
| --- | --- | --- | --- |
| `child_of` | record | (stable) Relationship field that contains all `child_of`-relationships as nested fields.Opposite direction: `parent_of`**Relationships:**`string dt.entity.cloud:gcp:project` | |
| `customIconPath` | string | (stable) A custom icon property. | |
| `icon` | string | (stable) An icon property. | |
| `id` | string | (stable) The entity ID. Tags: `entity-id` | |
| `lifetime` | timeframe | (stable) A complex record that contains two number fields start and end representing the timestamps of the entity being seen for the first time and for the last time. DQL datatype Duration. | |
| `managementZones` | array | (stable) Managment zones this entity belongs to. | `Cloud: Google` |
| `resource_name` | string | (stable) The identifier of the GCP project. | `my-gcp-project-id` |

## Google Compute Engine (Classic)

### Query

Query entities in Grail.

```dql
fetch dt.entity.google_compute_engine
| fieldsadd belongs_to, entity.detected_name, entity.name, entity.type, icon, id, lifetime, runs, tags
```

### Google Compute Engine fields

| Attribute | Type | Description | Examples |
| --- | --- | --- | --- |
| `belongs_to` | record | (stable) Relationship field that contains all `belongs_to`-relationships as nested fields.Opposite direction: `contains`**Relationships:**`string dt.entity.gcp_zone` | |
| `customIconPath` | string | (stable) A custom icon property. | |
| `entity.conditional_name` | string | (resource) (stable) The entity name as defined by conditional naming rules. This name will be calculated based on a rules on the cluster side. | `Cl-Prod1 Ser-1` |
| `entity.customized_name` | string | (resource) (stable) The entity name as defined in the entity settings screen. This name is statically defined by the user for a particular entity. | `Host 1234` |
| `entity.detected_name` | string | (resource) (stable) The entity name as detected by Dynatrace or defined by the data source of the entity. Depending on the entity type this can involve different heuristics. | `ip-10-100-200-5.eu-west-1.compute.internal` |
| `entity.name` | string | (resource) (stable) All entities have an entity.name field. The following fields will be considered in order to determine the value: `entity.customized_name`, `entity.conditional_name`, `entity.detected_name`. | `easyTravel` |
| `entity.type` | string | (resource) (stable) The entity type. | `host`; `service` |
| `icon` | string | (stable) An icon property. | |
| `id` | string | (stable) The entity ID. Tags: `entity-id` | |
| `lifetime` | timeframe | (stable) A complex record that contains two number fields start and end representing the timestamps of the entity being seen for the first time and for the last time. DQL datatype Duration. | |
| `runs` | record | (stable) Relationship field that contains all `runs`-relationships as nested fields.Opposite direction: `runs_on`**Relationships:**`string dt.entity.host` | |
| `tags` | string[] | (experimental) A string array containing all string representations of tags that are assigned to the entity. This includes manual tags and auto tags. The string represention contains Context, Key and Value. | `['[context]key:value', 'key:value', 'value']` |

## Google Dataproc cluster

### Query

Query entities in Grail.

```dql
fetch `dt.entity.cloud:gcp:cloud_dataproc_cluster`
| fieldsadd gcp.resource.name=entity.name, entity.type, icon, id, managementZones
| fieldsadd gcp.cloud_dataproc_cluster.project_id = project_id, gcp.cloud_dataproc_cluster.region = region, gcp.cloud_dataproc_cluster.cluster_name = cluster_name, gcp.cloud_dataproc_cluster.cluster_uuid = cluster_uuid
```

### Google Dataproc cluster fields

| Attribute | Type | Description | Examples |
| --- | --- | --- | --- |
| `child_of` | record | (stable) Relationship field that contains all `child_of`-relationships as nested fields.Opposite direction: `parent_of`**Relationships:**`string dt.entity.cloud:gcp:project` | |
| `cluster_name` | string | (stable) The name of the cluster. | `acceptance-cluster`; `e2e-test` |
| `cluster_uuid` | string | (stable) The universally unique identifier of the Dataproc Cluster. | |
| `customIconPath` | string | (stable) A custom icon property. | |
| `icon` | string | (stable) An icon property. | |
| `id` | string | (stable) The entity ID. Tags: `entity-id` | |
| `managementZones` | array | (stable) Managment zones this entity belongs to. | `Cloud: Google` |
| `project_id` | string | (stable) The identifier of the GCP project associated with this resource. | `my-gcp-project-id` |
| `region` | string | (stable) The region in which the function is running. | |

## Google Filestore instance

### Query

Query entities in Grail.

```dql
fetch `dt.entity.cloud:gcp:filestore_instance`
| fieldsadd gcp.resource.name=entity.name, entity.type, icon, id, managementZones
| fieldsadd gcp.project.id = project_id, gcp.filestore_instance.location = location, gcp.filestore_instance.instance_name = instance_name
```

### Google Filestore instance fields

| Attribute | Type | Description | Examples |
| --- | --- | --- | --- |
| `child_of` | record | (stable) Relationship field that contains all `child_of`-relationships as nested fields.Opposite direction: `parent_of`**Relationships:**`string dt.entity.cloud:gcp:project` | |
| `customIconPath` | string | (stable) A custom icon property. | |
| `icon` | string | (stable) An icon property. | |
| `id` | string | (stable) The entity ID. Tags: `entity-id` | |
| `instance_name` | string | (stable) The name for the Filestore instance. | |
| `lifetime` | timeframe | (stable) A complex record that contains two number fields start and end representing the timestamps of the entity being seen for the first time and for the last time. DQL datatype Duration. | |
| `location` | string | (stable) The physical location of the instance. | |
| `managementZones` | array | (stable) Managment zones this entity belongs to. | `Cloud: Google` |
| `project_id` | string | (stable) The identifier of the GCP project associated with this resource. | `my-gcp-project-id` |

## Google Firestore database

### Query

Query entities in Grail.

```dql
fetch `dt.entity.cloud:gcp:firestore_database`
| fieldsadd gcp.resource.name=entity.name, entity.type, icon, id, managementZones
| fieldsadd gcp.firestore_database.project_id = project_id, gcp.firestore_database.location = location, gcp.firestore_database.database_id = database_id
```

### Google Firestore database fields

| Attribute | Type | Description | Examples |
| --- | --- | --- | --- |
| `child_of` | record | (stable) Relationship field that contains all `child_of`-relationships as nested fields.Opposite direction: `parent_of`**Relationships:**`string dt.entity.cloud:gcp:project` | |
| `customIconPath` | string | (stable) A custom icon property. | |
| `database_id` | string | (stable) The ID of the database. | `dynatrace-gcp-extension:mna-deleteme` |
| `icon` | string | (stable) An icon property. | |
| `id` | string | (stable) The entity ID. Tags: `entity-id` | |
| `location` | string | (stable) The zone or region for the autoscaler | `us-central1` |
| `managementZones` | array | (stable) Managment zones this entity belongs to. | `Cloud: Google` |
| `project_id` | string | (stable) The identifier of the GCP project associated with this resource. | `my-gcp-project-id` |

## Google HTTP/S Load Balancer

### Query

Query entities in Grail.

```dql
fetch `dt.entity.cloud:gcp:https_lb`
| fieldsadd gcp.resource.name=entity.name, entity.type, icon, id, managementZones
| fieldsadd gcp.region = location, gcp.https_lb.backend_target_type = backend_target_type, gcp.https_lb.forwarding_rule_name = forwarding_rule_name, gcp.https_lb.target_proxy_name = target_proxy_name, gcp.https_lb.backend_name = backend_name, gcp.https_lb.backend_scope_type = backend_scope_type, gcp.https_lb.backend_scope = backend_scope, gcp.https_lb.backend_target_name = backend_target_name, gcp.https_lb.project_id = project_id, gcp.https_lb.url_map_name = url_map_name, gcp.https_lb.backend_type = backend_type
```

### Google HTTP/S Load Balancer fields

| Attribute | Type | Description | Examples |
| --- | --- | --- | --- |
| `backend_name` | string | (stable) The name of the backend group. Can be a special value if the backend wasn't assigned. | |
| `backend_scope` | string | (stable) The scope (zone-name or region-name) of the backend group. Can be a special value if the backend wasn't assigned. Can be empty if there is no response from the backend. | |
| `backend_scope_type` | string | (stable) The type of the scope of the backend group. | `ZONE`; `REGION` |
| `backend_target_name` | string | (stable) The name of the backend target - service or bucket. | |
| `backend_target_type` | string | (stable) The type of the backend target. | `BACKEND_SERVICE`; `BACKEND_BUCKET` |
| `child_of` | record | (stable) Relationship field that contains all `child_of`-relationships as nested fields.Opposite direction: `parent_of`**Relationships:**`string dt.entity.cloud:gcp:project` | |
| `customIconPath` | string | (stable) A custom icon property. | |
| `forwarding_rule_name` | string | (stable) The name of the forwarding rule. | |
| `icon` | string | (stable) An icon property. | |
| `id` | string | (stable) The entity ID. Tags: `entity-id` | |
| `lifetime` | timeframe | (stable) A complex record that contains two number fields start and end representing the timestamps of the entity being seen for the first time and for the last time. DQL datatype Duration. | |
| `location` | string | (stable) The region on which HTTP/S Load Balancer is applied, such as 'global' or 'us-central1'. Various other objects are defined per that locality. | |
| `managementZones` | array | (stable) Managment zones this entity belongs to. | `Cloud: Google` |
| `project_id` | string | (stable) The identifier of the GCP project associated with this resource. | `my-gcp-project-id` |
| `target_proxy_name` | string | (stable) The name of the target HTTP/S proxy. | |

## Google Internal HTTP/S Load Balancer

### Query

Query entities in Grail.

```dql
fetch `dt.entity.cloud:gcp:internal_http_lb_rule`
| fieldsadd gcp.resource.name=entity.name, entity.type, icon, id, managementZones
| fieldsadd gcp.region = location, gcp.internal_http_lb_rule.network_name = network_name, gcp.internal_http_lb_rule.backend_target_type = backend_target_type, gcp.internal_http_lb_rule.forwarding_rule_name = forwarding_rule_name, gcp.internal_http_lb_rule.target_proxy_name = target_proxy_name, gcp.internal_http_lb_rule.backend_name = backend_name, gcp.internal_http_lb_rule.backend_scope_type = backend_scope_type, gcp.internal_http_lb_rule.backend_scope = backend_scope, gcp.internal_http_lb_rule.backend_target_name = backend_target_name, gcp.internal_http_lb_rule.project_id = project_id, gcp.internal_http_lb_rule.url_map_name = url_map_name, gcp.internal_http_lb_rule.backend_type = backend_type
```

### Google Internal HTTP/S Load Balancer fields

| Attribute | Type | Description | Examples |
| --- | --- | --- | --- |
| `backend_name` | string | (stable) The name of the backend group. | |
| `backend_scope` | string | (stable) The scope of the backend group. | |
| `backend_scope_type` | string | (stable) The type of the scope of the backend group. | `ZONE`; `REGION`; `UNKNOWN` |
| `backend_target_name` | string | (stable) The name of the backend target or service. | |
| `backend_target_type` | string | (stable) The type of the backend target. | `BACKEND_SERVICE`; `UNKNOWN` |
| `backend_type` | string | (stable) The type of the backend group. | `INSTANCE_GROUP`; `NETWORK_ENDPOINT_GROUP`; `UNKNOWN` |
| `child_of` | record | (stable) Relationship field that contains all `child_of`-relationships as nested fields.Opposite direction: `parent_of`**Relationships:**`string dt.entity.cloud:gcp:project` | |
| `customIconPath` | string | (stable) A custom icon property. | |
| `forwarding_rule_name` | string | (stable) The name of the forwarding rule. | |
| `icon` | string | (stable) An icon property. | |
| `id` | string | (stable) The entity ID. Tags: `entity-id` | |
| `lifetime` | timeframe | (stable) A complex record that contains two number fields start and end representing the timestamps of the entity being seen for the first time and for the last time. DQL datatype Duration. | |
| `location` | string | (stable) The region under which the Load Balancer is defined. | |
| `managementZones` | array | (stable) Managment zones this entity belongs to. | `Cloud: Google` |
| `network_name` | string | (stable) The name of the customer network in which the Load Balancer resides. | |
| `project_id` | string | (stable) The identifier of the Google Cloud project associated with this resource, such as 'my-project'. | `my-gcp-project-id` |
| `target_proxy_name` | string | (stable) The name of the target HTTP(S) proxy. | |
| `url_map_name` | string | (stable) The name of the urlmap. | |

## Google Internal Network Load Balancer

### Query

Query entities in Grail.

```dql
fetch `dt.entity.cloud:gcp:internal_network_lb_rule`
| fieldsadd gcp.resource.name=entity.name, entity.type, icon, id, managementZones
| fieldsadd gcp.region = location, gcp.internal_network_lb_rule.network_name = network_name, gcp.internal_network_lb_rule.backend_target_type = backend_target_type, gcp.internal_network_lb_rule.forwarding_rule_name = forwarding_rule_name, gcp.internal_network_lb_rule.backend_name = backend_name, gcp.internal_network_lb_rule.backend_scope_type = backend_scope_type, gcp.internal_network_lb_rule.backend_scope = backend_scope, gcp.internal_network_lb_rule.backend_target_name = backend_target_name, gcp.internal_network_lb_rule.project_id = project_id, gcp.internal_network_lb_rule.load_balancer_name = load_balancer_name, gcp.internal_network_lb_rule.backend_type = backend_type
```

### Google Internal Network Load Balance fields

| Attribute | Type | Description | Examples |
| --- | --- | --- | --- |
| `backend_name` | string | (stable) The name of the backend group that handled the connection. | |
| `backend_scope` | string | (stable) The scope (zone or region) of the backend group that handled the connection. | |
| `backend_scope_type` | string | (stable) The type of the scope of the backend group that handled the connection. | `ZONE`; `REGION` |
| `backend_target_name` | string | (stable) The name of the backend target that handled the connection. | |
| `backend_target_type` | string | (stable) The type of the backend target that handled the connection. | `BACKEND_SERVICE` |
| `backend_type` | string | (stable) The type of the backend group that handled the connection. | `INSTANCE_GROUP`; `NETWORK_ENDPOINT_GROUP` |
| `child_of` | record | (stable) Relationship field that contains all `child_of`-relationships as nested fields.Opposite direction: `parent_of`**Relationships:**`string dt.entity.cloud:gcp:project` | |
| `customIconPath` | string | (stable) A custom icon property. | |
| `icon` | string | (stable) An icon property. | |
| `id` | string | (stable) The entity ID. Tags: `entity-id` | |
| `lifetime` | timeframe | (stable) A complex record that contains two number fields start and end representing the timestamps of the entity being seen for the first time and for the last time. DQL datatype Duration. | |
| `load_balancer_name` | string | (stable) The name of the load balancer. | |
| `location` | string | (stable) The region of the backend target. | |
| `managementZones` | array | (stable) Managment zones this entity belongs to. | `Cloud: Google` |
| `network_name` | string | (stable) The name of the subnetwork of the backend. | |
| `project_id` | string | (stable) The identifier of the GCP project associated with this resource. | `my-gcp-project-id` |

## Google Kubernetes cluster fields

### Query

Query entities in Grail.

```dql
fetch `dt.entity.cloud:gcp:k8s_cluster`
| fieldsadd gcp.resource.name=entity.name, entity.type, icon, id, managementZones
| fieldsadd gcp.project.id = project_id, gcp.k8s_cluster.location = location, gcp.k8s_cluster.cluster_name = cluster_name
```

### Google Kubernetes cluster fields

| Attribute | Type | Description | Examples |
| --- | --- | --- | --- |
| `child_of` | record | (stable) Relationship field that contains all `child_of`-relationships as nested fields.Opposite direction: `parent_of`**Relationships:**`string dt.entity.cloud:gcp:project` | |
| `cluster_name` | string | (stable) The name of the cluster. | `acceptance-cluster`; `e2e-test` |
| `customIconPath` | string | (stable) A custom icon property. | |
| `icon` | string | (stable) An icon property. | |
| `id` | string | (stable) The entity ID. Tags: `entity-id` | |
| `lifetime` | timeframe | (stable) A complex record that contains two number fields start and end representing the timestamps of the entity being seen for the first time and for the last time. DQL datatype Duration. | |
| `location` | string | (stable) The physical location of the cluster. | `us-central1-a`; `us-central1`; `europe-central2-a` |
| `managementZones` | array | (stable) Managment zones this entity belongs to. | `Cloud: Google` |
| `project_id` | string | (stable) The identifier of the GCP project associated with this resource. | `my-gcp-project-id` |

## Google Kubernetes container

### Query

Query entities in Grail.

```dql
fetch `dt.entity.cloud:gcp:k8s_container`
| fieldsadd gcp.resource.name=entity.name, entity.type, icon, id, managementZones
| fieldsadd gcp.k8s_container.container_name = container_name, gcp.k8s_container.cluster_name = cluster_name, gcp.k8s_container.pod_name = pod_name, gcp.k8s_container.location = location, gcp.k8s_container.project_id = project_id, gcp.k8s_container.namespace_name = namespace_name, gcp.k8s_container.node_name = node_name
```

### Google Kubernetes container fields

| Attribute | Type | Description | Examples |
| --- | --- | --- | --- |
| `child_of` | record | (stable) Relationship field that contains all `child_of`-relationships as nested fields.Opposite direction: `parent_of`**Relationships:**`string dt.entity.cloud:gcp:project` | |
| `cluster_name` | string | (stable) The name of the cluster that the container is running in. | `acceptance-cluster`; `e2e-test` |
| `customIconPath` | string | (stable) A custom icon property. | |
| `icon` | string | (stable) An icon property. | |
| `id` | string | (stable) The entity ID. Tags: `entity-id` | |
| `lifetime` | timeframe | (stable) A complex record that contains two number fields start and end representing the timestamps of the entity being seen for the first time and for the last time. DQL datatype Duration. | |
| `location` | string | (stable) The physical location of the cluster that contains the container. | `us-central1`; `europe-central2-a`; `europe-central2-a` |
| `managementZones` | array | (stable) Managment zones this entity belongs to. | `Cloud: Google` |
| `namespace_name` | string | (stable) The name of the namespace that the container is running in. | `kube-system`; `dynatrace`; `default` |
| `node_name` | string | (stable) Name of the node. | `gk3-e2e-test-1fb0pccn-70c12bc0-lm9x`; `gk3-demot-t-pool-2-11653629-cfkj` |
| `pod_name` | string | (stable) The name of the pod that the container is running in. | `fluentbit-gke-small-rlsqq`; `alertmanager-0`; `dynatrace-gcp-monitor-7bd84b54b9-r6nl8` |
| `project_id` | string | (stable) The identifier of the GCP project associated with this resource. | `my-gcp-project-id` |

## Google Kubernetes node

### Query

Query entities in Grail.

```dql
fetch `dt.entity.cloud:gcp:k8s_node`
| fieldsadd gcp.resource.name=entity.name, entity.type, icon, id, managementZones
| fieldsadd gcp.region = location, gcp.k8s_node.cluster_name = cluster_name, gcp.k8s_node.project_id = project_id, gcp.k8s_node.node_name = node_name
```

### Google Kubernetes node fields

| Attribute | Type | Description | Examples |
| --- | --- | --- | --- |
| `child_of` | record | (stable) Relationship field that contains all `child_of`-relationships as nested fields.Opposite direction: `parent_of`**Relationships:**`string dt.entity.cloud:gcp:project` | |
| `cluster_name` | string | (stable) The name of the cluster that the node is a part of. | `acceptance-cluster`; `e2e-test` |
| `customIconPath` | string | (stable) A custom icon property. | |
| `icon` | string | (stable) An icon property. | |
| `id` | string | (stable) The entity ID. Tags: `entity-id` | |
| `lifetime` | timeframe | (stable) A complex record that contains two number fields start and end representing the timestamps of the entity being seen for the first time and for the last time. DQL datatype Duration. | |
| `location` | string | (stable) The physical location of the cluster that contains the node. | `us-central1`; `us-central1-c`; `europe-central2` |
| `managementZones` | array | (stable) Managment zones this entity belongs to. | `Cloud: Google` |
| `node_name` | string | (stable) Name of the node. | `gk3-e2e-test-1fb0pccn-70c12bc0-lm9x`; `gk3-demot-t-pool-2-11653629-cfkj` |
| `project_id` | string | (stable) The identifier of the GCP project associated with this resource. | `my-gcp-project-id` |

## Google Kubernetes pod

### Query

Query entities in Grail.

```dql
fetch `dt.entity.cloud:gcp:k8s_pod`
| fieldsadd gcp.resource.name=entity.name, entity.type, icon, id, managementZones
| fieldsadd gcp.region = location, gcp.k8s_pod.cluster_name = cluster_name, gcp.k8s_pod.project_id = project_id, gcp.k8s_pod.namespace_name = namespace_name, gcp.k8s_pod.pod_name = pod_name
```

### Google Kubernetes pod fields

| Attribute | Type | Description | Examples |
| --- | --- | --- | --- |
| `child_of` | record | (stable) Relationship field that contains all `child_of`-relationships as nested fields.Opposite direction: `parent_of`**Relationships:**`string dt.entity.cloud:gcp:project` | |
| `cluster_name` | string | (stable) The name of the cluster that the pod is running in. | `acceptance-cluster`; `e2e-test` |
| `customIconPath` | string | (stable) A custom icon property. | |
| `icon` | string | (stable) An icon property. | |
| `id` | string | (stable) The entity ID. Tags: `entity-id` | |
| `lifetime` | timeframe | (stable) A complex record that contains two number fields start and end representing the timestamps of the entity being seen for the first time and for the last time. DQL datatype Duration. | |
| `location` | string | (stable) The physical location of the cluster that contains the pod. | `us-central1-a`; `us-central1`; `europe-central2-a` |
| `managementZones` | array | (stable) Managment zones this entity belongs to. | `Cloud: Google` |
| `namespace_name` | string | (stable) The name of the namespace that the pod is running in. | `kube-system`; `default`; `dynatrace` |
| `pod_name` | string | (stable) The name of the pod. | `k8s-monitoring-collector-jrzdz`; `nginx-ingress-ingress-nginx-controller-55dbf5bfd5-d4h64`; `fluentbit-gke-big-6rxdf` |
| `project_id` | string | (stable) The identifier of the GCP project associated with this resource. | `my-gcp-project-id` |

## Google Memorystore Redis

### Query

Query entities in Grail.

```dql
fetch `dt.entity.cloud:gcp:redis_instance`
| fieldsadd gcp.resource.name=entity.name, entity.type, icon, id, managementZones
| fieldsadd gcp.redis_instance.region = region, gcp.redis_instance.instance_id = instance_id, gcp.redis_instance.project_id = project_id, gcp.redis_instance.node_id = node_id
```

### Google Memorystore Redis fields

| Attribute | Type | Description | Examples |
| --- | --- | --- | --- |
| `child_of` | record | (stable) Relationship field that contains all `child_of`-relationships as nested fields.Opposite direction: `parent_of`**Relationships:**`string dt.entity.cloud:gcp:project` | |
| `customIconPath` | string | (stable) A custom icon property. | |
| `icon` | string | (stable) An icon property. | |
| `id` | string | (stable) The entity ID. Tags: `entity-id` | |
| `instance_id` | string | (stable) The ID of the managed instance. | `projects/my-gcp-project/locations/us-central1/instances/my-redis` |
| `lifetime` | timeframe | (stable) A complex record that contains two number fields start and end representing the timestamps of the entity being seen for the first time and for the last time. DQL datatype Duration. | |
| `managementZones` | array | (stable) Managment zones this entity belongs to. | `Cloud: Google` |
| `node_id` | string | (stable) The ID of a Redis node within the managed instance. | `node-0`; `node-1` |
| `project_id` | string | (stable) The identifier of the GCP project associated with this resource. | `my-gcp-project-id` |
| `region` | string | (stable) The Google Cloud region in which the managed instance is running. | `us-central1` |

## Google Network Load Balancer

### Query

Query entities in Grail.

```dql
fetch `dt.entity.cloud:gcp:network_lb_rule`
| fieldsadd gcp.resource.name=entity.name, entity.type, icon, id, managementZones
| fieldsadd gcp.network_lb_rule.endpoint_zone = endpoint_zone, gcp.network_lb_rule.location = location, gcp.network_lb_rule.network_name = network_name, gcp.network_lb_rule.backend_target_type = backend_target_type, gcp.network_lb_rule.forwarding_rule_name = forwarding_rule_name, gcp.network_lb_rule.backend_name = backend_name, gcp.network_lb_rule.backend_scope_type = backend_scope_type, gcp.network_lb_rule.backend_scope = backend_scope, gcp.network_lb_rule.backend_target_name = backend_target_name, gcp.network_lb_rule.project_id = project_id, gcp.network_lb_rule.load_balancer_name = load_balancer_name, gcp.network_lb_rule.backend_type = backend_type
```

### Google Network Load Balancer fields

| Attribute | Type | Description | Examples |
| --- | --- | --- | --- |
| `backend_name` | string | (stable) The name of the backend that handled the connection. | `ad1411191f2224e1b1cff9516566ee07`; `aa2dc2232c327427a2f4aa3c514b80d1` |
| `backend_scope` | string | (stable) The scope (zone or region) of the backend group that handled the connection. | `UNSUPPORTED_FOR_TARGET_POOL` |
| `backend_scope_type` | string | (stable) The type of the scope of the backend group that handled the connection. | `ZONE`; `REGION`; `UNSUPPORTED_FOR_TARGET_POOL` |
| `backend_target_name` | string | (stable) The name of the backend target that handled the connection. | `ad1411191f2224e1b1cff9516566ee07`; `aa2dc2232c327427a2f4aa3c514b80d1` |
| `backend_target_type` | string | (stable) The type of the backend target that handled the connection. | `TARGET_POOL` |
| `backend_type` | string | (stable) The type of the backend that handled the connection. | `TARGET_POOL` |
| `child_of` | record | (stable) Relationship field that contains all `child_of`-relationships as nested fields.Opposite direction: `parent_of`**Relationships:**`string dt.entity.cloud:gcp:project` | |
| `customIconPath` | string | (stable) A custom icon property. | |
| `endpoint_zone` | string | (stable) The zone of the endpoint (VM instance) that handled the connection. | `us-central1-c`; `asia-southeast1-a` |
| `forwarding_rule_name` | string | (stable) The name of the forwarding rule. | `ad1411191f2224e1b1cff9516566ee07`; `aa2dc2232c327427a2f4aa3c514b80d1` |
| `icon` | string | (stable) An icon property. | |
| `id` | string | (stable) The entity ID. Tags: `entity-id` | |
| `lifetime` | timeframe | (stable) A complex record that contains two number fields start and end representing the timestamps of the entity being seen for the first time and for the last time. DQL datatype Duration. | |
| `load_balancer_name` | string | (stable) The name of the load balancer. | `ad1411191f2224e1b1cff9516566ee07`; `aa2dc2232c327427a2f4aa3c514b80d1` |
| `location` | string | (stable) The Google Cloud Platform region of the backends instance that connected to network load balancing forwarding rule. | `us-central1`; `asia-southeast1` |
| `managementZones` | array | (stable) Managment zones this entity belongs to. | `Cloud: Google` |
| `network_name` | string | (stable) The network from which the instance that connected to network load balancing sends traffic. | `default` |
| `project_id` | string | (stable) The identifier of the GCP project associated with this resource. | `my-gcp-project-id` |

## Google Network Security Policy

### Query

Query entities in Grail.

```dql
fetch `dt.entity.cloud:gcp:network_security_policy`
| fieldsadd gcp.resource.name=entity.name, entity.type, icon, id, managementZones
| fieldsadd gcp.network_security_policy.project_id = project_id, gcp.network_security_policy.region = region, gcp.network_security_policy.policy_name = policy_name
```

### Google Network Security Policy fields

| Attribute | Type | Description | Examples |
| --- | --- | --- | --- |
| `child_of` | record | (stable) Relationship field that contains all `child_of`-relationships as nested fields.Opposite direction: `parent_of`**Relationships:**`string dt.entity.cloud:gcp:project` | |
| `customIconPath` | string | (stable) A custom icon property. | |
| `icon` | string | (stable) An icon property. | |
| `id` | string | (stable) The entity ID. Tags: `entity-id` | |
| `managementZones` | array | (stable) Managment zones this entity belongs to. | `Cloud: Google` |
| `policy_name` | string | (stable) The unique user provided name of the Google Network Security policy. | |
| `project_id` | string | (stable) The identifier of the GCP project associated with this resource. | `my-gcp-project-id` |
| `region` | string | (stable) The region in which the function is running. | |

## Google Pub/Sub Lite subscription

### Query

Query entities in Grail.

```dql
fetch `dt.entity.cloud:gcp:pubsublite_subscription_partition`
| fieldsadd gcp.resource.name=entity.name, entity.type, icon, id, managementZones
| fieldsadd gcp.region = location, gcp.pubsublite_subscription_partition.subscription_id = subscription_id, gcp.pubsublite_subscription_partition.project_id = project_id, gcp.pubsublite_subscription_partition.partition = partition
```

### Google Pub/Sub Lite subscription fields

| Attribute | Type | Description | Examples |
| --- | --- | --- | --- |
| `child_of` | record | (stable) Relationship field that contains all `child_of`-relationships as nested fields.Opposite direction: `parent_of`**Relationships:**`string dt.entity.cloud:gcp:project` | |
| `customIconPath` | string | (stable) A custom icon property. | |
| `icon` | string | (stable) An icon property. | |
| `id` | string | (stable) The entity ID. Tags: `entity-id` | |
| `lifetime` | timeframe | (stable) A complex record that contains two number fields start and end representing the timestamps of the entity being seen for the first time and for the last time. DQL datatype Duration. | |
| `location` | string | (stable) The GCP zone where the subscription's topic resides. | `us-east1-a`; `us-west1-a` |
| `managementZones` | array | (stable) Managment zones this entity belongs to. | `Cloud: Google` |
| `partition` | long | (stable) The partition within the subscription's topic. | `0` |
| `project_id` | string | (stable) The identifier of the GCP project associated with this resource. | `my-gcp-project-id` |
| `subscription_id` | string | (stable) The identifier of the subscription. | `my-subscription` |

## Google Pub/Sub Lite topic

### Query

Query entities in Grail.

```dql
fetch `dt.entity.cloud:gcp:pubsublite_topic_partition`
| fieldsadd gcp.resource.name=entity.name, entity.type, icon, id, managementZones
| fieldsadd gcp.pubsublite_topic_partition.topic_id = topic_id, gcp.pubsublite_topic_partition.location = location, gcp.pubsublite_topic_partition.project_id = project_id, gcp.pubsublite_topic_partition.partition = partition
```

### Google Pub/Sub Lite topic fields

| Attribute | Type | Description | Examples |
| --- | --- | --- | --- |
| `child_of` | record | (stable) Relationship field that contains all `child_of`-relationships as nested fields.Opposite direction: `parent_of`**Relationships:**`string dt.entity.cloud:gcp:project` | |
| `customIconPath` | string | (stable) A custom icon property. | |
| `icon` | string | (stable) An icon property. | |
| `id` | string | (stable) The entity ID. Tags: `entity-id` | |
| `lifetime` | timeframe | (stable) A complex record that contains two number fields start and end representing the timestamps of the entity being seen for the first time and for the last time. DQL datatype Duration. | |
| `location` | string | (stable) The GCP zone where the topic resides. | `us-east1-a`; `us-west1-a` |
| `managementZones` | array | (stable) Managment zones this entity belongs to. | `Cloud: Google` |
| `partition` | long | (stable) The partition within the topic. | `-1` |
| `project_id` | string | (stable) The identifier of the GCP project associated with this resource. | `my-gcp-project-id` |
| `topic_id` | string | (stable) The identifier of the topic. | `my-topic` |

## Google Pub/Sub Snapshot

### Query

Query entities in Grail.

```dql
fetch `dt.entity.cloud:gcp:pubsub_snapshot`
| fieldsadd gcp.resource.name=entity.name, entity.type, icon, id, managementZones
| fieldsadd gcp.project.id = project_id, gcp.pubsub_snapshot.snapshot_id = snapshot_id
```

### Google Pub/Sub Snapshot fields

| Attribute | Type | Description | Examples |
| --- | --- | --- | --- |
| `child_of` | record | (stable) Relationship field that contains all `child_of`-relationships as nested fields.Opposite direction: `parent_of`**Relationships:**`string dt.entity.cloud:gcp:project` | |
| `customIconPath` | string | (stable) A custom icon property. | |
| `icon` | string | (stable) An icon property. | |
| `id` | string | (stable) The entity ID. Tags: `entity-id` | |
| `lifetime` | timeframe | (stable) A complex record that contains two number fields start and end representing the timestamps of the entity being seen for the first time and for the last time. DQL datatype Duration. | |
| `managementZones` | array | (stable) Managment zones this entity belongs to. | `Cloud: Google` |
| `project_id` | string | (stable) The identifier of the GCP project associated with this resource. | `my-gcp-project-id` |
| `snapshot_id` | string | (stable) The identifier of the snapshot, such as "my-snapshot". | `123456789190`; `my-snapshot` |

## Google Pub/Sub subscription

### Query

Query entities in Grail.

```dql
fetch `dt.entity.cloud:gcp:pubsub_subscription`
| fieldsadd gcp.resource.name=entity.name, entity.type, icon, id, managementZones
| fieldsadd gcp.project.id = project_id, gcp.pubsub_subscription.subscription_id = subscription_id, gcp.pubsub_subscription.topic_id = topic_id
```

### Google Pub/Sub subscription fields

| Attribute | Type | Description | Examples |
| --- | --- | --- | --- |
| `child_of` | record | (stable) Relationship field that contains all `child_of`-relationships as nested fields.Opposite direction: `parent_of`**Relationships:**`string dt.entity.cloud:gcp:project` | |
| `customIconPath` | string | (stable) A custom icon property. | |
| `icon` | string | (stable) An icon property. | |
| `id` | string | (stable) The entity ID. Tags: `entity-id` | |
| `lifetime` | timeframe | (stable) A complex record that contains two number fields start and end representing the timestamps of the entity being seen for the first time and for the last time. DQL datatype Duration. | |
| `managementZones` | array | (stable) Managment zones this entity belongs to. | `Cloud: Google` |
| `project_id` | string | (stable) The identifier of the GCP project associated with this resource. | `my-gcp-project-id` |
| `subscription_id` | string | (stable) The identifier of the subscription. | `e2e_test_subscription_1234567891`; `my-test-subscription` |
| `topic_id` | string | (stable) The identifier of the topic. | `e2e_test_topic_1234567891`; `my-test-topic` |

## Google Pub/Sub topic

### Query

Query entities in Grail.

```dql
fetch `dt.entity.cloud:gcp:pubsub_topic`
| fieldsadd gcp.resource.name=entity.name, entity.type, icon, id, managementZones
| fieldsadd gcp.project.id = project_id, gcp.pubsub_topic.topic_id = topic_id, gcp.pubsub_topic.project_id = project_id
```

### Google Pub/Sub topic fields

| Attribute | Type | Description | Examples |
| --- | --- | --- | --- |
| `child_of` | record | (stable) Relationship field that contains all `child_of`-relationships as nested fields.Opposite direction: `parent_of`**Relationships:**`string dt.entity.cloud:gcp:project` | |
| `customIconPath` | string | (stable) A custom icon property. | |
| `icon` | string | (stable) An icon property. | |
| `id` | string | (stable) The entity ID. Tags: `entity-id` | |
| `lifetime` | timeframe | (stable) A complex record that contains two number fields start and end representing the timestamps of the entity being seen for the first time and for the last time. DQL datatype Duration. | |
| `managementZones` | array | (stable) Managment zones this entity belongs to. | `Cloud: Google` |
| `project_id` | string | (stable) The identifier of the GCP project associated with this resource. | `my-gcp-project-id` |
| `topic_id` | string | (stable) The identifier of the topic. | `e2e_test_topic_1234567891`; `my-test-topic` |

## Google Storage Transfer agent

### Query

Query entities in Grail.

```dql
fetch `dt.entity.cloud:gcp:transfer_service_agent`
| fieldsadd gcp.resource.name=entity.name, entity.type, icon, id, managementZones
| fieldsadd gcp.transfer_service_agent.project_id = project_id, gcp.transfer_service_agent.agent_pool = agent_pool, gcp.transfer_service_agent.agent_id = agent_id
```

### Google Storage Transfer agent fields

| Attribute | Type | Description | Examples |
| --- | --- | --- | --- |
| `agent_id` | string | (stable) The unique identifier of the agent within the Google Agent Pool. | |
| `agent_pool` | string | (stable) The identifier of the Google Agent Pool. | |
| `child_of` | record | (stable) Relationship field that contains all `child_of`-relationships as nested fields.Opposite direction: `parent_of`**Relationships:**`string dt.entity.cloud:gcp:project` | |
| `customIconPath` | string | (stable) A custom icon property. | |
| `icon` | string | (stable) An icon property. | |
| `id` | string | (stable) The entity ID. Tags: `entity-id` | |
| `managementZones` | array | (stable) Managment zones this entity belongs to. | `Cloud: Google` |
| `project_id` | string | (stable) The identifier of the GCP project associated with this resource. | `my-gcp-project-id` |

## Google Storage transfer job

### Query

Query entities in Grail.

```dql
fetch `dt.entity.cloud:gcp:storage_transfer_job`
| fieldsadd gcp.resource.name=entity.name, entity.type, icon, id, managementZones
| fieldsadd gcp.storage_transfer_job.project_id = project_id, gcp.storage_transfer_job.job_id = job_id
```

### Google Storage transfer job fields

| Attribute | Type | Description | Examples |
| --- | --- | --- | --- |
| `child_of` | record | (stable) Relationship field that contains all `child_of`-relationships as nested fields.Opposite direction: `parent_of`**Relationships:**`string dt.entity.cloud:gcp:project` | |
| `customIconPath` | string | (stable) A custom icon property. | |
| `icon` | string | (stable) An icon property. | |
| `id` | string | (stable) The entity ID. Tags: `entity-id` | |
| `job_id` | string | (stable) The unique name of the Google Storage Transfer job. | |
| `managementZones` | array | (stable) Managment zones this entity belongs to. | `Cloud: Google` |
| `project_id` | string | (stable) The identifier of the GCP project associated with this resource. | `my-gcp-project-id` |

## Google TCP/SSL proxy

### Query

Query entities in Grail.

```dql
fetch `dt.entity.cloud:gcp:tcp_ssl_proxy_rule`
| fieldsadd gcp.resource.name=entity.name, entity.type, icon, id, managementZones
| fieldsadd gcp.region = location, gcp.tcp_ssl_proxy_rule.backend_target_type = backend_target_type, gcp.tcp_ssl_proxy_rule.forwarding_rule_name = forwarding_rule_name, gcp.tcp_ssl_proxy_rule.target_proxy_name = target_proxy_name, gcp.tcp_ssl_proxy_rule.backend_name = backend_name, gcp.tcp_ssl_proxy_rule.backend_scope_type = backend_scope_type, gcp.tcp_ssl_proxy_rule.backend_scope = backend_scope, gcp.tcp_ssl_proxy_rule.backend_target_name = backend_target_name, gcp.tcp_ssl_proxy_rule.project_id = project_id, gcp.tcp_ssl_proxy_rule.backend_type = backend_type
```

### Google TCP/SSL proxy fields

| Attribute | Type | Description | Examples |
| --- | --- | --- | --- |
| `backend_name` | string | (stable) The name of the backend group. | |
| `backend_scope` | string | (stable) The scope (zone or region) of the backend group. | |
| `backend_scope_type` | string | (stable) The type of the scope of the backend group. | `ZONE`; `REGION` |
| `backend_target_name` | string | (stable) The name of the backend target. | |
| `backend_target_type` | string | (stable) The type of the backend target. | `BACKEND_SERVICE` |
| `backend_type` | string | (stable) The type of the backend group. | `INSTANCE_GROUP`; `NETWORK_ENDPOINT_GROUP` |
| `child_of` | record | (stable) Relationship field that contains all `child_of`-relationships as nested fields.Opposite direction: `parent_of`**Relationships:**`string dt.entity.cloud:gcp:project` | |
| `customIconPath` | string | (stable) A custom icon property. | |
| `icon` | string | (stable) An icon property. | |
| `id` | string | (stable) The entity ID. Tags: `entity-id` | |
| `lifetime` | timeframe | (stable) A complex record that contains two number fields start and end representing the timestamps of the entity being seen for the first time and for the last time. DQL datatype Duration. | |
| `location` | string | (stable) The region on which TCP/SSL proxy is applied. | `global`; `us-central1` |
| `managementZones` | array | (stable) Managment zones this entity belongs to. | `Cloud: Google` |
| `project_id` | string | (stable) The identifier of the GCP project associated with this resource. | `my-gcp-project-id` |
| `target_proxy_name` | string | (stable) The name of the target TCP/SSL proxy. | |

## Google Uptime Check URL

### Query

Query entities in Grail.

```dql
fetch `dt.entity.cloud:gcp:uptime_url`
| fieldsadd gcp.resource.name=entity.name, entity.type, icon, id, managementZones
| fieldsadd gcp.uptime_url.project_id = project_id, gcp.uptime_url.host = host
```

### Google Uptime Check URL fields

| Attribute | Type | Description | Examples |
| --- | --- | --- | --- |
| `child_of` | record | (stable) Relationship field that contains all `child_of`-relationships as nested fields.Opposite direction: `parent_of`**Relationships:**`string dt.entity.cloud:gcp:project` | |
| `customIconPath` | string | (stable) A custom icon property. | |
| `host` | string | (stable) The hostname or IP address of the Google Uptime URL check. | |
| `icon` | string | (stable) An icon property. | |
| `id` | string | (stable) The entity ID. Tags: `entity-id` | |
| `managementZones` | array | (stable) Managment zones this entity belongs to. | `Cloud: Google` |
| `project_id` | string | (stable) The identifier of the GCP project associated with this resource. | `my-gcp-project-id` |
| `region` | string | (stable) The region in which the function is running. | |

## Google VM instance

### Query

Query entities in Grail.

```dql
fetch `dt.entity.cloud:gcp:gce_instance`
| fieldsadd gcp.resource.name=entity.name, entity.type, icon, id, managementZones
| fieldsadd gcp.project.id = project_id, gcp.gce_instance.zone = zone, gcp.gce_instance.instance_id = instance_id, gcp.gce_instance.instance_name = instance_name
```

### Google VM instance fields

| Attribute | Type | Description | Examples |
| --- | --- | --- | --- |
| `child_of` | record | (stable) Relationship field that contains all `child_of`-relationships as nested fields.Opposite direction: `parent_of`**Relationships:**`string dt.entity.cloud:gcp:project` | |
| `customIconPath` | string | (stable) A custom icon property. | |
| `icon` | string | (stable) An icon property. | |
| `id` | string | (stable) The entity ID. Tags: `entity-id` | |
| `instance_id` | string | (stable) The numeric VM instance identifier assigned by Compute Engine. | `4043249715513101616`; `6807016761191161008` |
| `instance_name` | string | (stable) The name of VM instance assigned by Compute Engine. | `gk2-ad-demo-cluster1-default-pool-1c7c6249-dl06`; `launcher-20231120203025415964151215101412` |
| `lifetime` | timeframe | (stable) A complex record that contains two number fields start and end representing the timestamps of the entity being seen for the first time and for the last time. DQL datatype Duration. | |
| `managementZones` | array | (stable) Managment zones this entity belongs to. | `Cloud: Google` |
| `project_id` | string | (stable) The identifier of the GCP project associated with this resource. | `my-gcp-project-id` |
| `zone` | string | (stable) The Compute Engine zone in which the VM is running. | `europe-west1-d`; `us-central1-b`; `us-central1-a`; `us-central1-f` |

## Google VPC Access connector

### Query

Query entities in Grail.

```dql
fetch `dt.entity.cloud:gcp:vpc_access_connector`
| fieldsadd gcp.resource.name=entity.name, entity.type, icon, id, managementZones
| fieldsadd gcp.vpc_access_connector.project_id = project_id, gcp.vpc_access_connector.region = region, gcp.vpc_access_connector.connector_id = connector_id
```

### Google VPC Access connector fields

| Attribute | Type | Description | Examples |
| --- | --- | --- | --- |
| `child_of` | record | (stable) Relationship field that contains all `child_of`-relationships as nested fields.Opposite direction: `parent_of`**Relationships:**`string dt.entity.cloud:gcp:project` | |
| `connector_id` | string | (stable) The identifier of the Google connector. | |
| `customIconPath` | string | (stable) A custom icon property. | |
| `icon` | string | (stable) An icon property. | |
| `id` | string | (stable) The entity ID. Tags: `entity-id` | |
| `managementZones` | array | (stable) Managment zones this entity belongs to. | `Cloud: Google` |
| `project_id` | string | (stable) The identifier of the GCP project associated with this resource. | `my-gcp-project-id` |
| `region` | string | (stable) The region in which the function is running. | |

## Google instance group

### Query

Query entities in Grail.

```dql
fetch `dt.entity.cloud:gcp:instance_group`
| fieldsadd gcp.resource.name=entity.name, entity.type, icon, id, managementZones
| fieldsadd gcp.region = location, gcp.instance_group.instance_group_id = instance_group_id, gcp.instance_group.project_id = project_id, gcp.instance_group.instance_group_name = instance_group_name
```

### Google instance group fields

| Attribute | Type | Description | Examples |
| --- | --- | --- | --- |
| `child_of` | record | (stable) Relationship field that contains all `child_of`-relationships as nested fields.Opposite direction: `parent_of`**Relationships:**`string dt.entity.cloud:gcp:project` | |
| `customIconPath` | string | (stable) A custom icon property. | |
| `icon` | string | (stable) An icon property. | |
| `id` | string | (stable) The entity ID. Tags: `entity-id` | |
| `instance_group_id` | string | (stable) The identifier of the instance group. | `1320111616171210543`; `191712101114111100` |
| `instance_group_name` | string | (stable) The name of the instance group. | `gk3-my-autopilot--pool-2-0d658ec6-grp`; `dataflow-kapitan-bomba--1697760000-1792-10191700-yqgy-harness` |
| `lifetime` | timeframe | (stable) A complex record that contains two number fields start and end representing the timestamps of the entity being seen for the first time and for the last time. DQL datatype Duration. | |
| `location` | string | (stable) The zone or region of the instance group. | `us-central1-c`; `us-central1`; `us-central1` |
| `managementZones` | array | (stable) Managment zones this entity belongs to. | `Cloud: Google` |
| `project_id` | string | (stable) The identifier of the GCP project associated with this resource. | `my-gcp-project-id` |

## Google reCAPTCHA Enterprise key

### Query

Query entities in Grail.

```dql
fetch `dt.entity.cloud:gcp:recaptcha_enterprise_key`
| fieldsadd gcp.resource.name=entity.name, entity.type, icon, id, managementZones
| fieldsadd gcp.recaptcha_enterprise_key.project_id = project_id, gcp.recaptcha_enterprise_key.region = region, gcp.recaptcha_enterprise_key.connector_id = connector_id
```

### Google reCAPTCHA Enterprise key fields

| Attribute | Type | Description | Examples |
| --- | --- | --- | --- |
| `child_of` | record | (stable) Relationship field that contains all `child_of`-relationships as nested fields.Opposite direction: `parent_of`**Relationships:**`string dt.entity.cloud:gcp:project` | |
| `connector_id` | string | (stable) The identifier of the Google connector. | |
| `customIconPath` | string | (stable) A custom icon property. | |
| `icon` | string | (stable) An icon property. | |
| `id` | string | (stable) The entity ID. Tags: `entity-id` | |
| `managementZones` | array | (stable) Managment zones this entity belongs to. | `Cloud: Google` |
| `project_id` | string | (stable) The identifier of the GCP project associated with this resource. | `my-gcp-project-id` |
| `region` | string | (stable) The region in which the function is running. | |

## HTTP check

Fields used for dt.entity.http_check.

### HTTP check fields

| Attribute | Type | Description | Examples |
| --- | --- | --- | --- |
| `assignedLocations` | array | (experimental) A list of assigned locations. | `['SYNTHETIC_LOCATION-22AAF80F0E2CAF4B', 'SYNTHETIC_LOCATION-0000000000000064']` |
| `calls` | record | (stable) Relationship field that contains all `calls`-relationships as nested fields.Opposite direction: `called_by`**Relationships:**`string[] dt.entity.service` | |
| `contains` | record | (stable) Relationship field that contains all `contains`-relationships as nested fields.Opposite direction: `belongs_to`**Relationships:**`string[] dt.entity.http_check_step` | |
| `createdBy` | string | (experimental) A string identifying the creator. | `jane.doe@dynatrace.com` |
| `customIconPath` | string | (stable) A custom icon property. | |
| `entity.name` | string | (resource) (stable) All entities have an entity.name field. The following fields will be considered in order to determine the value: `entity.customized_name`, `entity.conditional_name`, `entity.detected_name`. | `EasyTravel` |
| `entity.type` | string | (resource) (stable) The entity type. | `HTTP_CHECK` |
| `httpMonitorSubtype` | string | (stable) The subtype of the synthetic HTTP monitor, which indicates the resource requirements and capabilities of the monitor. | `HTTP`; `HIGH_RESOURCE` |
| `id` | string | (stable) The entity ID. Tags: `entity-id` | `HTTP_CHECK-A2C7B19E60E8812B` |
| `isEnabled` | boolean | (stable) If false, the corresponding entity is disabled. | `true` |
| `lastExecutionTimestamp` | long | (experimental) the timestamp of the latest execution. | `42` |
| `lastModificationSource` | string | (experimental) The source of the latest modification operation. | `webui`; `rest` |
| `lastModifiedBy` | string | (experimental) Identifies the one who made the latest modification. | `jane.doe@dynatrace.com` |
| `lifetime` | timeframe | (stable) A complex record that contains two number fields start and end representing the timestamps of the entity being seen for the first time and for the last time. DQL datatype Duration. | |
| `manuallyAssignedApplications` | array | (experimental) A list of manually assigned applications. | `['APPLICATION-5CB5CFDC37582832']` |
| `modificationTimestamp` | long | (experimental) The timestamp of the latest modification. | `42` |
| `monitors` | record | (stable) Relationship field that contains all `monitors`-relationships as nested fields.Opposite direction: `monitored_by`**Relationships:**`string[] dt.entity.application` | |
| `runs_on` | record | (stable) Relationship field that contains all `runs_on`-relationships as nested fields.Opposite direction: `runs`**Relationships:**`string[] dt.entity.synthetic_location` | |
| `steps` | array | (experimental) A list of steps. | `['HTTP_CHECK_STEP-E3B7B18230E88471', 'HTTP_CHECK_STEP-163DA8757CB84F76']` |
| `syntheticMonitorFrequency` | long | (experimental) The frequency of a Synthetic monitor in minutes. | `5` |
| `tags` | string[] | (experimental) A string array containing all string representations of tags that are assigned to the entity. This includes manual tags and auto tags. The string represention contains Context, Key and Value. | `['[context]key:value', 'key:value', 'value']` |

## HTTP check step

Fields used for dt.entity.http_check_step.

### HTTP check step fields

| Attribute | Type | Description | Examples |
| --- | --- | --- | --- |
| `belongs_to` | record | (stable) Relationship field that contains all `belongs_to`-relationships as nested fields.Opposite direction: `contains`**Relationships:**`string dt.entity.http_check` | |
| `customIconPath` | string | (stable) A custom icon property. | |
| `entity.name` | string | (resource) (stable) All entities have an entity.name field. The following fields will be considered in order to determine the value: `entity.customized_name`, `entity.conditional_name`, `entity.detected_name`. | `easyTravel` |
| `entity.type` | string | (resource) (stable) The entity type. | `host`; `service` |
| `id` | string | (stable) The entity ID. Tags: `entity-id` | |
| `lifetime` | timeframe | (stable) A complex record that contains two number fields start and end representing the timestamps of the entity being seen for the first time and for the last time. DQL datatype Duration. | |
| `sequenceNumber` | long | (stable) The sequence number of the step within the synthetic HTTP monitor, indicating the order of execution of the steps. | `42`; `5`; `1` |
| `tags` | string[] | (experimental) A string array containing all string representations of tags that are assigned to the entity. This includes manual tags and auto tags. The string represention contains Context, Key and Value. | `['[context]key:value', 'key:value', 'value']` |

## Host

Host performance is tracked across multiple Dynatrace pages, beginning with high-level health metrics on dashboard tiles and extending down to dedicated pages for each of your hosts.
A host refers to a physical or virtual machine that runs applications, services, and infrastructure components, whose performance and health are monitored to ensure system reliability and efficiency. The dt.entity.hosts table provides information about all monitored hosts.

### Host fields

| Attribute | Type | Description | Examples |
| --- | --- | --- | --- |
| `additionalSystemInfo` | record | (stable) Supplementary information about the monitored system. | `{'system.processor[0].frequency.max': '2500'}`; `{'system.processor[0].model': 'Intel(R) Xeon(R) Platinum 8175M CPU @ 2.50GHz'}`; `{'system.model': 'm5.large'}` |
| `autoInjection` | string | (stable) Status of automatic Process Agent injection | `ENABLED` |
| `awsNameTag` | string | (deprecated) AWS name tag. | |
| `azureComputeModeName` | string | (deprecated) Azure compute mode. | `DEDICATED` |
| `azureEnvironment` | string | (deprecated) Azure environment. | `AzurePublicCloud` |
| `azureHostNames` | array | (deprecated) Azure host names . | |
| `azureResourceGroupName` | string | (deprecated) Azure Resource Group name. | `my-resource-group` |
| `azureSiteNames` | array | (deprecated) Azure Site Names. | |
| `azureSku` | string | (deprecated) Azure SKU | `Basic` |
| `azureVmScaleSetName` | string | (deprecated) Azure VM Scale Set name. | `my-vmss` |
| `azureVmSizeLabel` | string | (deprecated) Azure VM size label. | `Standard_D4s_v3` |
| `azureZone` | string | (deprecated) Azure zone. | |
| `belongs_to` | record | (stable) Relationship field that contains all `belongs_to`-relationships as nested fields.Opposite direction: `contains`**Relationships:**`string dt.entity.auto_scaling_group``string dt.entity.aws_availability_zone``string dt.entity.azure_region``string dt.entity.azure_vm_scale_set``string dt.entity.bosh_deployment``string dt.entity.cf_foundation``string dt.entity.gcp_zone``string dt.entity.geoloc_site``string dt.entity.vmware_datacenter` | |
| `bitness` | string | (stable) Architecture of monitored entity, in terms of how many bits compose a basic value. | `64` |
| `boshAvailabilityZone` | string | (stable) BOSH availability zone, retrievied from /var/vcap on monitored host. | `eu-central-1b` |
| `boshDeploymentId` | string | (stable) BOSH depoloyment ID, retrievied from /var/vcap on monitored host. | `cf-c32ffe771e4ad26b9711` |
| `boshInstanceId` | string | (stable) BOSH instance ID, retrievied from /var/vcap on monitored host. | `1e336edc-af86-49f0-ac38-b840f661d24d` |
| `boshInstanceName` | string | (stable) BOSH instance name, retrievied from /var/vcap on monitored host. | `diego_database` |
| `boshName` | string | (stable) Name constructed from BOSH vcap metadata in form of name/id. | `mysql/fa96ff4c-8290-47ef-80c1-bbca9b4c699d` |
| `boshStemcellVersion` | string | (stable) Version of BOSH stemcell, retrievied from /var/vcap on monitored host. | `621.448` |
| `called_by` | record | (stable) Relationship field that contains all `called_by`-relationships as nested fields.Opposite direction: `calls`**Relationships:**`string[] dt.entity.aws_application_load_balancer``string[] dt.entity.aws_lambda_function``string[] dt.entity.aws_network_load_balancer``string[] dt.entity.azure_api_management_service``string[] dt.entity.azure_application_gateway``string[] dt.entity.azure_cosmos_db``string[] dt.entity.azure_event_hub_namespace``string[] dt.entity.azure_iot_hub``string[] dt.entity.azure_load_balancer``string[] dt.entity.azure_redis_cache``string[] dt.entity.azure_service_bus_namespace``string[] dt.entity.azure_sql_server``string[] dt.entity.azure_storage_account``string[] dt.entity.custom_device``string[] dt.entity.elastic_load_balancer``string[] dt.entity.host``string[] dt.entity.process_group_instance``string[] dt.entity.relational_database_service` | |
| `calls` | record | (stable) Relationship field that contains all `calls`-relationships as nested fields.Opposite direction: `called_by`**Relationships:**`string[] dt.entity.aws_application_load_balancer``string[] dt.entity.aws_network_load_balancer``string[] dt.entity.azure_api_management_service``string[] dt.entity.azure_application_gateway``string[] dt.entity.azure_cosmos_db``string[] dt.entity.azure_event_hub_namespace``string[] dt.entity.azure_iot_hub``string[] dt.entity.azure_load_balancer``string[] dt.entity.azure_redis_cache``string[] dt.entity.azure_service_bus_namespace``string[] dt.entity.azure_sql_server``string[] dt.entity.azure_storage_account``string[] dt.entity.custom_device``string[] dt.entity.elastic_load_balancer``string[] dt.entity.host``string[] dt.entity.relational_database_service` | |
| `cloudPlatformVendorVersion` | string | (experimental) A cloudPlatformVendorVersion property. | |
| `cloudType` | string | (stable) Cloud provider or type, as discovered by OneAgent. | `EC2`; `AZURE`; `GOOGLE_CLOUD_PLATFORM` |
| `clustered_by` | record | (stable) Relationship field that contains all `clustered_by`-relationships as nested fields.Opposite direction: `cluster_of`**Relationships:**`string dt.entity.kubernetes_cluster` | |
| `contains` | record | (stable) Relationship field that contains all `contains`-relationships as nested fields.Opposite direction: `belongs_to`**Relationships:**`string dt.entity.azure_function_app``string dt.entity.azure_web_app``string[] dt.entity.container_group_instance``string[] dt.entity.disk``string dt.entity.kubernetes_node``string[] dt.entity.network_interface``string dt.entity.openstack_availability_zone``string[] dt.entity.process_group_instance` | |
| `cpuCores` | long | (experimental) Number of CPU cores on monitored host. | `4` |
| `customHostMetadata` | array | (stable) A collection of additional metadata information imported to Dynatrace. The value in square bracket represents source of this property. It is followed by key-value pair, separated by colon. | `[ENVIRONMENT]OperatorVersion:v0.9.0`; `[GOOGLE_COMPUTE_ENGINE]cluster-name:ext-demo1` |
| `customIconPath` | string | (stable) A custom icon property. | |
| `dnsNames` | array | (experimental) A dnsNames property. | |
| `ebpfHasPublicTraffic` | boolean | (stable) Indicates whether the entity has public traffic detected via eBPF Discovery. | `true` |
| `entity.conditional_name` | string | (resource) (stable) The entity name as defined by conditional naming rules. This name will be calculated based on a rules on the cluster side. | `Cl-Prod1 Ser-1` |
| `entity.customized_name` | string | (resource) (stable) The entity name as defined in the entity settings screen. This name is statically defined by the user for a particular entity. | `Host 1234` |
| `entity.detected_name` | string | (resource) (stable) The entity name as detected by Dynatrace or defined by the data source of the entity. Depending on the entity type this can involve different heuristics. | `ip-10-100-200-5.eu-west-1.compute.internal` |
| `entity.name` | string | (resource) (stable) All entities have an entity.name field. The following fields will be considered in order to determine the value: `entity.customized_name`, `entity.conditional_name`, `entity.detected_name`. | `easyTravel` |
| `entity.type` | string | (resource) (stable) The entity type. | `host`; `service` |
| `gceHostName` | string | (stable) GCE host name, retrieved from instance metadata service. | `gke-keptn-demo1-cos-bd5b5ae9-fk69.c.dynatrace-demoability.internal` |
| `gceInstanceId` | string | (stable) GCE id, retrieved from instance metadata service. | `7395358062463303481` |
| `gceInstanceName` | string | (stable) GCE instance name, retrieved from instance metadata service. | `gke-keptn-demo1-cos-bd5b5ae9-fk69` |
| `gceMachineType` | string | (stable) GCE machine-type, retrieved from instance metadata service. | `n2-highcpu-8` |
| `gceNumericProjectId` | string | (stable) GCE numeric-project-id, retrieved from instance metadata service. | `gceNumericProjectId` |
| `gceProjectId` | string | (stable) GCE project-id, retrieved from instance metadata service. | `dynatrace-demoability` |
| `gcePublicIpAddresses` | array | (stable) Public IP addresses, based on network-interfaces instance metadata. | `35.188.50.71`; `35.226.180.68`; `34.31.75.83` |
| `gcpZone` | string | (stable) GCP zone, retrieved from instance metadata service. | |
| `hasPublicTraffic` | boolean | (stable) Indicates whether the entity has public traffic. | `true` |
| `hypervisorType` | string | (stable) Discovered virtualization hypervisor. | `KVM`; `VMWARE` |
| `id` | string | (stable) The entity ID. Tags: `entity-id` | |
| `installerPotentialProblem` | boolean | (stable) Last AutoUpdate was not successful for unclear reason, so a potential problem was created for this entity. | `false` |
| `installerSupportAlert` | boolean | (stable) Last AutoUpdate was not successful, installer sent specific reason (e.g. needs more disk space). | `true` |
| `installerTrackedDownload` | boolean | (stable) AutoUpdate is currently tracked for this entity. | `true` |
| `installerVersion` | string | (stable) Version of DynatraceOneAgent installer used to monitor this entity. | `1.277.165.20231024-150054` |
| `instance_of` | record | (stable) Relationship field that contains all `instance_of`-relationships as nested fields.Opposite direction: `instantiates`**Relationships:**`string dt.entity.host_group` | |
| `ipAddress` | array | (stable) An array of IP addresses. | `10.150.160.2`; `10.150.160.3` |
| `isMonitoringCandidate` | boolean | (stable) If true, this host is not monitored by OneAgent. Only some fields are available, depending on discovery method. | `true` |
| `kubernetesLabels` | record | (stable) Record containing lables retrieved from Kubernetes integration. | |
| `lifetime` | timeframe | (stable) A complex record that contains two number fields start and end representing the timestamps of the entity being seen for the first time and for the last time. DQL datatype Duration. | |
| `logFileStatus` | record | (experimental) A logFileStatus property. | |
| `logPathLastUpdate` | record | (experimental) A logPathLastUpdate property. | |
| `logSourceState` | record | (experimental) A logSourceState property. | |
| `logicalCpuCores` | long | (experimental) Logical CPU cores on monitored host. | `8` |
| `logicalCpus` | long | (experimental) Logical CPUs on monitored host. Applies to AIX LPARs. | `8` |
| `macAddresses` | array | (stable) A macAddresses property. | |
| `managementZones` | array | (stable) Managment zones this entity belongs to. | `Cloud: Google` |
| `memoryTotal` | long | (experimental) Total memory of monitored host, expressed in bytes. | `8141684736` |
| `monitoringMode` | string | (stable) Monitoring mode of OneAgent used to monitor this entity. | `FULL_STACK`; `INFRASTRUCTURE` |
| `networkZone` | string | (experimental) A discovered network zone. | `demo-ocp` |
| `oneAgentCustomHostName` | string | (stable) The custom name defined in OneAgent config. | |
| `osArchitecture` | string | (stable) Architecture of the CPU, discovered from the operating system. | `X86` |
| `osServices` | array | (stable) Operating System Services discovered on monitored host. A collection of fields describing os services. | `{dt.osservice.name=AudioEndpointBuilder, dt.osservice.startup_type=auto, dt.entity.process_group_instance=PROCESS_GROUP_INSTANCE-EC605583F53D92DD, dt.osservice.display_name=Windows Audio Endpoint Builder, dt.osservice.path=C:\Windows\System32\svchost.exe, dt.osservice.manufacturer=Microsoft Corporation, dt.osservice.status=running, dt.osservice.alerting=true}` |
| `osType` | string | (stable) Type of discovered operating system. | `LINUX`; `WINDOWS` |
| `osVersion` | string | (stable) Version of discovered operating system. | `Ubuntu 16.04.7 LTS (Xenial Xerus) (kernel 4.15.0-206-generic)`; `Windows Server 2022 Datacenter 21H2 2009, ver. 10.0.20348` |
| `paasMemoryLimit` | long | (experimental) Memory limit for host monitored by standalone code module. | `2047` |
| `paasVendorType` | string | (stable) Vendor type discovered for host monitored by standalone code module. | `AZURE_WEBSITES` |
| `physicalMemory` | long | (experimental) Physical memory of monitored host, expressed in bytes. | `8141684736` |
| `runs` | record | (stable) Relationship field that contains all `runs`-relationships as nested fields.Opposite direction: `runs_on`**Relationships:**`string[] dt.entity.openstack_vm``string[] dt.entity.process_group``string[] dt.entity.queue_instance``string[] dt.entity.service``string[] dt.entity.service_instance` | |
| `runs_on` | record | (stable) Relationship field that contains all `runs_on`-relationships as nested fields.Opposite direction: `runs`**Relationships:**`string dt.entity.azure_vm``string[] dt.entity.custom_device``string dt.entity.ec2_instance``string dt.entity.google_compute_engine``string dt.entity.hypervisor``string dt.entity.openstack_vm``string dt.entity.virtualmachine` | |
| `simultaneousMultithreading` | long | (experimental) Number of threads for AIX Simultaneous Multithreading feature. | `4` |
| `softwareTechnologies` | array | (stable) A collection of software technologies relevant for given entity. It can describe role of given entity, but also includes supplementary technologies used, such as known third party libraries. Each technology is a triplet of type, edition and version. | `type:DOTNET,edition:.NET Framework,version:4.8.9139.0`; `type:KUBERNETES,edition:worker,version:null` |
| `standalone` | boolean | (experimental) True, if given host is monitored only by standalone code modules. | `true` |
| `standaloneSpecialAgentsOnly` | boolean | (experimental) True, if given host is monitored only by standalone code modules. | `true` |
| `state` | string | (experimental) State related to availability monitoring. | `RUNNING` |
| `tags` | string[] | (experimental) A string array containing all string representations of tags that are assigned to the entity. This includes manual tags and auto tags. The string represention contains Context, Key and Value. | `['[context]key:value', 'key:value', 'value']` |
| `virtualCpus` | long | (experimental) A number of virtual CPUs for AIX LPAR. | `2` |
| `zosCPUModelNumber` | string | (experimental) A zosCPUModelNumber property. | |
| `zosCPUSerialNumber` | string | (experimental) A zosCPUSerialNumber property. | |
| `zosLparName` | string | (experimental) A zosLparName property. | |
| `zosSystemName` | string | (experimental) A zosSystemName property. | |
| `zosTotalGeneralPurposeProcessors` | long | (experimental) A zosTotalGeneralPurposeProcessors property. | `42` |
| `zosTotalPhysicalMemory` | long | (experimental) A zosTotalPhysicalMemory property. | `42` |
| `zosTotalZiipProcessors` | long | (experimental) A zosTotalZiipProcessors property. | `42` |
| `zosVirtualization` | string | (experimental) A zosVirtualization property. | |

## Host group

Fields used for dt.entity.host_group.

### Host group fields

| Attribute | Type | Description | Examples |
| --- | --- | --- | --- |
| `customIconPath` | string | (stable) A custom icon property. | |
| `entity.conditional_name` | string | (resource) (stable) The entity name as defined by conditional naming rules. This name will be calculated based on a rules on the cluster side. | `Cl-Prod1 Ser-1` |
| `entity.customized_name` | string | (resource) (stable) The entity name as defined in the entity settings screen. This name is statically defined by the user for a particular entity. | `Host 1234` |
| `entity.detected_name` | string | (resource) (stable) The entity name as detected by Dynatrace or defined by the data source of the entity. Depending on the entity type this can involve different heuristics. | `ip-10-100-200-5.eu-west-1.compute.internal` |
| `entity.name` | string | (resource) (stable) All entities have an entity.name field. The following fields will be considered in order to determine the value: `entity.customized_name`, `entity.conditional_name`, `entity.detected_name`. | `easyTravel` |
| `entity.type` | string | (resource) (stable) The entity type. | `host`; `service` |
| `group_of` | record | (stable) Relationship field that contains all `group_of`-relationships as nested fields.Opposite direction: `groups`**Relationships:**`string[] dt.entity.process_group``string[] dt.entity.process_group_instance` | |
| `id` | string | (stable) The entity ID. Tags: `entity-id` | |
| `instantiates` | record | (stable) Relationship field that contains all `instantiates`-relationships as nested fields.Opposite direction: `instance_of`**Relationships:**`string[] dt.entity.host` | |
| `lifetime` | timeframe | (stable) A complex record that contains two number fields start and end representing the timestamps of the entity being seen for the first time and for the last time. DQL datatype Duration. | |
| `managementZones` | array | (stable) Managment zones this entity belongs to. | `Cloud: Google` |
| `tags` | string[] | (experimental) A string array containing all string representations of tags that are assigned to the entity. This includes manual tags and auto tags. The string represention contains Context, Key and Value. | `['[context]key:value', 'key:value', 'value']` |

## Kubernetes cluster

Fields used for dt.entity.kubernetes_cluster.

### Kubernetes cluster fields

| Attribute | Type | Description | Examples |
| --- | --- | --- | --- |
| `activeGateId` | string | (stable) The ID of the ActiveGate monitoring the Kubernetes cluster. | `0xa72f286e` |
| `activeGateVersion` | string | (stable) Version of the ActiveGate monitoring the Kubernetes cluster. | `1.287.0.20240214-093858` |
| `awsNameTag` | string | (deprecated) AWS name tag. | |
| `boshName` | string | (stable) Name constructed from BOSH vcap metadata in form of name/id. | `mysql/fa96ff4c-8290-47ef-80c1-bbca9b4c699d` |
| `cluster_of` | record | (stable) Relationship field that contains all `cluster_of`-relationships as nested fields.Opposite direction: `clustered_by`**Relationships:**`string[] dt.entity.cloud_application``string[] dt.entity.cloud_application_instance``string[] dt.entity.cloud_application_namespace``string[] dt.entity.host``string[] dt.entity.kubernetes_node``string[] dt.entity.kubernetes_service``string[] dt.entity.service` | |
| `contains` | record | (stable) Relationship field that contains all `contains`-relationships as nested fields.Opposite direction: `belongs_to`**Relationships:**`string[] dt.entity.container_group_instance` | |
| `customIconPath` | string | (stable) A custom icon property. | |
| `entity.conditional_name` | string | (resource) (stable) The entity name as defined by conditional naming rules. This name will be calculated based on a rules on the cluster side. | `Cl-Prod1 Ser-1` |
| `entity.customized_name` | string | (resource) (stable) The entity name as defined in the entity settings screen. This name is statically defined by the user for a particular entity. | `Host 1234` |
| `entity.detected_name` | string | (resource) (stable) The entity name as detected by Dynatrace or defined by the data source of the entity. Depending on the entity type this can involve different heuristics. | `ip-10-100-200-5.eu-west-1.compute.internal` |
| `entity.name` | string | (resource) (stable) All entities have an entity.name field. The following fields will be considered in order to determine the value: `entity.customized_name`, `entity.conditional_name`, `entity.detected_name`. | `easyTravel` |
| `entity.type` | string | (resource) (stable) The entity type. | `host`; `service` |
| `gcpZone` | string | (stable) GCP zone, retrieved from instance metadata service. | |
| `icon` | string | (stable) An icon property. | |
| `id` | string | (stable) The entity ID. Tags: `entity-id` | |
| `kubernetesClusterId` | string | (stable) A kubernetesClusterId property. | |
| `kubernetesDistribution` | string | (stable) A kubernetesDistribution property. | |
| `lifetime` | timeframe | (stable) A complex record that contains two number fields start and end representing the timestamps of the entity being seen for the first time and for the last time. DQL datatype Duration. | |
| `managementZones` | array | (stable) Managment zones this entity belongs to. | `Cloud: Google` |
| `oneAgentCustomHostName` | string | (stable) The custom name defined in OneAgent config. | |
| `tags` | string[] | (experimental) A string array containing all string representations of tags that are assigned to the entity. This includes manual tags and auto tags. The string represention contains Context, Key and Value. | `['[context]key:value', 'key:value', 'value']` |

## Kubernetes node

Fields used for dt.entity.kubernetes_node.

### Kubernetes node fields

| Attribute | Type | Description | Examples |
| --- | --- | --- | --- |
| `awsNameTag` | string | (deprecated) AWS name tag. | |
| `belongs_to` | record | (stable) Relationship field that contains all `belongs_to`-relationships as nested fields.Opposite direction: `contains`**Relationships:**`string dt.entity.host` | |
| `boshName` | string | (stable) Name constructed from BOSH vcap metadata in form of name/id. | `mysql/fa96ff4c-8290-47ef-80c1-bbca9b4c699d` |
| `clustered_by` | record | (stable) Relationship field that contains all `clustered_by`-relationships as nested fields.Opposite direction: `cluster_of`**Relationships:**`string dt.entity.kubernetes_cluster` | |
| `customIconPath` | string | (stable) A custom icon property. | |
| `entity.conditional_name` | string | (resource) (stable) The entity name as defined by conditional naming rules. This name will be calculated based on a rules on the cluster side. | `Cl-Prod1 Ser-1` |
| `entity.customized_name` | string | (resource) (stable) The entity name as defined in the entity settings screen. This name is statically defined by the user for a particular entity. | `Host 1234` |
| `entity.detected_name` | string | (resource) (stable) The entity name as detected by Dynatrace or defined by the data source of the entity. Depending on the entity type this can involve different heuristics. | `ip-10-100-200-5.eu-west-1.compute.internal` |
| `entity.name` | string | (resource) (stable) All entities have an entity.name field. The following fields will be considered in order to determine the value: `entity.customized_name`, `entity.conditional_name`, `entity.detected_name`. | `easyTravel` |
| `entity.type` | string | (resource) (stable) The entity type. | `host`; `service` |
| `gcpZone` | string | (stable) GCP zone, retrieved from instance metadata service. | |
| `icon` | string | (stable) An icon property. | |
| `id` | string | (stable) The entity ID. Tags: `entity-id` | |
| `internalIpAddresses` | array | (stable) An internalIpAddresses property. | |
| `ipAddress` | array | (stable) An array of IP addresses. | `10.150.160.2`; `10.150.160.3` |
| `kubeletVersion` | string | (stable) A kubeletVersion property. | |
| `kubernetesConditions` | record | (stable) A kubernetesConditions property. | |
| `kubernetesLabels` | record | (stable) Record containing lables retrieved from Kubernetes integration. | |
| `kubernetesNodeConditions` | record | (stable) A kubernetesNodeConditions property. | |
| `kubernetesNodeCordoned` | boolean | (stable) A kubernetesNodeCordoned property. | `true` |
| `kubernetesNodeRoles` | array | (stable) A kubernetesNodeRoles property. | |
| `kubernetesNodeStates` | array | (stable) A kubernetesNodeStates property. | |
| `kubernetesNodeUid` | string | (stable) A kubernetesNodeUid property. | |
| `kubernetesProviderType` | string | (stable) A kubernetesProviderType property. | |
| `lifetime` | timeframe | (stable) A complex record that contains two number fields start and end representing the timestamps of the entity being seen for the first time and for the last time. DQL datatype Duration. | |
| `managementZones` | array | (stable) Managment zones this entity belongs to. | `Cloud: Google` |
| `oneAgentCustomHostName` | string | (stable) The custom name defined in OneAgent config. | |
| `osArchitecture` | string | (stable) The Architecture reported by the node. | `X86` |
| `osInfo` | string | (stable) Additional info about Operating System of the node (e.g. image). | `Ubuntu 16.04.5 LTS` |
| `osType` | string | (stable) The Operating System reported by the node. | `LINUX`; `WINDOWS` |
| `osVersion` | string | (stable) Kernel Version reported by the node. | `5.15.133+` |
| `runs` | record | (stable) Relationship field that contains all `runs`-relationships as nested fields.Opposite direction: `runs_on`**Relationships:**`string[] dt.entity.cloud_application_instance` | |
| `tags` | string[] | (experimental) A string array containing all string representations of tags that are assigned to the entity. This includes manual tags and auto tags. The string represention contains Context, Key and Value. | `['[context]key:value', 'key:value', 'value']` |

## Kubernetes service

Fields used for dt.entity.kubernetes_service.

### Kubernetes service fields

| Attribute | Type | Description | Examples |
| --- | --- | --- | --- |
| `awsNameTag` | string | (deprecated) AWS name tag. | |
| `balances` | record | (stable) Relationship field that contains all `balances`-relationships as nested fields.Opposite direction: `balanced_by`**Relationships:**`string[] dt.entity.cloud_application``string[] dt.entity.cloud_application_instance` | |
| `belongs_to` | record | (stable) Relationship field that contains all `belongs_to`-relationships as nested fields.Opposite direction: `contains`**Relationships:**`string dt.entity.cloud_application_namespace` | |
| `boshName` | string | (stable) Name constructed from BOSH vcap metadata in form of name/id. | `mysql/fa96ff4c-8290-47ef-80c1-bbca9b4c699d` |
| `called_by` | record | (stable) Relationship field that contains all `called_by`-relationships as nested fields.Opposite direction: `calls`**Relationships:**`string[] dt.entity.cloud_application` | |
| `cloudApplicationLabels` | record | (stable) A cloudApplicationLabels property. | |
| `cloudNetworkServicePort` | record | (stable) A cloudNetworkServicePort property. | |
| `cloudNetworkServiceType` | string | (stable) A cloudNetworkServiceType property. | |
| `clustered_by` | record | (stable) Relationship field that contains all `clustered_by`-relationships as nested fields.Opposite direction: `cluster_of`**Relationships:**`string dt.entity.kubernetes_cluster` | |
| `customIconPath` | string | (stable) A custom icon property. | |
| `entity.conditional_name` | string | (resource) (stable) The entity name as defined by conditional naming rules. This name will be calculated based on a rules on the cluster side. | `Cl-Prod1 Ser-1` |
| `entity.customized_name` | string | (resource) (stable) The entity name as defined in the entity settings screen. This name is statically defined by the user for a particular entity. | `Host 1234` |
| `entity.detected_name` | string | (resource) (stable) The entity name as detected by Dynatrace or defined by the data source of the entity. Depending on the entity type this can involve different heuristics. | `ip-10-100-200-5.eu-west-1.compute.internal` |
| `entity.name` | string | (resource) (stable) All entities have an entity.name field. The following fields will be considered in order to determine the value: `entity.customized_name`, `entity.conditional_name`, `entity.detected_name`. | `easyTravel` |
| `entity.type` | string | (resource) (stable) The entity type. | `host`; `service` |
| `externalName` | string | (stable) An externalName property. | |
| `gcpZone` | string | (stable) GCP zone, retrieved from instance metadata service. | |
| `icon` | string | (stable) An icon property. | |
| `id` | string | (stable) The entity ID. Tags: `entity-id` | |
| `internalIpAddresses` | array | (stable) An internalIpAddresses property. | |
| `ipAddress` | array | (stable) An array of IP addresses. | `10.150.160.2`; `10.150.160.3` |
| `kubernetesLabels` | record | (stable) Record containing lables retrieved from Kubernetes integration. | |
| `lifetime` | timeframe | (stable) A complex record that contains two number fields start and end representing the timestamps of the entity being seen for the first time and for the last time. DQL datatype Duration. | |
| `managementZones` | array | (stable) Managment zones this entity belongs to. | `Cloud: Google` |
| `namespaceName` | string | (stable) The k8s namespace name. See also 'k8s.namespace.name'. | |
| `oneAgentCustomHostName` | string | (stable) The custom name defined in OneAgent config. | |
| `resourceCreationTimestamp` | timestamp | (stable) A resourceCreationTimestamp property. | |
| `tags` | string[] | (experimental) A string array containing all string representations of tags that are assigned to the entity. This includes manual tags and auto tags. The string represention contains Context, Key and Value. | `['[context]key:value', 'key:value', 'value']` |

## Microsoft Active Directory Domain

### Query

Query entities in Grail.

```dql
fetch `dt.entity.cloud:gcp:microsoft_ad_domain`
| fieldsadd gcp.resource.name=entity.name, entity.type, icon, id, managementZones
| fieldsadd gcp.microsoft_ad_domain.project_id = project_id, gcp.microsoft_ad_domain.location = location, gcp.microsoft_ad_domain.fqdn = fqdn
```

### Microsoft Active Directory Domain fields

| Attribute | Type | Description | Examples |
| --- | --- | --- | --- |
| `child_of` | record | (stable) Relationship field that contains all `child_of`-relationships as nested fields.Opposite direction: `parent_of`**Relationships:**`string dt.entity.cloud:gcp:project` | |
| `customIconPath` | string | (stable) A custom icon property. | |
| `fqdn` | string | (stable) The fully qualified domain name of the Active Directory Domain. | |
| `icon` | string | (stable) An icon property. | |
| `id` | string | (stable) The entity ID. Tags: `entity-id` | |
| `location` | string | (stable) The zone or region for the autoscaler | `us-central1` |
| `managementZones` | array | (stable) Managment zones this entity belongs to. | `Cloud: Google` |
| `project_id` | string | (stable) The identifier of the GCP project associated with this resource. | `my-gcp-project-id` |

## Mobile application

Entity of a RUM mobile application.

### Mobile application fields

| Attribute | Type | Description | Examples |
| --- | --- | --- | --- |
| `calls` | record | (stable) Relationship field that contains all `calls`-relationships as nested fields.Opposite direction: `called_by`**Relationships:**`string[] dt.entity.service` | |
| `customIconPath` | string | (stable) A custom icon property. | |
| `entity.name` | string | (resource) (stable) All entities have an entity.name field. The following fields will be considered in order to determine the value: `entity.customized_name`, `entity.conditional_name`, `entity.detected_name`. | `easyTravel` |
| `entity.type` | string | (resource) (stable) The entity type. | `host`; `service` |
| `id` | string | (stable) The entity ID. Tags: `entity-id` | |
| `lifetime` | timeframe | (stable) A complex record that contains two number fields start and end representing the timestamps of the entity being seen for the first time and for the last time. DQL datatype Duration. | |
| `managementZones` | array | (stable) Managment zones this entity belongs to. | `Cloud: Google` |
| `mobileOsFamily` | array | (stable) Contains the operating systems detected on the mobile application. Possible values are ANDROID, IOS, WINDOWS, OTHER, LINUX, MAC_OS, TVOS. | `['ANDROID', 'IOS', 'TVOS']` |
| `tags` | string[] | (experimental) A string array containing all string representations of tags that are assigned to the entity. This includes manual tags and auto tags. The string represention contains Context, Key and Value. | `['[context]key:value', 'key:value', 'value']` |

## Multiprotocol monitor

Fields used for dt.entity.multiprotocol_monitor.

### Multiprotocol monitor fields

| Attribute | Type | Description | Examples |
| --- | --- | --- | --- |
| `assignedLocations` | array | (experimental) A list of assigned locations. | `['SYNTHETIC_LOCATION-22AAF80F0E2CAF4B', 'SYNTHETIC_LOCATION-0000000000000064']` |
| `createdBy` | string | (experimental) A string identifying the creator. | `jane.doe@dynatrace.com` |
| `customIconPath` | string | (stable) A custom icon property. | |
| `entity.name` | string | (resource) (stable) All entities have an entity.name field. The following fields will be considered in order to determine the value: `entity.customized_name`, `entity.conditional_name`, `entity.detected_name`. | `Lab network availability` |
| `entity.type` | string | (resource) (stable) The entity type. | `MULTIPROTOCOL_MONITOR` |
| `id` | string | (stable) The entity ID. Tags: `entity-id` | `MULTIPROTOCOL_MONITOR-793019F0A907DB38` |
| `isEnabled` | boolean | (stable) If false, the corresponding entity is disabled. | `true` |
| `lastExecutionTimestamp` | long | (experimental) the timestamp of the latest execution. | `42` |
| `lastModificationSource` | string | (experimental) The source of the latest modification operation. | `webui`; `rest` |
| `lastModifiedBy` | string | (experimental) Identifies the one who made the latest modification. | `jane.doe@dynatrace.com` |
| `lifetime` | timeframe | (stable) A complex record that contains two number fields start and end representing the timestamps of the entity being seen for the first time and for the last time. DQL datatype Duration. | |
| `modificationTimestamp` | long | (experimental) The timestamp of the latest modification. | `42` |
| `monitors` | record | (stable) Relationship field that contains all `monitors`-relationships as nested fields.Opposite direction: `monitored_by`**Relationships:**`string[] dt.entity.host` | |
| `multiProtocolMonitorSubtype` | string | (experimental) The subtype of a Synthetic multi-protocol monitor. | `TCP`; `ICMP`; `DNS` |
| `runs_on` | record | (stable) Relationship field that contains all `runs_on`-relationships as nested fields.Opposite direction: `runs`**Relationships:**`string[] dt.entity.synthetic_location` | |
| `steps` | array | (experimental) A list of steps. | `['1', '2', '3']` |
| `syntheticMonitorFrequency` | long | (experimental) The frequency of a Synthetic monitor in minutes. | `5` |
| `tags` | string[] | (experimental) A string array containing all string representations of tags that are assigned to the entity. This includes manual tags and auto tags. The string represention contains Context, Key and Value. | `['[context]key:value', 'key:value', 'value']` |

## Network device

Fields used for dt.entity.network:device.

### Query

Query network devices.

```dql
fetch `dt.entity.network:device`
```

Query network devices that are not yet monitored, along with the recommended Dynatrace extension.

```dql
fetch `dt.entity.network:device`
| filter devMonitoringMode == "Discovery"
| fields entity.name, dt.ip_addresses
```

### Network device fields

| Attribute | Type | Description | Examples |
| --- | --- | --- | --- |
| `calls` | record | (stable) Relationship field that contains all `calls`-relationships as nested fields.Opposite direction: `called_by`**Relationships:**`string[] dt.entity.network_device` | |
| `customIconPath` | string | (stable) A custom icon property. | |
| `devDescription` | string | (experimental) The textual description of a network device. This value should include the full name and version identification of the system's hardware type, software operating-system, and networking software. It is mandatory that this only contain printable ASCII characters. | `APC Web/SNMP Management Card (MB:v4.1.0 PF:v6.7.2 PN:apc_hw05_aos_672.bin AF1:v6.7.2 AN1:apc_hw05_rpdu2g_672.bin MN:AP7902B HR:B2 SN: 5A1551F39430 MD:10/07/2018)` |
| `devMonitoringMode` | string | (experimental) Type of monitoring enabled for a given network device. | `Discovery` |
| `devSysContact` | string | (experimental) The textual identification of the contact person for this network device, together with information on how to contact this person. | `John Doe`; `john.doe@dummy.corp`; `John Doe (john.doe@dummy.corp)` |
| `devSysLocation` | string | (experimental) The physical location of this network device. | `Data Center 01` |
| `devSysObjectId` | string | (experimental) Value of the sysObjectID OID for a network device. | `1.3.6.1.4.1.318.1.3.4.8` |
| `devType` | string | (experimental) Type of the device. | `cisco-catalyst`; `cisco-nexus` |
| `dt.dns_names` | array | (experimental) An array of device DNS names. | `device-1.mycompany.corp` |
| `dt.ip_addresses` | array | (experimental) Array of IP addresses. | `['192.168.0.1', '10.10.10.10']`; `['10.10.10.10']`; `['2001:0000:130F:0000:0000:09C0:876A:130B']` |
| `dt.listen_ports` | array | (experimental) An array of open listen ports. | `50000`; `50001`; `50002`; `50003` |
| `entity.name` | string | (resource) (stable) All entities have an entity.name field. The following fields will be considered in order to determine the value: `entity.customized_name`, `entity.conditional_name`, `entity.detected_name`. | `easyTravel` |
| `entity.type` | string | (resource) (stable) The entity type. | `host`; `service` |
| `extCfgGroupLabel` | string | (experimental) Network device discovery group label. | `Core switches` |
| `extCfgLabel` | string | (experimental) Network device discovery configuration label (monitoring configuration description). | `NY DC` |
| `extDefaultExtension` | string | (experimental) Recommended Dynatrace extension for monitoring a network device. | `com.dynatrace.extension.snmp-generic-cisco-device` |
| `lldpChassisId` | string | (experimental) The Chassis ID value this device advertises in LLDP (network discovery) packets. | `00:11:22:33:44:55`; `XT-123GX54` |
| `runs` | record | (stable) Relationship field that contains all `runs`-relationships as nested fields.Opposite direction: `runs_on`**Relationships:**`string[] dt.entity.network_interface_generic``string[] dt.entity.network_port` | |

## Network interface

Fields used for dt.entity.network_interface.

### Network interface fields

| Attribute | Type | Description | Examples |
| --- | --- | --- | --- |
| `belongs_to` | record | (stable) Relationship field that contains all `belongs_to`-relationships as nested fields.Opposite direction: `contains`**Relationships:**`string dt.entity.host``string dt.entity.hypervisor` | |
| `customIconPath` | string | (stable) A custom icon property. | |
| `entity.customized_name` | string | (resource) (stable) The entity name as defined in the entity settings screen. This name is statically defined by the user for a particular entity. | `Host 1234` |
| `entity.detected_name` | string | (resource) (stable) The entity name as detected by Dynatrace or defined by the data source of the entity. Depending on the entity type this can involve different heuristics. | `ip-10-100-200-5.eu-west-1.compute.internal` |
| `entity.name` | string | (resource) (stable) All entities have an entity.name field. The following fields will be considered in order to determine the value: `entity.customized_name`, `entity.conditional_name`, `entity.detected_name`. | `easyTravel` |
| `entity.type` | string | (resource) (stable) The entity type. | `host`; `service` |
| `id` | string | (stable) The entity ID. Tags: `entity-id` | |
| `ipAddress` | array | (stable) An array of IP addresses. | `10.150.160.2`; `10.150.160.3` |
| `lifetime` | timeframe | (stable) A complex record that contains two number fields start and end representing the timestamps of the entity being seen for the first time and for the last time. DQL datatype Duration. | |
| `macAddress` | string | (stable) MAC address. | `4C:03:4F:5B:E8:89` |
| `networkInterfaceSpeed` | long | (stable) Speed of the network interface, expressed in bits per second. | `516000000` |
| `tags` | string[] | (experimental) A string array containing all string representations of tags that are assigned to the entity. This includes manual tags and auto tags. The string represention contains Context, Key and Value. | `['[context]key:value', 'key:value', 'value']` |

## Network interface (generic)

Fields used for dt.entity.network:interface

### Query

Query generic network interfaces.

```dql
fetch `dt.entity.network:interface`
```

Query generic network interfaces along with their status.

```dql
fetch `dt.entity.network:interface`
| fieldsAdd entity.name
```

Chart the inbound traffic (in bytes per second) for all generic network interfaces.

```dql
timeseries traffic_in = avg(com.dynatrace.extension.network_device.if.bytes_in.count, rate:1s),
  by: { `dt.entity.network:interface` }
```

### Network interface fields

| Attribute | Type | Description | Examples |
| --- | --- | --- | --- |
| `calls` | record | (stable) Relationship field that contains all `calls`-relationships as nested fields.Opposite direction: `called_by`**Relationships:**`string[] dt.entity.network_interface_generic``string[] dt.entity.network_device` | |
| `child_of` | record | (stable) Relationship field that contains all `child_of`-relationships as nested fields.Opposite direction: `parent_of`**Relationships:**`string dt.entity.network_port` | |
| `customIconPath` | string | (stable) A custom icon property. | |
| `entity.name` | string | (resource) (stable) All entities have an entity.name field. The following fields will be considered in order to determine the value: `entity.customized_name`, `entity.conditional_name`, `entity.detected_name`. | `easyTravel` |
| `entity.type` | string | (resource) (stable) The entity type. | `host`; `service` |
| `ifAdminStatus` | string | (experimental) The administrative status of a network interface. | `up`; `down` |
| `ifOperStatus` | string | (experimental) The operational status of a network interface. | `up`; `down` |
| `ifSpeed` | long | (experimental) The speed of a network interface in megabytes per second. | `1000`; `5000` |
| `macAddress` | string | (stable) MAC address. | `4C:03:4F:5B:E8:89` |
| `runs_on` | record | (stable) Relationship field that contains all `runs_on`-relationships as nested fields.Opposite direction: `runs`**Relationships:**`string dt.entity.network_device` | |

## Network port

Fields used for dt.entity.network:port.

### Query

Query network ports.

```dql
fetch `dt.entity.network:port`
```

Query network ports along with the network device they run on.

```dql
fetch `dt.entity.network:port`
| fieldsAdd entity.name, network_device = runs_on[`dt.entity.network:device`]
```

### Network port fields

| Attribute | Type | Description | Examples |
| --- | --- | --- | --- |
| `calls` | record | (stable) Relationship field that contains all `calls`-relationships as nested fields.Opposite direction: `called_by`**Relationships:**`string[] dt.entity.network_port``string[] dt.entity.network_device` | |
| `customIconPath` | string | (stable) A custom icon property. | |
| `entity.name` | string | (resource) (stable) All entities have an entity.name field. The following fields will be considered in order to determine the value: `entity.customized_name`, `entity.conditional_name`, `entity.detected_name`. | `easyTravel` |
| `entity.type` | string | (resource) (stable) The entity type. | `host`; `service` |
| `macAddress` | string | (stable) MAC address. | `4C:03:4F:5B:E8:89` |
| `parent_of` | record | (stable) Relationship field that contains all `parent_of`-relationships as nested fields.Opposite direction: `child_of`**Relationships:**`string[] dt.entity.network_interface_generic` | |
| `runs_on` | record | (stable) Relationship field that contains all `runs_on`-relationships as nested fields.Opposite direction: `runs`**Relationships:**`string dt.entity.network_device` | |

## Openstack Availability Zone

Fields used for dt.entity.openstack_availability_zone.

### Openstack Availability Zone fields

| Attribute | Type | Description | Examples |
| --- | --- | --- | --- |
| `awsNameTag` | string | (deprecated) AWS name tag. | |
| `belongs_to` | record | (stable) Relationship field that contains all `belongs_to`-relationships as nested fields.Opposite direction: `contains`**Relationships:**`string[] dt.entity.host``string[] dt.entity.openstack_vm` | |
| `boshName` | string | (stable) Name constructed from BOSH vcap metadata in form of name/id. | `mysql/fa96ff4c-8290-47ef-80c1-bbca9b4c699d` |
| `customIconPath` | string | (stable) A custom icon property. | |
| `entity.conditional_name` | string | (resource) (stable) The entity name as defined by conditional naming rules. This name will be calculated based on a rules on the cluster side. | `Cl-Prod1 Ser-1` |
| `entity.customized_name` | string | (resource) (stable) The entity name as defined in the entity settings screen. This name is statically defined by the user for a particular entity. | `Host 1234` |
| `entity.detected_name` | string | (resource) (stable) The entity name as detected by Dynatrace or defined by the data source of the entity. Depending on the entity type this can involve different heuristics. | `ip-10-100-200-5.eu-west-1.compute.internal` |
| `entity.name` | string | (resource) (stable) All entities have an entity.name field. The following fields will be considered in order to determine the value: `entity.customized_name`, `entity.conditional_name`, `entity.detected_name`. | `easyTravel` |
| `entity.type` | string | (resource) (stable) The entity type. | `host`; `service` |
| `gcpZone` | string | (stable) GCP zone, retrieved from instance metadata service. | |
| `icon` | string | (stable) An icon property. | |
| `id` | string | (stable) The entity ID. Tags: `entity-id` | |
| `lifetime` | timeframe | (stable) A complex record that contains two number fields start and end representing the timestamps of the entity being seen for the first time and for the last time. DQL datatype Duration. | |
| `oneAgentCustomHostName` | string | (stable) The custom name defined in OneAgent config. | |
| `tags` | string[] | (experimental) A string array containing all string representations of tags that are assigned to the entity. This includes manual tags and auto tags. The string represention contains Context, Key and Value. | `['[context]key:value', 'key:value', 'value']` |

## Openstack VM

Fields used for dt.entity.openstack_vm.

### Openstack VM fields

| Attribute | Type | Description | Examples |
| --- | --- | --- | --- |
| `contains` | record | (stable) Relationship field that contains all `contains`-relationships as nested fields.Opposite direction: `belongs_to`**Relationships:**`string dt.entity.process_group_instance` | |
| `customIconPath` | string | (stable) A custom icon property. | |
| `entity.detected_name` | string | (resource) (stable) The entity name as detected by Dynatrace or defined by the data source of the entity. Depending on the entity type this can involve different heuristics. | `ip-10-100-200-5.eu-west-1.compute.internal` |
| `entity.name` | string | (resource) (stable) All entities have an entity.name field. The following fields will be considered in order to determine the value: `entity.customized_name`, `entity.conditional_name`, `entity.detected_name`. | `easyTravel` |
| `entity.type` | string | (resource) (stable) The entity type. | `host`; `service` |
| `id` | string | (stable) The entity ID. Tags: `entity-id` | |
| `lifetime` | timeframe | (stable) A complex record that contains two number fields start and end representing the timestamps of the entity being seen for the first time and for the last time. DQL datatype Duration. | |
| `openStackInstanceType` | string | (stable) Instance Type (flavor) of OpenStack virtual machine. | `t1.nano` |
| `openstackAvZone` | string | (stable) Openstack Availability Zone. | `nova` |
| `openstackSecurityGroups` | array | (stable) Openstack security groups. | `name=`default`` |
| `runs` | record | (stable) Relationship field that contains all `runs`-relationships as nested fields.Opposite direction: `runs_on`**Relationships:**`string dt.entity.host` | |
| `runs_on` | record | (stable) Relationship field that contains all `runs_on`-relationships as nested fields.Opposite direction: `runs`**Relationships:**`string dt.entity.host` | |
| `tags` | string[] | (experimental) A string array containing all string representations of tags that are assigned to the entity. This includes manual tags and auto tags. The string represention contains Context, Key and Value. | `['[context]key:value', 'key:value', 'value']` |

## Operating system

Discontinued entity type for operating systems. Only used by Dynatrace classic's problem analysis and root cause detection.

### Operating system fields

| Attribute | Type | Description | Examples |
| --- | --- | --- | --- |
| `child_of` | record | (stable) Relationship field that contains all `child_of`-relationships as nested fields.Opposite direction: `parent_of`**Relationships:**`string dt.entity.os` | |
| `customIconPath` | string | (stable) A custom icon property. | |
| `entity.name` | string | (resource) (stable) All entities have an entity.name field. The following fields will be considered in order to determine the value: `entity.customized_name`, `entity.conditional_name`, `entity.detected_name`. | `easyTravel` |
| `entity.type` | string | (resource) (stable) The entity type. | `host`; `service` |
| `id` | string | (stable) The entity ID. Tags: `entity-id` | |
| `lifetime` | timeframe | (stable) A complex record that contains two number fields start and end representing the timestamps of the entity being seen for the first time and for the last time. DQL datatype Duration. | |
| `osDetail` | string | (stable) Operating system entities are hierarchical structured into OS family and OS version. | `VERSION` |
| `parent_of` | record | (stable) Relationship field that contains all `parent_of`-relationships as nested fields.Opposite direction: `child_of`**Relationships:**`string[] dt.entity.os` | |
| `tags` | string[] | (experimental) A string array containing all string representations of tags that are assigned to the entity. This includes manual tags and auto tags. The string represention contains Context, Key and Value. | `['[context]key:value', 'key:value', 'value']` |

## Process group

A process group entity. A process group (PG) is a logical cluster of processes that belong to the same application or deployment unit and perform the same function across multiple hosts.

### Process group fields

| Attribute | Type | Description | Examples |
| --- | --- | --- | --- |
| `belongs_to` | record | (stable) Relationship field that contains all `belongs_to`-relationships as nested fields.Opposite direction: `contains`**Relationships:**`string[] dt.entity.cloud_application``string[] dt.entity.cloud_application_instance``string[] dt.entity.cloud_application_namespace``string dt.entity.container_group` | |
| `called_by` | record | (stable) Relationship field that contains all `called_by`-relationships as nested fields.Opposite direction: `calls`**Relationships:**`string[] dt.entity.aws_application_load_balancer``string[] dt.entity.aws_lambda_function``string[] dt.entity.aws_network_load_balancer``string[] dt.entity.azure_api_management_service``string[] dt.entity.azure_application_gateway``string[] dt.entity.azure_cosmos_db``string[] dt.entity.azure_event_hub_namespace``string[] dt.entity.azure_function_app``string[] dt.entity.azure_iot_hub``string[] dt.entity.azure_load_balancer``string[] dt.entity.azure_redis_cache``string[] dt.entity.azure_service_bus_namespace``string[] dt.entity.azure_sql_server``string[] dt.entity.azure_storage_account``string[] dt.entity.custom_device_group``string[] dt.entity.elastic_load_balancer``string[] dt.entity.process_group``string[] dt.entity.relational_database_service` | |
| `calls` | record | (stable) Relationship field that contains all `calls`-relationships as nested fields.Opposite direction: `called_by`**Relationships:**`string[] dt.entity.aws_application_load_balancer``string[] dt.entity.aws_lambda_function``string[] dt.entity.aws_network_load_balancer``string[] dt.entity.azure_api_management_service``string[] dt.entity.azure_application_gateway``string[] dt.entity.azure_cosmos_db``string[] dt.entity.azure_event_hub_namespace``string[] dt.entity.azure_function_app``string[] dt.entity.azure_iot_hub``string[] dt.entity.azure_load_balancer``string[] dt.entity.azure_redis_cache``string[] dt.entity.azure_service_bus_namespace``string[] dt.entity.azure_sql_server``string[] dt.entity.azure_storage_account``string[] dt.entity.custom_device_group``string[] dt.entity.elastic_load_balancer``string[] dt.entity.process_group``string[] dt.entity.relational_database_service` | |
| `contains` | record | (stable) Relationship field that contains all `contains`-relationships as nested fields.Opposite direction: `belongs_to`**Relationships:**`string dt.entity.azure_function_app``string dt.entity.azure_web_app` | |
| `customIconPath` | string | (stable) A custom icon property. | |
| `customPgMetadata` | array | (stable) A collection of additional metadata information imported to Dynatrace. The value in square bracket represents source of this property. It is followed by key-value pair, separated by colon. | `[ENVIRONMENT]NODE_ENV:production`; `[KUBERNETES]kubernetes.io/psp:eks.privileged` |
| `entity.conditional_name` | string | (resource) (stable) The entity name as defined by conditional naming rules. This name will be calculated based on a rules on the cluster side. | `Cl-Prod1 Ser-1` |
| `entity.customized_name` | string | (resource) (stable) The entity name as defined in the entity settings screen. This name is statically defined by the user for a particular entity. | `Host 1234` |
| `entity.detected_name` | string | (resource) (stable) The entity name as detected by Dynatrace or defined by the data source of the entity. Depending on the entity type this can involve different heuristics. | `ip-10-100-200-5.eu-west-1.compute.internal` |
| `entity.name` | string | (resource) (stable) All entities have an entity.name field. The following fields will be considered in order to determine the value: `entity.customized_name`, `entity.conditional_name`, `entity.detected_name`. | `easyTravel` |
| `entity.type` | string | (resource) (stable) The entity type. | `host`; `service` |
| `groups` | record | (stable) Relationship field that contains all `groups`-relationships as nested fields.Opposite direction: `group_of`**Relationships:**`string dt.entity.host_group` | |
| `id` | string | (stable) The entity ID. Tags: `entity-id` | |
| `instantiates` | record | (stable) Relationship field that contains all `instantiates`-relationships as nested fields.Opposite direction: `instance_of`**Relationships:**`string[] dt.entity.process_group_instance` | |
| `lifetime` | timeframe | (stable) A complex record that contains two number fields start and end representing the timestamps of the entity being seen for the first time and for the last time. DQL datatype Duration. | |
| `listenPorts` | array | (stable) An array of open listen ports. | `50000`; `50001`; `50002`; `50003` |
| `managementZones` | array | (stable) Managment zones this entity belongs to. | `Cloud: Google` |
| `metadata` | array | (stable) Contains a diagnostic collection of input parameters that were used or could have been used in creation of this Process Group. | `JAVA_MAIN_CLASS:Main.class`; `COMMAND_LINE_ARGS:D:/Program\ Files/apache/bin/httpd.exe -E` |
| `runs` | record | (stable) Relationship field that contains all `runs`-relationships as nested fields.Opposite direction: `runs_on`**Relationships:**`string[] dt.entity.service` | |
| `runs_on` | record | (stable) Relationship field that contains all `runs_on`-relationships as nested fields.Opposite direction: `runs`**Relationships:**`string[] dt.entity.custom_device``string[] dt.entity.host` | |
| `softwareTechnologies` | array | (stable) A collection of software technologies relevant for given entity. It can describe role of given entity, but also includes supplementary technologies used, such as known third party libraries. Each technology is a triplet of type, edition and version. | `type:DOTNET,edition:.NET Framework,version:4.8.9139.0`; `type:KUBERNETES,edition:worker,version:null` |
| `tags` | string[] | (experimental) A string array containing all string representations of tags that are assigned to the entity. This includes manual tags and auto tags. The string represention contains Context, Key and Value. | `['[context]key:value', 'key:value', 'value']` |

## Process group instance

A process group instance represents a "process" running on a specific host. Dynatrace automatically merges related processes (e.g. worker processes) into process groups instances.

### Process group instance fields

| Attribute | Type | Description | Examples |
| --- | --- | --- | --- |
| `agentVersion` | string | (experimental) An agentVersion property. | |
| `appVersion` | string | (deprecated) A technology-specific version of monitored application. It is recommended to use softwareTechnologies field instead. | `nginx/1.16.0`; `14.20.0` |
| `awsNameTag` | string | (deprecated) AWS name tag. | |
| `azureHostName` | string | (deprecated) Azure host name. | `easytravelazure-weather-service.azurewebsites.net` |
| `azureSiteName` | string | (deprecated) Azure Site Name. | `easytravelazure-weather-service` |
| `belongs_to` | record | (stable) Relationship field that contains all `belongs_to`-relationships as nested fields.Opposite direction: `contains`**Relationships:**`string dt.entity.container_group_instance``string dt.entity.host``string[] dt.entity.openstack_vm` | |
| `bitness` | string | (stable) Architecture of monitored entity, in terms of how many bits compose a basic value. | `64` |
| `called_by` | record | (stable) Relationship field that contains all `called_by`-relationships as nested fields.Opposite direction: `calls`**Relationships:**`string[] dt.entity.aws_application_load_balancer``string[] dt.entity.aws_lambda_function``string[] dt.entity.aws_network_load_balancer``string[] dt.entity.azure_api_management_service``string[] dt.entity.azure_application_gateway``string[] dt.entity.azure_cosmos_db``string[] dt.entity.azure_event_hub_namespace``string[] dt.entity.azure_iot_hub``string[] dt.entity.azure_load_balancer``string[] dt.entity.azure_redis_cache``string[] dt.entity.azure_service_bus_namespace``string[] dt.entity.azure_sql_server``string[] dt.entity.azure_storage_account``string[] dt.entity.custom_device``string[] dt.entity.elastic_load_balancer``string[] dt.entity.process_group_instance``string[] dt.entity.relational_database_service` | |
| `calls` | record | (stable) Relationship field that contains all `calls`-relationships as nested fields.Opposite direction: `called_by`**Relationships:**`string[] dt.entity.aws_application_load_balancer``string[] dt.entity.aws_lambda_function``string[] dt.entity.aws_network_load_balancer``string[] dt.entity.azure_api_management_service``string[] dt.entity.azure_application_gateway``string[] dt.entity.azure_cosmos_db``string[] dt.entity.azure_event_hub_namespace``string[] dt.entity.azure_iot_hub``string[] dt.entity.azure_load_balancer``string[] dt.entity.azure_redis_cache``string[] dt.entity.azure_service_bus_namespace``string[] dt.entity.azure_sql_server``string[] dt.entity.azure_storage_account``string[] dt.entity.custom_device``string[] dt.entity.elastic_load_balancer``string[] dt.entity.host``string[] dt.entity.process_group_instance``string[] dt.entity.relational_database_service` | |
| `child_of` | record | (stable) Relationship field that contains all `child_of`-relationships as nested fields.Opposite direction: `parent_of`**Relationships:**`string[] dt.entity.process_group_instance` | |
| `contains` | record | (stable) Relationship field that contains all `contains`-relationships as nested fields.Opposite direction: `belongs_to`**Relationships:**`string dt.entity.azure_function_app``string dt.entity.azure_web_app``string dt.entity.runtime_component``string[] dt.entity.software_component` | |
| `customIconPath` | string | (stable) A custom icon property. | |
| `customPgMetadata` | array | (stable) A collection of additional metadata information imported to Dynatrace. The value in square bracket represents source of this property. It is followed by key-value pair, separated by colon. | `[ENVIRONMENT]NODE_ENV:production`; `[KUBERNETES]kubernetes.io/psp:eks.privileged` |
| `ebpfHasPublicTraffic` | boolean | (stable) Indicates whether the entity has public traffic detected via eBPF Discovery. | `true` |
| `entity.conditional_name` | string | (resource) (stable) The entity name as defined by conditional naming rules. This name will be calculated based on a rules on the cluster side. | `Cl-Prod1 Ser-1` |
| `entity.customized_name` | string | (resource) (stable) The entity name as defined in the entity settings screen. This name is statically defined by the user for a particular entity. | `Host 1234` |
| `entity.detected_name` | string | (resource) (stable) The entity name as detected by Dynatrace or defined by the data source of the entity. Depending on the entity type this can involve different heuristics. | `ip-10-100-200-5.eu-west-1.compute.internal` |
| `entity.name` | string | (resource) (stable) All entities have an entity.name field. The following fields will be considered in order to determine the value: `entity.customized_name`, `entity.conditional_name`, `entity.detected_name`. | `easyTravel` |
| `entity.type` | string | (resource) (stable) The entity type. | `host`; `service` |
| `gardenApplicationNames` | array | (stable) A collection of Garden application names. | |
| `groups` | record | (stable) Relationship field that contains all `groups`-relationships as nested fields.Opposite direction: `group_of`**Relationships:**`string dt.entity.host_group` | |
| `hasPublicTraffic` | boolean | (stable) Indicates whether the entity has public traffic. | `true` |
| `id` | string | (stable) The entity ID. Tags: `entity-id` | |
| `installerVersion` | string | (stable) Version of DynatraceOneAgent installer used to monitor this entity. | `1.277.165.20231024-150054` |
| `instance_of` | record | (stable) Relationship field that contains all `instance_of`-relationships as nested fields.Opposite direction: `instantiates`**Relationships:**`string dt.entity.process_group` | |
| `isDockerized` | boolean | (stable) True, if given entity runs in Docker container. | `true` |
| `jvmClrVersion` | string | (deprecated) Version of JVM CLR in monitored application. It is recommended to use softwareTechnologies field instead. | `11.0.5` |
| `jvmVendor` | string | (deprecated) Vendor of JVM in monitored application. It is recommended to use softwareTechnologies field instead. | `OpenJDK` |
| `lifetime` | timeframe | (stable) A complex record that contains two number fields start and end representing the timestamps of the entity being seen for the first time and for the last time. DQL datatype Duration. | |
| `listenPorts` | array | (stable) An array of open listen ports. | `50000`; `50001`; `50002`; `50003` |
| `logFileStatus` | record | (experimental) A logFileStatus property. | |
| `logPathLastUpdate` | record | (experimental) A logPathLastUpdate property. | |
| `logSourceState` | record | (experimental) A logSourceState property. | |
| `managementZones` | array | (stable) Managment zones this entity belongs to. | `Cloud: Google` |
| `metadata` | array | (stable) Contains a diagnostic collection of input parameters that were used or could have been used in creation of this Process Group Instance. | `NODE_JS_APP_BASE_DIRECTORY:C:/home/site/wwwroot` |
| `modules` | array | (stable) A collection of modules used in this entity. | `mod_auth_basic.c`; `mod_authn_file.c`; `mod_negotiation.c` |
| `parent_of` | record | (stable) Relationship field that contains all `parent_of`-relationships as nested fields.Opposite direction: `child_of`**Relationships:**`string[] dt.entity.process_group_instance` | |
| `processType` | string | (deprecated) Key technology used in monitored entity. It is recommended to use softwareTechnologies field instead. | `NODE_JS`; `LINUX_SYSTEM`; `GO` |
| `releasesBuildVersion` | string | (stable) The build version of the deployed product. | `2021-03-24` |
| `releasesProduct` | string | (stable) The name of the deployed product. | `WoGo Main` |
| `releasesStage` | string | (stable) The stage the product is deployed to. | `production` |
| `releasesVersion` | string | (stable) A string representation of a version info object, containing the product version, and its source information. | `ReleaseVersionInfo{version='2.0.0', source=AGENT_REGISTRY, timestamp=0}`; `ReleaseVersionInfo{version='1.1', source=EVENT, timestamp=1701936253803}` |
| `runs` | record | (stable) Relationship field that contains all `runs`-relationships as nested fields.Opposite direction: `runs_on`**Relationships:**`string[] dt.entity.custom_device``string[] dt.entity.queue_instance``string[] dt.entity.service``string[] dt.entity.service_instance` | |
| `runs_on` | record | (stable) Relationship field that contains all `runs_on`-relationships as nested fields.Opposite direction: `runs`**Relationships:**`string[] dt.entity.custom_device` | |
| `softwareTechnologies` | array | (stable) A collection of software technologies relevant for given entity. It can describe role of given entity, but also includes supplementary technologies used, such as known third party libraries. Each technology is a triplet of type, edition and version. | `type:DOTNET,edition:.NET Framework,version:4.8.9139.0`; `type:KUBERNETES,edition:worker,version:null` |
| `tags` | string[] | (experimental) A string array containing all string representations of tags that are assigned to the entity. This includes manual tags and auto tags. The string represention contains Context, Key and Value. | `['[context]key:value', 'key:value', 'value']` |
| `versionedModules` | array | (stable) A collection of modules used in monitored entity and their versions. | `google-auth-library:7.9.1`; `has:1.0.3`; `buffer-from:1.1.1` |

## Queue

Fields used for dt.entity.queue.

### Queue fields

| Attribute | Type | Description | Examples |
| --- | --- | --- | --- |
| `awsNameTag` | string | (deprecated) AWS name tag. | |
| `boshName` | string | (stable) Name constructed from BOSH vcap metadata in form of name/id. | `mysql/fa96ff4c-8290-47ef-80c1-bbca9b4c699d` |
| `contains` | record | (stable) Relationship field that contains all `contains`-relationships as nested fields.Opposite direction: `belongs_to`**Relationships:**`string[] dt.entity.service` | |
| `customIconPath` | string | (stable) A custom icon property. | |
| `entity.conditional_name` | string | (resource) (stable) The entity name as defined by conditional naming rules. This name will be calculated based on a rules on the cluster side. | `Cl-Prod1 Ser-1` |
| `entity.customized_name` | string | (resource) (stable) The entity name as defined in the entity settings screen. This name is statically defined by the user for a particular entity. | `Host 1234` |
| `entity.detected_name` | string | (resource) (stable) The entity name as detected by Dynatrace or defined by the data source of the entity. Depending on the entity type this can involve different heuristics. | `ip-10-100-200-5.eu-west-1.compute.internal` |
| `entity.name` | string | (resource) (stable) All entities have an entity.name field. The following fields will be considered in order to determine the value: `entity.customized_name`, `entity.conditional_name`, `entity.detected_name`. | `easyTravel` |
| `entity.type` | string | (resource) (stable) The entity type. | `host`; `service` |
| `gcpZone` | string | (stable) GCP zone, retrieved from instance metadata service. | |
| `icon` | string | (stable) An icon property. | |
| `id` | string | (stable) The entity ID. Tags: `entity-id` | |
| `indirectly_receives_from` | record | (stable) Relationship field that contains all `indirectly_receives_from`-relationships as nested fields.Opposite direction: `indirectly_sends_to`**Relationships:**`string[] dt.entity.service` | |
| `instantiates` | record | (stable) Relationship field that contains all `instantiates`-relationships as nested fields.Opposite direction: `instance_of`**Relationships:**`string[] dt.entity.queue_instance` | |
| `lifetime` | timeframe | (stable) A complex record that contains two number fields start and end representing the timestamps of the entity being seen for the first time and for the last time. DQL datatype Duration. | |
| `managementZones` | array | (stable) Managment zones this entity belongs to. | `Cloud: Google` |
| `oneAgentCustomHostName` | string | (stable) The custom name defined in OneAgent config. | |
| `propagated_from` | record | (stable) Relationship field that contains all `propagated_from`-relationships as nested fields.Opposite direction: `propagates_to`**Relationships:**`string[] dt.entity.queue` | |
| `propagates_to` | record | (stable) Relationship field that contains all `propagates_to`-relationships as nested fields.Opposite direction: `propagated_from`**Relationships:**`string[] dt.entity.queue` | |
| `queueDestinationType` | string | (stable) A queueDestinationType property. | |
| `queueName` | string | (stable) A queueName property. | |
| `queueVendorName` | string | (stable) A queueVendorName property. | |
| `receives_from` | record | (stable) Relationship field that contains all `receives_from`-relationships as nested fields.Opposite direction: `sends_to`**Relationships:**`string[] dt.entity.service` | |
| `sends_to` | record | (stable) Relationship field that contains all `sends_to`-relationships as nested fields.Opposite direction: `receives_from`**Relationships:**`string[] dt.entity.service` | |
| `softwareTechnologies` | array | (stable) A collection of software technologies relevant for given entity. It can describe role of given entity, but also includes supplementary technologies used, such as known third party libraries. Each technology is a triplet of type, edition and version. | `type:DOTNET,edition:.NET Framework,version:4.8.9139.0`; `type:KUBERNETES,edition:worker,version:null` |
| `tags` | string[] | (experimental) A string array containing all string representations of tags that are assigned to the entity. This includes manual tags and auto tags. The string represention contains Context, Key and Value. | `['[context]key:value', 'key:value', 'value']` |

## Queue instance

Fields used for dt.entity.queue_instance.

### Queue instance fields

| Attribute | Type | Description | Examples |
| --- | --- | --- | --- |
| `awsNameTag` | string | (deprecated) AWS name tag. | |
| `boshName` | string | (stable) Name constructed from BOSH vcap metadata in form of name/id. | `mysql/fa96ff4c-8290-47ef-80c1-bbca9b4c699d` |
| `contains` | record | (stable) Relationship field that contains all `contains`-relationships as nested fields.Opposite direction: `belongs_to`**Relationships:**`string[] dt.entity.service_instance` | |
| `customIconPath` | string | (stable) A custom icon property. | |
| `entity.conditional_name` | string | (resource) (stable) The entity name as defined by conditional naming rules. This name will be calculated based on a rules on the cluster side. | `Cl-Prod1 Ser-1` |
| `entity.customized_name` | string | (resource) (stable) The entity name as defined in the entity settings screen. This name is statically defined by the user for a particular entity. | `Host 1234` |
| `entity.detected_name` | string | (resource) (stable) The entity name as detected by Dynatrace or defined by the data source of the entity. Depending on the entity type this can involve different heuristics. | `ip-10-100-200-5.eu-west-1.compute.internal` |
| `entity.name` | string | (resource) (stable) All entities have an entity.name field. The following fields will be considered in order to determine the value: `entity.customized_name`, `entity.conditional_name`, `entity.detected_name`. | `easyTravel` |
| `entity.type` | string | (resource) (stable) The entity type. | `host`; `service` |
| `gcpZone` | string | (stable) GCP zone, retrieved from instance metadata service. | |
| `icon` | string | (stable) An icon property. | |
| `id` | string | (stable) The entity ID. Tags: `entity-id` | |
| `instance_of` | record | (stable) Relationship field that contains all `instance_of`-relationships as nested fields.Opposite direction: `instantiates`**Relationships:**`string dt.entity.queue` | |
| `lifetime` | timeframe | (stable) A complex record that contains two number fields start and end representing the timestamps of the entity being seen for the first time and for the last time. DQL datatype Duration. | |
| `oneAgentCustomHostName` | string | (stable) The custom name defined in OneAgent config. | |
| `receives_from` | record | (stable) Relationship field that contains all `receives_from`-relationships as nested fields.Opposite direction: `sends_to`**Relationships:**`string[] dt.entity.service_instance` | |
| `runs_on` | record | (stable) Relationship field that contains all `runs_on`-relationships as nested fields.Opposite direction: `runs`**Relationships:**`string[] dt.entity.aws_application_load_balancer``string dt.entity.aws_lambda_function``string[] dt.entity.aws_network_load_balancer``string[] dt.entity.azure_api_management_service``string[] dt.entity.azure_application_gateway``string[] dt.entity.azure_cosmos_db``string[] dt.entity.azure_event_hub_namespace``string[] dt.entity.azure_iot_hub``string[] dt.entity.azure_load_balancer``string[] dt.entity.azure_redis_cache``string[] dt.entity.azure_service_bus_namespace``string[] dt.entity.azure_sql_server``string[] dt.entity.azure_storage_account``string[] dt.entity.custom_device``string[] dt.entity.elastic_load_balancer``string dt.entity.host``string dt.entity.process_group_instance``string[] dt.entity.relational_database_service` | |
| `sends_to` | record | (stable) Relationship field that contains all `sends_to`-relationships as nested fields.Opposite direction: `receives_from`**Relationships:**`string[] dt.entity.service_instance` | |
| `tags` | string[] | (experimental) A string array containing all string representations of tags that are assigned to the entity. This includes manual tags and auto tags. The string represention contains Context, Key and Value. | `['[context]key:value', 'key:value', 'value']` |

## Runtime component

Fields used for dt.entity.runtime_component.

### Runtime component fields

| Attribute | Type | Description | Examples |
| --- | --- | --- | --- |
| `belongs_to` | record | (stable) Relationship field that contains all `belongs_to`-relationships as nested fields.Opposite direction: `contains`**Relationships:**`string[] dt.entity.process_group_instance``string[] dt.entity.host` | |
| `customIconPath` | string | (stable) A custom icon property. | |
| `entity.name` | string | (resource) (stable) All entities have an entity.name field. The following fields will be considered in order to determine the value: `entity.customized_name`, `entity.conditional_name`, `entity.detected_name`. | `easyTravel` |
| `entity.type` | string | (resource) (stable) The entity type. | `host`; `service` |
| `id` | string | (stable) The entity ID. Tags: `entity-id` | |
| `lifetime` | timeframe | (stable) A complex record that contains two number fields start and end representing the timestamps of the entity being seen for the first time and for the last time. DQL datatype Duration. | |
| `runtimeComponentShortName` | string | (stable) A short name of a runtime component. | `Java` |
| `runtimeComponentTechnologyName` | string | (stable) The name of the technology of a runtime component. | `JAVA` |
| `runtimeComponentTechnologyVersion` | string | (stable) The version of the technology of a runtime component. | `11.0.5` |

## Service

Fields used for dt.entity.service.

### Service fields

| Attribute | Type | Description | Examples |
| --- | --- | --- | --- |
| `agentTechnologyType` | string | (stable) An agentTechnologyType property. | |
| `akkaActorSystem` | string | (stable) An akkaActorSystem property. | |
| `applicationBuildVersion` | array | (stable) An applicationBuildVersion property. | |
| `applicationEnvironment` | array | (stable) An applicationEnvironment property. | |
| `applicationName` | array | (stable) An applicationName property. | |
| `applicationReleaseVersion` | array | (stable) An applicationReleaseVersion property. | |
| `awsNameTag` | string | (deprecated) AWS name tag. | |
| `belongs_to` | record | (stable) Relationship field that contains all `belongs_to`-relationships as nested fields.Opposite direction: `contains`**Relationships:**`string[] dt.entity.cloud_application``string[] dt.entity.cloud_application_namespace``string[] dt.entity.queue` | |
| `boshName` | string | (stable) Name constructed from BOSH vcap metadata in form of name/id. | `mysql/fa96ff4c-8290-47ef-80c1-bbca9b4c699d` |
| `called_by` | record | (stable) Relationship field that contains all `called_by`-relationships as nested fields.Opposite direction: `calls`**Relationships:**`string[] dt.entity.application``string[] dt.entity.custom_application``string[] dt.entity.http_check``string[] dt.entity.mobile_application``string[] dt.entity.service` | |
| `calls` | record | (stable) Relationship field that contains all `calls`-relationships as nested fields.Opposite direction: `called_by`**Relationships:**`string[] dt.entity.service` | |
| `className` | string | (stable) A className property. | |
| `cloudDatabaseProvider` | string | (stable) A cloudDatabaseProvider property. | |
| `clustered_by` | record | (stable) Relationship field that contains all `clustered_by`-relationships as nested fields.Opposite direction: `cluster_of`**Relationships:**`string[] dt.entity.kubernetes_cluster` | |
| `contains` | record | (stable) Relationship field that contains all `contains`-relationships as nested fields.Opposite direction: `belongs_to`**Relationships:**`string[] dt.entity.service_method` | |
| `contextRoot` | string | (stable) A contextRoot property. | |
| `customIconPath` | string | (stable) A custom icon property. | |
| `databaseHostNames` | array | (stable) A databaseHostNames property. | |
| `databaseName` | string | (stable) A databaseName property. | |
| `databaseVendor` | string | (stable) A databaseVendor property. | |
| `entity.conditional_name` | string | (resource) (stable) The entity name as defined by conditional naming rules. This name will be calculated based on a rules on the cluster side. | `Cl-Prod1 Ser-1` |
| `entity.customized_name` | string | (resource) (stable) The entity name as defined in the entity settings screen. This name is statically defined by the user for a particular entity. | `Host 1234` |
| `entity.detected_name` | string | (resource) (stable) The entity name as detected by Dynatrace or defined by the data source of the entity. Depending on the entity type this can involve different heuristics. | `ip-10-100-200-5.eu-west-1.compute.internal` |
| `entity.name` | string | (resource) (stable) All entities have an entity.name field. The following fields will be considered in order to determine the value: `entity.customized_name`, `entity.conditional_name`, `entity.detected_name`. | `easyTravel` |
| `entity.type` | string | (resource) (stable) The entity type. | `host`; `service` |
| `esbApplicationName` | string | (stable) An esbApplicationName property. | |
| `fallbackServiceType` | string | (experimental) Fallback type of a service indicating issues with detecting the service. | `Unexpected service`; `Incompletely detected service`; `Volatile service` |
| `gcpZone` | string | (stable) GCP zone, retrieved from instance metadata service. | |
| `groups` | record | (stable) Relationship field that contains all `groups`-relationships as nested fields.Opposite direction: `group_of`**Relationships:**`string[] dt.entity.service_method_group` | |
| `ibmCtgGatewayUrl` | string | (stable) An ibmCtgGatewayUrl property. | |
| `ibmCtgServerName` | string | (stable) An ibmCtgServerName property. | |
| `icon` | string | (stable) An icon property. | |
| `id` | string | (stable) The entity ID. Tags: `entity-id` | |
| `indirectly_receives_from` | record | (stable) Relationship field that contains all `indirectly_receives_from`-relationships as nested fields.Opposite direction: `indirectly_sends_to`**Relationships:**`string[] dt.entity.queue` | |
| `indirectly_sends_to` | record | (stable) Relationship field that contains all `indirectly_sends_to`-relationships as nested fields.Opposite direction: `indirectly_receives_from`**Relationships:**`string[] dt.entity.queue` | |
| `instantiates` | record | (stable) Relationship field that contains all `instantiates`-relationships as nested fields.Opposite direction: `instance_of`**Relationships:**`string[] dt.entity.service_instance` | |
| `ipAddress` | array | (stable) An array of IP addresses. | `10.150.160.2`; `10.150.160.3` |
| `isExternalService` | boolean | (stable) An isExternalService property. | `true` |
| `lifetime` | timeframe | (stable) A complex record that contains two number fields start and end representing the timestamps of the entity being seen for the first time and for the last time. DQL datatype Duration. | |
| `managementZones` | array | (stable) Managment zones this entity belongs to. | `Cloud: Google` |
| `oneAgentCustomHostName` | string | (stable) The custom name defined in OneAgent config. | |
| `path` | string | (stable) A path property. | |
| `port` | long | (experimental) A port property. | `42` |
| `publicCloudId` | string | (stable) A publicCloudId property. | |
| `publicCloudRegion` | string | (stable) A publicCloudRegion property. | |
| `receives_from` | record | (stable) Relationship field that contains all `receives_from`-relationships as nested fields.Opposite direction: `sends_to`**Relationships:**`string[] dt.entity.queue` | |
| `remoteCrossEnvironments` | string[] | (experimental) Remote environment IDs on services that are monitored in different Dynatrace environments (cross-environment linking). | `['105dd39a-9ba8-5b29-94cc-deadbeef9287:af442ddf']` |
| `remoteEndpoint` | string | (stable) A remoteEndpoint property. | |
| `remoteServiceName` | string | (stable) A remoteServiceName property. | |
| `runs_on` | record | (stable) Relationship field that contains all `runs_on`-relationships as nested fields.Opposite direction: `runs`**Relationships:**`string[] dt.entity.aws_application_load_balancer``string[] dt.entity.aws_lambda_function``string[] dt.entity.aws_network_load_balancer``string[] dt.entity.azure_api_management_service``string[] dt.entity.azure_application_gateway``string[] dt.entity.azure_cosmos_db``string[] dt.entity.azure_event_hub_namespace``string dt.entity.azure_function_app``string[] dt.entity.azure_iot_hub``string[] dt.entity.azure_load_balancer``string[] dt.entity.azure_redis_cache``string[] dt.entity.azure_service_bus_namespace``string[] dt.entity.azure_sql_server``string[] dt.entity.azure_storage_account``string[] dt.entity.custom_device``string dt.entity.custom_device_group``string[] dt.entity.elastic_load_balancer``string[] dt.entity.host``string dt.entity.process_group``string[] dt.entity.process_group_instance``string[] dt.entity.relational_database_service` | |
| `sends_to` | record | (stable) Relationship field that contains all `sends_to`-relationships as nested fields.Opposite direction: `receives_from`**Relationships:**`string[] dt.entity.queue` | |
| `serviceTechnologyTypes` | array | (stable) A serviceTechnologyTypes property. | |
| `serviceType` | string | (stable) A serviceType property. | |
| `softwareTechnologies` | array | (stable) A collection of software technologies relevant for given entity. It can describe role of given entity, but also includes supplementary technologies used, such as known third party libraries. Each technology is a triplet of type, edition and version. | `type:DOTNET,edition:.NET Framework,version:4.8.9139.0`; `type:KUBERNETES,edition:worker,version:null` |
| `tags` | string[] | (experimental) A string array containing all string representations of tags that are assigned to the entity. This includes manual tags and auto tags. The string represention contains Context, Key and Value. | `['[context]key:value', 'key:value', 'value']` |
| `unifiedServiceIndicators` | array | (stable) A unifiedServiceIndicators property. | |
| `webApplicationId` | string | (stable) A webApplicationId property. | |
| `webServerName` | string | (stable) A webServerName property. | |
| `webServiceName` | string | (stable) A webServiceName property. | |
| `webServiceNamespace` | string | (stable) A webServiceNamespace property. | |

## Service instance

Fields used for dt.entity.service_instance.

### Service instance fields

| Attribute | Type | Description | Examples |
| --- | --- | --- | --- |
| `awsNameTag` | string | (deprecated) AWS name tag. | |
| `belongs_to` | record | (stable) Relationship field that contains all `belongs_to`-relationships as nested fields.Opposite direction: `contains`**Relationships:**`string[] dt.entity.queue_instance` | |
| `boshName` | string | (stable) Name constructed from BOSH vcap metadata in form of name/id. | `mysql/fa96ff4c-8290-47ef-80c1-bbca9b4c699d` |
| `customIconPath` | string | (stable) A custom icon property. | |
| `entity.conditional_name` | string | (resource) (stable) The entity name as defined by conditional naming rules. This name will be calculated based on a rules on the cluster side. | `Cl-Prod1 Ser-1` |
| `entity.customized_name` | string | (resource) (stable) The entity name as defined in the entity settings screen. This name is statically defined by the user for a particular entity. | `Host 1234` |
| `entity.detected_name` | string | (resource) (stable) The entity name as detected by Dynatrace or defined by the data source of the entity. Depending on the entity type this can involve different heuristics. | `ip-10-100-200-5.eu-west-1.compute.internal` |
| `entity.name` | string | (resource) (stable) All entities have an entity.name field. The following fields will be considered in order to determine the value: `entity.customized_name`, `entity.conditional_name`, `entity.detected_name`. | `easyTravel` |
| `entity.type` | string | (resource) (stable) The entity type. | `host`; `service` |
| `gcpZone` | string | (stable) GCP zone, retrieved from instance metadata service. | |
| `icon` | string | (stable) An icon property. | |
| `id` | string | (stable) The entity ID. Tags: `entity-id` | |
| `instance_of` | record | (stable) Relationship field that contains all `instance_of`-relationships as nested fields.Opposite direction: `instantiates`**Relationships:**`string dt.entity.service` | |
| `lifetime` | timeframe | (stable) A complex record that contains two number fields start and end representing the timestamps of the entity being seen for the first time and for the last time. DQL datatype Duration. | |
| `oneAgentCustomHostName` | string | (stable) The custom name defined in OneAgent config. | |
| `receives_from` | record | (stable) Relationship field that contains all `receives_from`-relationships as nested fields.Opposite direction: `sends_to`**Relationships:**`string[] dt.entity.queue_instance` | |
| `runs_on` | record | (stable) Relationship field that contains all `runs_on`-relationships as nested fields.Opposite direction: `runs`**Relationships:**`string[] dt.entity.aws_application_load_balancer``string dt.entity.aws_lambda_function``string[] dt.entity.aws_network_load_balancer``string[] dt.entity.azure_api_management_service``string[] dt.entity.azure_application_gateway``string[] dt.entity.azure_cosmos_db``string[] dt.entity.azure_event_hub_namespace``string[] dt.entity.azure_iot_hub``string[] dt.entity.azure_load_balancer``string[] dt.entity.azure_redis_cache``string[] dt.entity.azure_service_bus_namespace``string[] dt.entity.azure_sql_server``string[] dt.entity.azure_storage_account``string[] dt.entity.custom_device``string[] dt.entity.elastic_load_balancer``string dt.entity.host``string dt.entity.process_group_instance``string[] dt.entity.relational_database_service` | |
| `sends_to` | record | (stable) Relationship field that contains all `sends_to`-relationships as nested fields.Opposite direction: `receives_from`**Relationships:**`string[] dt.entity.queue_instance` | |
| `tags` | string[] | (experimental) A string array containing all string representations of tags that are assigned to the entity. This includes manual tags and auto tags. The string represention contains Context, Key and Value. | `['[context]key:value', 'key:value', 'value']` |

## Service method

Fields used for dt.entity.service_method.

### Service method fields

| Attribute | Type | Description | Examples |
| --- | --- | --- | --- |
| `awsNameTag` | string | (deprecated) AWS name tag. | |
| `belongs_to` | record | (stable) Relationship field that contains all `belongs_to`-relationships as nested fields.Opposite direction: `contains`**Relationships:**`string dt.entity.service``string dt.entity.service_method_group` | |
| `boshName` | string | (stable) Name constructed from BOSH vcap metadata in form of name/id. | `mysql/fa96ff4c-8290-47ef-80c1-bbca9b4c699d` |
| `customIconPath` | string | (stable) A custom icon property. | |
| `entity.conditional_name` | string | (resource) (stable) The entity name as defined by conditional naming rules. This name will be calculated based on a rules on the cluster side. | `Cl-Prod1 Ser-1` |
| `entity.customized_name` | string | (resource) (stable) The entity name as defined in the entity settings screen. This name is statically defined by the user for a particular entity. | `Host 1234` |
| `entity.detected_name` | string | (resource) (stable) The entity name as detected by Dynatrace or defined by the data source of the entity. Depending on the entity type this can involve different heuristics. | `ip-10-100-200-5.eu-west-1.compute.internal` |
| `entity.name` | string | (resource) (stable) All entities have an entity.name field. The following fields will be considered in order to determine the value: `entity.customized_name`, `entity.conditional_name`, `entity.detected_name`. | `easyTravel` |
| `entity.type` | string | (resource) (stable) The entity type. | `host`; `service` |
| `gcpZone` | string | (stable) GCP zone, retrieved from instance metadata service. | |
| `icon` | string | (stable) An icon property. | |
| `id` | string | (stable) The entity ID. Tags: `entity-id` | |
| `lifetime` | timeframe | (stable) A complex record that contains two number fields start and end representing the timestamps of the entity being seen for the first time and for the last time. DQL datatype Duration. | |
| `oneAgentCustomHostName` | string | (stable) The custom name defined in OneAgent config. | |
| `tags` | string[] | (experimental) A string array containing all string representations of tags that are assigned to the entity. This includes manual tags and auto tags. The string represention contains Context, Key and Value. | `['[context]key:value', 'key:value', 'value']` |

## Service method group

Fields used for dt.entity.service_method_group.

### Service method group fields

| Attribute | Type | Description | Examples |
| --- | --- | --- | --- |
| `awsNameTag` | string | (deprecated) AWS name tag. | |
| `boshName` | string | (stable) Name constructed from BOSH vcap metadata in form of name/id. | `mysql/fa96ff4c-8290-47ef-80c1-bbca9b4c699d` |
| `contains` | record | (stable) Relationship field that contains all `contains`-relationships as nested fields.Opposite direction: `belongs_to`**Relationships:**`string[] dt.entity.service_method` | |
| `customIconPath` | string | (stable) A custom icon property. | |
| `entity.conditional_name` | string | (resource) (stable) The entity name as defined by conditional naming rules. This name will be calculated based on a rules on the cluster side. | `Cl-Prod1 Ser-1` |
| `entity.customized_name` | string | (resource) (stable) The entity name as defined in the entity settings screen. This name is statically defined by the user for a particular entity. | `Host 1234` |
| `entity.detected_name` | string | (resource) (stable) The entity name as detected by Dynatrace or defined by the data source of the entity. Depending on the entity type this can involve different heuristics. | `ip-10-100-200-5.eu-west-1.compute.internal` |
| `entity.name` | string | (resource) (stable) All entities have an entity.name field. The following fields will be considered in order to determine the value: `entity.customized_name`, `entity.conditional_name`, `entity.detected_name`. | `easyTravel` |
| `entity.type` | string | (resource) (stable) The entity type. | `host`; `service` |
| `gcpZone` | string | (stable) GCP zone, retrieved from instance metadata service. | |
| `group_of` | record | (stable) Relationship field that contains all `group_of`-relationships as nested fields.Opposite direction: `groups`**Relationships:**`string dt.entity.service` | |
| `icon` | string | (stable) An icon property. | |
| `id` | string | (stable) The entity ID. Tags: `entity-id` | |
| `lifetime` | timeframe | (stable) A complex record that contains two number fields start and end representing the timestamps of the entity being seen for the first time and for the last time. DQL datatype Duration. | |
| `oneAgentCustomHostName` | string | (stable) The custom name defined in OneAgent config. | |
| `tags` | string[] | (experimental) A string array containing all string representations of tags that are assigned to the entity. This includes manual tags and auto tags. The string represention contains Context, Key and Value. | `['[context]key:value', 'key:value', 'value']` |

## Software component

A software component is a minimal description of the software that OneAgent monitors and reports. It usually consists of a package in a particular version.

### Software component fields

| Attribute | Type | Description | Examples |
| --- | --- | --- | --- |
| `belongs_to` | record | (stable) Set of process group instances in which the software component was detected.**Relationships:**`string[] dt.entity.process_group_instance` | `PROCESS_GROUP_INSTANCE-0123456789ABCDEF` |
| `customIconPath` | string | (stable) A custom icon property. | |
| `entity.name` | string | (resource) (stable) Name of the software component, consisting of a package name and a version number, if available. | `easyTravel:1.0.1` |
| `entity.type` | string | (resource) (stable) Entity type. This is always set to `SOFTWARE_COMPONENT`. | `SOFTWARE_COMPONENT` |
| `id` | string | (stable) ID of the software component. Tags: `entity-id` | `SOFTWARE_COMPONENT-0123456789ABCDEF` |
| `lifetime` | timeframe | (stable) A complex record that contains two number fields start and end representing the timestamps of the entity being seen for the first time and for the last time. DQL datatype Duration. | `start: 7/1/2020, 1:00:05 PM end: 12/6/2023, 9:19:38 AM` |
| `packageName` | string | (stable) Package name of the software component. Might be missing if there is insufficient data for the name. | `easyTravel` |
| `softwareComponentFileHashes` | record | (stable) Hashes of the software component file. Supported for the Java and .NET technologies. The field is populated if the `Java software component hash reporting` or respectively `.NET software component hash reporting` OneAgent feature is enabled. Contains key-value pairs of the hash algorithm and hash value. May be empty if no hash value data is present. | `{ MD5=4085b1c651c0325660ced04a9750cfd0, SHA-1=df987ec70b9e479e59708227f91a8ded06e0c088 }` |
| `softwareComponentFileName` | string | (stable) File name of the software component. | `easyTravel-1.0.1.jar` |
| `softwareComponentShortName` | string | (stable) Short name of the software component. Might be missing if there is insufficient data for the name. | `easyTravel` |
| `softwareComponentType` | string | (stable) Technology type of the software component. | `JAVA`; `GO`; `NODE_JS` |
| `softwareComponentVersion` | string | (stable) Version of the software component. Might be missing if there is insufficient data to determine the version. | `1.0.1` |

## Synthetic location

Fields used for dt.entity.synthetic_location.

### Synthetic location fields

| Attribute | Type | Description | Examples |
| --- | --- | --- | --- |
| `cloudProvider` | string | (experimental) The cloud provider of a location. | `Azure`; `GCP` |
| `customIconPath` | string | (stable) A custom icon property. | |
| `deploymentType` | string | (stable) The deployment type of the synthetic location, such as "KUBERNETES". | `STANDARD`; `KUBERNETES` |
| `entity.name` | string | (resource) (stable) All entities have an entity.name field. The following fields will be considered in order to determine the value: `entity.customized_name`, `entity.conditional_name`, `entity.detected_name`. | `easyTravel` |
| `entity.type` | string | (resource) (stable) The entity type. | `host`; `service` |
| `isDeleted` | boolean | (experimental) Indicates whether the synthetic location is deleted. | `true`; `false` |
| `locationType` | string | (stable) The type of the synthetic location, such as "PUBLIC" or "PRIVATE". | `PUBLIC`; `PRIVATE` |
| `nodesWithCapabilities` | array | (stable) The capabilities of the nodes in the synthetic location. | `['{value=[], key=1752325211}', '{value=[TCP, DNS, BROWSER, HTTP_HIGH_RESOURCE, HTTP, ICMP], key=266553980}']` |
| `runs` | record | (stable) Relationship field that contains all `runs`-relationships as nested fields.Opposite direction: `runs_on`**Relationships:**`string[] dt.entity.http_check_step``string[] dt.entity.synthetic_test` | `dt.entity.synthetic_test: SYNTHETIC_TEST-480AFEDA4DE914AB, SYNTHETIC_TEST-68C6CE92659EEAC3, dt.entity.http_check: HTTP_CHECK-47C820FFBF00DF52, HTTP_CHECK-D41AFA9F7525BFAC` |
| `tags` | string[] | (experimental) A string array containing all string representations of tags that are assigned to the entity. This includes manual tags and auto tags. The string represention contains Context, Key and Value. | `['[context]key:value', 'key:value', 'value']` |

## Synthetic test

Fields used for dt.entity.synthetic_test.

### Synthetic test fields

| Attribute | Type | Description | Examples |
| --- | --- | --- | --- |
| `assignedLocations` | array | (experimental) A list of assigned locations. | `['SYNTHETIC_LOCATION-22AAF80F0E2CAF4B', 'SYNTHETIC_LOCATION-0000000000000064']` |
| `browserMonitorSubtype` | string | (experimental) The subtype of a browser monitor. | `AVAILABILITY`; `CLICKPATH`; `DIAGNOSTIC` |
| `contains` | record | (stable) Relationship field that contains all `contains`-relationships as nested fields.Opposite direction: `belongs_to`**Relationships:**`string[] dt.entity.synthetic_test_step` | |
| `createdBy` | string | (experimental) A string identifying the creator. | `jane.doe@dynatrace.com` |
| `customIconPath` | string | (stable) A custom icon property. | |
| `deviceProfile` | string | (stable) The device profile used for the synthetic browser monitor, such as "Desktop", "Custom", or a specific mobile device profile like "Apple iPhone 12 Pro". | `Desktop`; `Custom`; `Apple iPhone 12 Pro` |
| `entity.name` | string | (resource) (stable) All entities have an entity.name field. The following fields will be considered in order to determine the value: `entity.customized_name`, `entity.conditional_name`, `entity.detected_name`. | `EasyTravel` |
| `entity.type` | string | (resource) (stable) The entity type. | `SYNTHETIC_TEST` |
| `id` | string | (stable) The entity ID. Tags: `entity-id` | `SYNTHETIC_TEST-0587385DE9B18149` |
| `isEnabled` | boolean | (stable) If false, the corresponding entity is disabled. | `true` |
| `lastExecutionTimestamp` | long | (experimental) the timestamp of the latest execution. | `42` |
| `lastModificationSource` | string | (experimental) The source of the latest modification operation. | `webui`; `rest` |
| `lastModifiedBy` | string | (experimental) Identifies the one who made the latest modification. | `jane.doe@dynatrace.com` |
| `lifetime` | timeframe | (stable) A complex record that contains two number fields start and end representing the timestamps of the entity being seen for the first time and for the last time. DQL datatype Duration. | |
| `manuallyAssignedApplications` | array | (experimental) A list of manually assigned applications. | `['APPLICATION-5CB5CFDC37582832']` |
| `modificationTimestamp` | long | (experimental) The timestamp of the latest modification. | `42` |
| `monitors` | record | (stable) Relationship field that contains all `monitors`-relationships as nested fields.Opposite direction: `monitored_by`**Relationships:**`string[] dt.entity.application` | |
| `runs_on` | record | (stable) Relationship field that contains all `runs_on`-relationships as nested fields.Opposite direction: `runs`**Relationships:**`string[] dt.entity.synthetic_location` | |
| `steps` | array | (experimental) A list of steps. | `['SYNTHETIC_TEST_STEP-E3B7B18230E88471', 'SYNTHETIC_TEST_STEP-163DA8757CB84F76']` |
| `syntheticMonitorFrequency` | long | (experimental) The frequency of a Synthetic monitor in minutes. | `5` |
| `syntheticScreenshotRegularErrorUri` | string | (experimental) The uri of a screenshot taken on error. | `https://www.dynatrace.com/` |
| `syntheticScreenshotRegularUri` | string | (experimental) The uri of a regular screenshot. | `https://www.dynatrace.com/` |
| `syntheticScreenshotThumbnailErrorUri` | string | (experimental) The uri of the thumbnail of a screenshot taken on error. | `https://www.dynatrace.com/` |
| `syntheticScreenshotThumbnailUri` | string | (experimental) The uri of the thumbnail of a regular screenshot. | `https://www.dynatrace.com/` |
| `tags` | string[] | (experimental) A string array containing all string representations of tags that are assigned to the entity. This includes manual tags and auto tags. The string represention contains Context, Key and Value. | `['[context]key:value', 'key:value', 'value']` |
| `url` | string | (experimental) The url of a browser monitor. | `https://www.dynatrace.com/` |

## Synthetic test step

Fields used for dt.entity.synthetic_test_step.

### Synthetic test step fields

| Attribute | Type | Description | Examples |
| --- | --- | --- | --- |
| `belongs_to` | record | (stable) Relationship field that contains all `belongs_to`-relationships as nested fields.Opposite direction: `contains`**Relationships:**`string dt.entity.synthetic_test` | |
| `customIconPath` | string | (stable) A custom icon property. | |
| `entity.name` | string | (resource) (stable) All entities have an entity.name field. The following fields will be considered in order to determine the value: `entity.customized_name`, `entity.conditional_name`, `entity.detected_name`. | `easyTravel` |
| `entity.type` | string | (resource) (stable) The entity type. | `host`; `service` |
| `id` | string | (stable) The entity ID. Tags: `entity-id` | |
| `lifetime` | timeframe | (stable) A complex record that contains two number fields start and end representing the timestamps of the entity being seen for the first time and for the last time. DQL datatype Duration. | |
| `sequenceNumber` | long | (stable) The sequence number of the step within the synthetic HTTP monitor, indicating the order of execution of the steps. | `42`; `5`; `1` |
| `tags` | string[] | (experimental) A string array containing all string representations of tags that are assigned to the entity. This includes manual tags and auto tags. The string represention contains Context, Key and Value. | `['[context]key:value', 'key:value', 'value']` |

## VMWare Datacenter

### Query

Query entities in Grail.

```dql
fetch dt.entity.vmware_datacenter
| fieldsadd contains, entity.detected_name, entity.name, entity.type, icon, id, lifetime, managed_by, tags, virtualizationSupervisor
```

### VMWare Datacenter fields

| Attribute | Type | Description | Examples |
| --- | --- | --- | --- |
| `contains` | record | (stable) Relationship field that contains all `contains`-relationships as nested fields.Opposite direction: `belongs_to`**Relationships:**`string[] dt.entity.datastore``string[] dt.entity.host``string[] dt.entity.hypervisor``string[] dt.entity.hypervisor_disk``string[] dt.entity.virtualmachine` | |
| `customIconPath` | string | (stable) A custom icon property. | |
| `entity.detected_name` | string | (resource) (stable) The entity name as detected by Dynatrace or defined by the data source of the entity. Depending on the entity type this can involve different heuristics. | `ip-10-100-200-5.eu-west-1.compute.internal` |
| `entity.name` | string | (resource) (stable) All entities have an entity.name field. The following fields will be considered in order to determine the value: `entity.customized_name`, `entity.conditional_name`, `entity.detected_name`. | `easyTravel` |
| `entity.type` | string | (resource) (stable) The entity type. | `host`; `service` |
| `icon` | string | (stable) An icon property. | |
| `id` | string | (stable) The entity ID. Tags: `entity-id` | |
| `lifetime` | timeframe | (stable) A complex record that contains two number fields start and end representing the timestamps of the entity being seen for the first time and for the last time. DQL datatype Duration. | |
| `managed_by` | record | (stable) Relationship field that contains all `managed_by`-relationships as nested fields.Opposite direction: `manages`**Relationships:**`string dt.entity.vcenter` | |
| `tags` | string[] | (experimental) A string array containing all string representations of tags that are assigned to the entity. This includes manual tags and auto tags. The string represention contains Context, Key and Value. | `['[context]key:value', 'key:value', 'value']` |
| `virtualizationSupervisor` | string | (stable) A virtualizationSupervisor property. | |

## VMWare Hypervisor

### Query

Query entities in Grail.

```dql
fetch dt.entity.hypervisor
| fieldsadd belongs_to, connectionState, contains, cpuCapacity, cpuCores, entity.detected_name, entity.name, entity.type, hardwareModel, hardwareVendor, hypervisorType, icon, id, inMaintenance, lifetime, managed_by, managementZones, memoryTotal, powerState, productName, productVersion, runs, tags, uptime
```

### VMWare Hypervisor fields

| Attribute | Type | Description | Examples |
| --- | --- | --- | --- |
| `belongs_to` | record | (stable) Relationship field that contains all `belongs_to`-relationships as nested fields.Opposite direction: `contains`**Relationships:**`string dt.entity.hypervisor_cluster``string dt.entity.vmware_datacenter` | |
| `connectionState` | string | (stable) A connectionState property. | |
| `contains` | record | (stable) Relationship field that contains all `contains`-relationships as nested fields.Opposite direction: `belongs_to`**Relationships:**`string[] dt.entity.datastore``string[] dt.entity.hypervisor_disk``string[] dt.entity.network_interface` | |
| `cpuCapacity` | long | (experimental) A cpuCapacity property. | `42` |
| `cpuCores` | long | (experimental) Number of CPU cores on monitored host. | `4` |
| `customIconPath` | string | (stable) A custom icon property. | |
| `entity.detected_name` | string | (resource) (stable) The entity name as detected by Dynatrace or defined by the data source of the entity. Depending on the entity type this can involve different heuristics. | `ip-10-100-200-5.eu-west-1.compute.internal` |
| `entity.name` | string | (resource) (stable) All entities have an entity.name field. The following fields will be considered in order to determine the value: `entity.customized_name`, `entity.conditional_name`, `entity.detected_name`. | `easyTravel` |
| `entity.type` | string | (resource) (stable) The entity type. | `host`; `service` |
| `hardwareModel` | string | (stable) A hardwareModel property. | |
| `hardwareVendor` | string | (stable) A hardwareVendor property. | |
| `hypervisorType` | string | (stable) Discovered virtualization hypervisor. | `KVM`; `VMWARE` |
| `icon` | string | (stable) An icon property. | |
| `id` | string | (stable) The entity ID. Tags: `entity-id` | |
| `inMaintenance` | boolean | (stable) An inMaintenance property. | `true` |
| `lifetime` | timeframe | (stable) A complex record that contains two number fields start and end representing the timestamps of the entity being seen for the first time and for the last time. DQL datatype Duration. | |
| `managed_by` | record | (stable) Relationship field that contains all `managed_by`-relationships as nested fields.Opposite direction: `manages`**Relationships:**`string dt.entity.vcenter` | |
| `managementZones` | array | (stable) Managment zones this entity belongs to. | `Cloud: Google` |
| `memoryTotal` | long | (experimental) Total memory of monitored host, expressed in bytes. | `8141684736` |
| `oneAgentCustomHostName` | string | (stable) The custom name defined in OneAgent config. | |
| `powerState` | string | (stable) A powerState property. | |
| `productName` | string | (stable) A productName property. | |
| `productVersion` | string | (stable) A productVersion property. | |
| `runs` | record | (stable) Relationship field that contains all `runs`-relationships as nested fields.Opposite direction: `runs_on`**Relationships:**`string[] dt.entity.host``string[] dt.entity.virtualmachine` | |
| `tags` | string[] | (experimental) A string array containing all string representations of tags that are assigned to the entity. This includes manual tags and auto tags. The string represention contains Context, Key and Value. | `['[context]key:value', 'key:value', 'value']` |
| `uptime` | duration | (stable) An uptime property. | |

## VMWare Hypervisor Cluster

Fields used for dt.entity.hypervisor_cluster.

### Query

Query entities in Grail.

```dql
fetch dt.entity.hypervisor_cluster
| fieldsadd contains, entity.detected_name, entity.name, entity.type, icon, id, isDistributedResourceScheduler, isHighAvailability, lifetime, tags
```

### VMWare Hypervisor Cluster fields

| Attribute | Type | Description | Examples |
| --- | --- | --- | --- |
| `contains` | record | (stable) Relationship field that contains all `contains`-relationships as nested fields.Opposite direction: `belongs_to`**Relationships:**`string[] dt.entity.hypervisor` | |
| `customIconPath` | string | (stable) A custom icon property. | |
| `entity.detected_name` | string | (resource) (stable) The entity name as detected by Dynatrace or defined by the data source of the entity. Depending on the entity type this can involve different heuristics. | `ip-10-100-200-5.eu-west-1.compute.internal` |
| `entity.name` | string | (resource) (stable) All entities have an entity.name field. The following fields will be considered in order to determine the value: `entity.customized_name`, `entity.conditional_name`, `entity.detected_name`. | `easyTravel` |
| `entity.type` | string | (resource) (stable) The entity type. | `host`; `service` |
| `icon` | string | (stable) An icon property. | |
| `id` | string | (stable) The entity ID. Tags: `entity-id` | |
| `isDistributedResourceScheduler` | boolean | (stable) An isDistributedResourceScheduler property. | `true` |
| `isHighAvailability` | boolean | (stable) An isHighAvailability property. | `true` |
| `lifetime` | timeframe | (stable) A complex record that contains two number fields start and end representing the timestamps of the entity being seen for the first time and for the last time. DQL datatype Duration. | |
| `oneAgentCustomHostName` | string | (stable) The custom name defined in OneAgent config. | |
| `tags` | string[] | (experimental) A string array containing all string representations of tags that are assigned to the entity. This includes manual tags and auto tags. The string represention contains Context, Key and Value. | `['[context]key:value', 'key:value', 'value']` |

## VMWare Hypervisor Disk

### Query

Query entities in Grail.

```dql
fetch dt.entity.hypervisor_disk
| fieldsadd belongs_to, entity.detected_name, entity.name, entity.type, icon, id, lifetime, tags
```

### VMWare Hypervisor Disk fields

| Attribute | Type | Description | Examples |
| --- | --- | --- | --- |
| `belongs_to` | record | (stable) Relationship field that contains all `belongs_to`-relationships as nested fields.Opposite direction: `contains`**Relationships:**`string[] dt.entity.hypervisor``string[] dt.entity.vmware_datacenter` | |
| `customIconPath` | string | (stable) A custom icon property. | |
| `entity.detected_name` | string | (resource) (stable) The entity name as detected by Dynatrace or defined by the data source of the entity. Depending on the entity type this can involve different heuristics. | `ip-10-100-200-5.eu-west-1.compute.internal` |
| `entity.name` | string | (resource) (stable) All entities have an entity.name field. The following fields will be considered in order to determine the value: `entity.customized_name`, `entity.conditional_name`, `entity.detected_name`. | `easyTravel` |
| `entity.type` | string | (resource) (stable) The entity type. | `host`; `service` |
| `icon` | string | (stable) An icon property. | |
| `id` | string | (stable) The entity ID. Tags: `entity-id` | |
| `lifetime` | timeframe | (stable) A complex record that contains two number fields start and end representing the timestamps of the entity being seen for the first time and for the last time. DQL datatype Duration. | |
| `oneAgentCustomHostName` | string | (stable) The custom name defined in OneAgent config. | |
| `tags` | string[] | (experimental) A string array containing all string representations of tags that are assigned to the entity. This includes manual tags and auto tags. The string represention contains Context, Key and Value. | `['[context]key:value', 'key:value', 'value']` |

## VMWare Vcenter

### Query

Query entities in Grail.

```dql
fetch dt.entity.vcenter
| fieldsadd entity.detected_name, entity.name, entity.type, icon, id, lifetime, managementZones, manages, tags, vcenterFailedConnectionRetries, vcenterHostNumber, vcenterInfo, vcenterVmNumber, virtualizationSupervisor
```

### VMWare Vcenter fields

| Attribute | Type | Description | Examples |
| --- | --- | --- | --- |
| `awsNameTag` | string | (deprecated) AWS name tag. | |
| `boshName` | string | (stable) Name constructed from BOSH vcap metadata in form of name/id. | `mysql/fa96ff4c-8290-47ef-80c1-bbca9b4c699d` |
| `customIconPath` | string | (stable) A custom icon property. | |
| `entity.conditional_name` | string | (resource) (stable) The entity name as defined by conditional naming rules. This name will be calculated based on a rules on the cluster side. | `Cl-Prod1 Ser-1` |
| `entity.customized_name` | string | (resource) (stable) The entity name as defined in the entity settings screen. This name is statically defined by the user for a particular entity. | `Host 1234` |
| `entity.detected_name` | string | (resource) (stable) The entity name as detected by Dynatrace or defined by the data source of the entity. Depending on the entity type this can involve different heuristics. | `ip-10-100-200-5.eu-west-1.compute.internal` |
| `entity.name` | string | (resource) (stable) All entities have an entity.name field. The following fields will be considered in order to determine the value: `entity.customized_name`, `entity.conditional_name`, `entity.detected_name`. | `easyTravel` |
| `entity.type` | string | (resource) (stable) The entity type. | `host`; `service` |
| `gcpZone` | string | (stable) GCP zone, retrieved from instance metadata service. | |
| `icon` | string | (stable) An icon property. | |
| `id` | string | (stable) The entity ID. Tags: `entity-id` | |
| `lifetime` | timeframe | (stable) A complex record that contains two number fields start and end representing the timestamps of the entity being seen for the first time and for the last time. DQL datatype Duration. | |
| `managementZones` | array | (stable) Managment zones this entity belongs to. | `Cloud: Google` |
| `manages` | record | (stable) Relationship field that contains all `manages`-relationships as nested fields.Opposite direction: `managed_by`**Relationships:**`string[] dt.entity.hypervisor``string[] dt.entity.vmware_datacenter` | |
| `oneAgentCustomHostName` | string | (stable) The custom name defined in OneAgent config. | |
| `tags` | string[] | (experimental) A string array containing all string representations of tags that are assigned to the entity. This includes manual tags and auto tags. The string represention contains Context, Key and Value. | `['[context]key:value', 'key:value', 'value']` |
| `vcenterFailedConnectionRetries` | long | (experimental) A vcenterFailedConnectionRetries property. | `42` |
| `vcenterHostNumber` | long | (experimental) A vcenterHostNumber property. | `42` |
| `vcenterInfo` | string | (stable) A vcenterInfo property. | |
| `vcenterVmNumber` | long | (experimental) A vcenterVmNumber property. | `42` |
| `virtualizationSupervisor` | string | (stable) A virtualizationSupervisor property. | |

## VMWare Virtual Machine

Fields used for dt.entity.virtualmachine.

### VMWare Virtual Machine fields

| Attribute | Type | Description | Examples |
| --- | --- | --- | --- |
| `belongs_to` | record | (stable) Relationship field that contains all `belongs_to`-relationships as nested fields.Opposite direction: `contains`**Relationships:**`string dt.entity.vmware_datacenter` | |
| `connectionState` | string | (stable) A connectionState property. | |
| `contains` | record | (stable) Relationship field that contains all `contains`-relationships as nested fields.Opposite direction: `belongs_to`**Relationships:**`string[] dt.entity.datastore` | |
| `cpuCores` | long | (experimental) Number of CPU cores on monitored host. | `4` |
| `customIconPath` | string | (stable) A custom icon property. | |
| `entity.detected_name` | string | (resource) (stable) The entity name as detected by Dynatrace or defined by the data source of the entity. Depending on the entity type this can involve different heuristics. | `ip-10-100-200-5.eu-west-1.compute.internal` |
| `entity.name` | string | (resource) (stable) All entities have an entity.name field. The following fields will be considered in order to determine the value: `entity.customized_name`, `entity.conditional_name`, `entity.detected_name`. | `easyTravel` |
| `entity.type` | string | (resource) (stable) The entity type. | `host`; `service` |
| `guestOsFamily` | string | (stable) A guestOsFamily property. | |
| `hypervisorType` | string | (stable) Discovered virtualization hypervisor. | `KVM`; `VMWARE` |
| `icon` | string | (stable) An icon property. | |
| `id` | string | (stable) The entity ID. Tags: `entity-id` | |
| `ipAddress` | array | (stable) An array of IP addresses. | `10.150.160.2`; `10.150.160.3` |
| `lifetime` | timeframe | (stable) A complex record that contains two number fields start and end representing the timestamps of the entity being seen for the first time and for the last time. DQL datatype Duration. | |
| `memoryTotal` | long | (experimental) Total memory of monitored host, expressed in bytes. | `8141684736` |
| `osType` | string | (stable) Type of discovered operating system. | `LINUX`; `WINDOWS` |
| `osVersion` | string | (stable) Version of discovered operating system. | `Ubuntu 16.04.7 LTS (Xenial Xerus) (kernel 4.15.0-206-generic)`; `Windows Server 2022 Datacenter 21H2 2009, ver. 10.0.20348` |
| `powerState` | string | (stable) A powerState property. | |
| `runs` | record | (stable) Relationship field that contains all `runs`-relationships as nested fields.Opposite direction: `runs_on`**Relationships:**`string dt.entity.host` | |
| `runs_on` | record | (stable) Relationship field that contains all `runs_on`-relationships as nested fields.Opposite direction: `runs`**Relationships:**`string dt.entity.hypervisor` | |
| `state` | string | (experimental) State related to availability monitoring. | `RUNNING` |
| `tags` | string[] | (experimental) A string array containing all string representations of tags that are assigned to the entity. This includes manual tags and auto tags. The string represention contains Context, Key and Value. | `['[context]key:value', 'key:value', 'value']` |
| `uptime` | duration | (stable) An uptime property. | |
| `vmwareToolsRunningStatus` | string | (stable) A vmwareToolsRunningStatus property. | |
| `vmwareToolsStatus` | string | (stable) A vmwareToolsStatus property. | |
| `vmwareToolsVersion` | long | (experimental) A vmwareToolsVersion property. | `42` |
| `vmwareToolsVersionStatus` | string | (stable) A vmwareToolsVersionStatus property. | |
