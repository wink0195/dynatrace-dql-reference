# 04-dql-cookbook-and-best-practices.md

**Scope of this file:** Query performance practice, lookup data, worked example queries for logs, metrics, Davis problems, business events and security data, migration from SQL and Splunk, and the list of common mistakes.

One of six files forming the Dynatrace DQL reference, assembled 2026-07-24 from docs.dynatrace.com. The others are:

- `00-dql-overview-and-index.md` - Start here: what DQL is, a one-page cheat sheet, and the index of every command and function.
- `01-dql-language-fundamentals.md` - Grail storage model, query syntax, data types and operators.
- `02-dql-commands-reference.md` - All 31 DQL commands (the pipeline stages: fetch, filter, summarize, join and the rest) with syntax, parameters and examples.
- `03-dql-functions-reference.md` - All 217 DQL functions (string, time, math, aggregation, casting and the rest) with syntax, parameters and examples.
- `05-dql-field-reference.md` - Semantic Dictionary: the field names and types you can reference in a query, by namespace and by data model.

---

# Part 5 - Query performance and practice

## DQL best practices

*Source: https://docs.dynatrace.com/docs/platform/grail/dynatrace-query-language/dql-best-practices*

This page describes actions you can take to improve query performance.

#### Narrow the query time range

A shorter analysis window provides better performance based on identical data sets. Use available timeframe selectors provided by the user interface or directly specify the query time range within the [fetch command](https://docs.dynatrace.com/docs/platform/grail/dynatrace-query-language/commands).

```dql
fetch bizevents, from:-10m
```

#### Utilize available sampling options

Grail samples incoming data on write and allows the selection of these partitions within the DQL [fetch command](https://docs.dynatrace.com/docs/platform/grail/dynatrace-query-language/commands). Depending on the specified value, a fraction (`1/<samplingRatio>`) of all available raw records is returned.

The applicable value ranges for sampling are:

- 1: Default value, resulting in no applied sampling.
- 10
- 100
- 1000
- 10000

The following query uses sampling to improve query performance to observe an approximation of the number of spans per function invocation.

```dql
fetch spans, samplingRatio:100
| summarize c=count(), by: { span.kind, code.namespace, code.function }
| fieldsAdd c = c*100
```

#### Further options to limit the scanned amount of data

The DQL [fetch command](https://docs.dynatrace.com/docs/platform/grail/dynatrace-query-language/commands) provides further options to limit data processing by

- stopping processing after a specified amount of data

```dql
fetch logs, scanLimitGBytes:100
```

- filtering on specific Grail Buckets

```dql
fetch logs, bucket:{"default_logs", "logs_365_*"}
```

#### Recommended order of commands

Recommended order of commands

1. Reduce the number of processed records by filtering the data using, for example, the `filter` or `search` commands.

	- Try avoiding transformations like `| filter matchesValue(lower(k8s.namespace.name), "astro*")` and filter directly on the field such as: `| filter k8s.namespace.name ~ "astro*"`.
	- Try matching against words or phrases for text searches using `| filter content ~ "refused"`
	- Try to use inclusive filters and avoid negations such as `| filter not k8s.namespace.name ~ "astro*"`
	- Avoid `join` and `lookup` for filtering unless necessary. Filtering on enriched fields is suggested.
2. Select the amount of processed data by selecting fields early using the `fields`, `fieldsKeep`, or `fieldsRemove` commands.
3. Process the resulting dataset to achieve the required result set. Typically, non-transformative commands are used, such as `fieldsAdd`, `parse`, `append`.
4. Aggregate your data set using the `summarize` command to create a tabular result and `maketimeseries` if a time chart is required. Don't use `limit` before aggregating the data to prevent wrong aggregates unless intended.

**Example**

Applying the mentioned practices above leads to the following blueprint:

```dql
fetch logs, bucket:{"astroshop_log_*"}, from:-1d@d, samplingRatio:10
| filter loglevel=="ERROR" and k8s.namespace.name ~ "astroshop"
| filter content ~ "error"
| summarize c=count(), by:pod.name
| sort c desc
| limit 5
```

It is recommended to place `sort` at the end of the query. Sorting right after `fetch`, and continuing the query will reduce the query performance.

**Examples**

This example shows a query, where we put `sort` right after `fetch`.

It is recommended to place `sort` at the end of the query. Sorting right after `fetch` and then continuing the query will reduce the query performance. Example:

```dql
fetch logs
| sort timestamp desc
| filter content ~ "error"
```

This example shows the recommended order of putting `sort` at the end of the query.

```dql
fetch logs
| filter content ~ "error"
| sort timestamp desc
```

You can repeat the same command within one query and still stick to the recommended order. In the below example, you first filter the fetched content, then again you filter the parsed content, but the `sort` command and `summarize` function retain their positions:

```dql
fetch logs, bucket:{"astroshop_log_*"}, from:-1d@d, samplingRatio:10
| filter loglevel == "ERROR" and k8s.namespace.name ~ "astroshop"
| parse content, "ipaddr:ip ld ' POST ' ld:action ' HTTP/1.1 ' long:status ld"
| filter action == "/cart" or action == "/cart/checkout"
| summarize count = count(), by:{ ip, log.source }
| sort count desc
```

#### Use string comparisons with care

- Use `==` or `!=` whenever the value of a field is known.

```dql
fetch logs
| filter k8s.container.name == "coredns"
```

- Use `~` whenever the value of a field is only partly known or unknown.

```dql
fetch logs
| filter k8s.container.name ~ "core*"
```

#### Fields names to be avoided or used in backticks

It is not recommended to use the below eight reserved keywords as field identifiers (field names) or dimensions:

- true
- false
- null
- mod
- and
- or
- xor
- not

However, you can still use these words as field names, identifiers and dimensions if you put them in backticks ('`')

For example, if you have a dimension named 'true':

```dql
...
| fields x = true // creates a boolean field that is always true
```

```dql
...
| fields x = `true` // allows to access the custom dimension named 'true'
```

Similarly, if you need to sort by a field named 'not':

```dql
...
| sort not desc // sorts by a boolean value of dimension `desc`
```

```dql
...
| sort `not` desc // sorts descending by a field named `not`
```

## DQL use cases

*Source: https://docs.dynatrace.com/docs/platform/grail/dynatrace-query-language/dql-use-cases*

The following use cases show some of the ways you can use Dynatrace Query Language to leverage data ingested into Grail.

#### Parse JSON data and aggregate records

In this use case, let's assume that you need to check how many transactions were conducted by each payment service provider, and the share of each provider in the total number of transactions.

The content field for every record looks as below:

```json
{
   "country_code":"US",
   "session_id":"6a6c6b6d6a7c7b7f7a7c7b7a7f7",
   "invoicing_data":null,
   "bill_to":{
      "first_name":"John",
      "last_name":"Doe",
      "email":"john.doe@gmail.com",
      "phone":null
   },
   "payment_provider":"paypal"
}
```

You can use the `parse` command in combination with the [Dynatrace Pattern Language](https://docs.dynatrace.com/docs/platform/grail/dynatrace-pattern-language) for parsing JSON objects. The query parses the `payment_provider` field from the JSON data and groups the number of transactions by each provider using the `summarize` command, as well as calculates the total count of transactions. The share is calculated in a separate column, next to each provider's number of transactions.

```dql
fetch logs
| parse content, "JSON:json"
| fields payment = json[payment_provider]
| summarize
bank_card=countIf(payment=="bank_card"), bank_cardPer=toDouble(countIf(payment=="bank_card"))/toDouble(count()),
apple_pay=countIf(payment=="apple_pay"),apple_payPerc=toDouble(countIf(payment=="apple_pay"))/toDouble(count()),
paypal=countIf(payment=="paypal"),paypalPerc=toDouble(countIf(payment=="paypal"))/toDouble(count()),
google_pay=countIf(payment=="google_pay"),google_payPerc=toDouble(countIf(payment=="google_pay"))/toDouble(count()),
unpaid_booking=countIf(payment=="unpaid_booking"),unpaid_bookingPerc=toDouble(countIf(payment=="unpaid_booking"))/toDouble(count()),
total=count()
```

Results:

| bank_card | bank_cardPer | apple_pay | apple_payPerc | paypal | paypalPerc | google_pay | google_payPerc | unpaid_booking | unpaid_bookingPerc | total |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 345 | 0.19425675675675674 | 353 | 0.19876126126126126 | 360 | 0.20270270270270271 | 364 | 0.20495495495495494 | 354 | 0.19932432432432431 | 1776 |

#### Extract the first 'n' characters from the field.

In this example, you have a field called `kiosk` and need to extract the first three characters to identify the location abbreviation of the kiosk.

```json
{
      "kiosk": "LAOBAUA729"
}
```

```dql
...
| parse kiosk, "DATA{3}:kioskLoc"
| fields kiosk, kioskLoc
```

Results:

| kiosk | kioskLoc |
| --- | --- |
| LAOBAUA729 | LAO |

#### Extract information from an XML element

In this use case, an API gateway creates logs in XML format and you want to extract some information from it.

The XML field for every record looks as below:

```
<log-entry serial='1467' domain='bca_icas_soa'>
   <date>Fri Sep 21 2023</date>
   <time utc='1380295304719'>11:21:44</time>
   <date-time>2012-09-21T11:21:44</date-time>
   <type>xmlfirewall</type>
   <class>xmlfirewall</class>
   <object>example-Firewall</object>
   <level num='3'>error</level>
   <transaction-type>error</transaction-type>
   <transaction>6187</transaction>
   <client>127.0.0.1</client>
   <code>0x01130007</code>
   <file></file>
   <message>Failed to establish backend connection</message>
</log-entry>
```

In the DQL query, you need to use the [DPL matcher](https://docs.dynatrace.com/docs/platform/grail/dynatrace-pattern-language/dpl-xml) to extract the whole XML element:

```dql
...
| parse content, "XML(excludeRoot=true):xml"
| fields domain = xml[`@domain`],
         serial = toLong(xml[`@serial`]),
         object = xml[object],
         transaction = xml[transaction],
         code = xml[code]
```

Results:

| domain | serial | object | transaction | code |
| --- | --- | --- | --- | --- |
| bca_icas_soa | 1467 | example-Firewall | 6187 | 0x01130007 |

#### Investigate security incidents in Kubernetes clusters Threat hunting

(Application Security)

In this use case, you perform queries using [Investigations **Investigations**](https://docs.dynatrace.com/docs/secure/investigations) to analyze unauthorized requests in your Kubernetes audit logs. Follow different investigation paths, navigate between executed queries, and get a detailed overview of your results in the original format.

- [Threat hunting and forensics](https://docs.dynatrace.com/docs/secure/use-cases/threat-hunting)

## Lookup data in Grail

*Source: https://docs.dynatrace.com/docs/platform/grail/lookup-data*

Storing lookup data in [Grail](https://docs.dynatrace.com#grail) enables you to enrich your observability data with your custom data. You can upload your lookup data and join it with your existing data in Grail, such as `logs`, `events`, `spans`, or `metrics`.

Dynatrace stores lookup data as tabular files in the Resource Store, which is part of Grail. You can upload and manage your lookup data through the [Resource Store API](https://docs.dynatrace.com#lookup-files-rest-api). Once stored in Grail, you can use your lookup files to enrich your data within [DQL](https://docs.dynatrace.com/docs/platform/grail/dynatrace-query-language) queries.

> **Tip:**
>
> You can define lookup tables in [Investigations **Investigations**](https://docs.dynatrace.com/docs/secure/investigations), which currently provides the only user interface for creating and managing lookup tables without using the API. For instructions, see `Create and use lookup tables`.

### Lookup files

Static data, such as lookup tables, can be permanently stored in Grail as files. We reference files via a file path such as `/lookups/http_status_codes`. The following conventions apply to file paths, effectively organizing the files stored in Grail in a folder-like structure:

- Must contain only alphanumeric characters (`a-zA-Z0-9`), `-`, `_`, `.`, or `/`.
- Must start with `/`.
- Must end with `a-zA-Z0-9`.
- Must contain at least two `/` characters.
- Between any two consecutive `/` characters, there must be at least one alphanumeric character (`a-zA-Z0-9`).

> **Important:**
>
> The file path must start with `/lookups` when storing lookup data in Grail.

#### Organize your files

The naming conventions allow you to organize your files like a regular file system. Using prefixes that mimic folders, such as in the file path `/lookups/my_team/allow_list`, makes it convenient to find and manage your lookup files stored in Grail.

### Permissions

To read lookup data stored in Grail, the policy bound to your user group must contain the following permission:

- `storage:files:read`

To upload lookup data to Grail via REST API or to delete it, the policy bound to your user group must contain the following permissions:

- `storage:files:write`
- `storage:files:delete`

All permissions can be restricted to specific paths or prefixes, giving users access to only a limited set of files. To learn more about setting up the required permissions, see [Permissions in Grail](https://docs.dynatrace.com/docs/platform/grail/organize-data/assign-permissions-in-grail).

When creating an OAuth token or platform token to make API calls from an API client, ensure these permissions are also configured for the token. The user linked to that OAuth token or platform token must have these permissions assigned.

> **Note - Create policies for lookup data access:**
>
> You can configure permissions with [Account Management](https://docs.dynatrace.com/docs/manage/account-management). To grant full access to all lookup data in `/lookups/`, you can create a policy (**Identity & access management** > **Policy management** > **Create policy**) with the following statements:
>
>
>
> ```dql
> ALLOW storage:files:read WHERE storage:file-path startsWith "/lookups/";
> ALLOW storage:files:write WHERE storage:file-path startsWith "/lookups/";
> ALLOW storage:files:delete WHERE storage:file-path startsWith "/lookups/";
> ```
>
> As another example, to give read-only access to all lookup data in `/lookups/`, you can use the following statement:
>
>
>
> ```dql
> ALLOW storage:files:read WHERE storage:file-path startsWith "/lookups/";
> ```

### Limits

The following limits apply for storing lookup data in Grail:

| Limit | Value |
| --- | --- |
| Maximum number of files per environment | `10,000` |
| Maximum file size | `100 MB` |
| Maximum number of fields | `128` |

### Licensing

Lookup data in Grail is available to customers with [Dynatrace Platform Subscription (DPS)](https://docs.dynatrace.com/docs/license). The usage of lookup data in Grail generates Events powered by Grail consumption. For details, see the [Events powered by Grail overview](https://docs.dynatrace.com/docs/license/capabilities/events).

### Manage lookup files

#### Manage lookup files via REST API

You can manage your lookup files in Grail via the Resource Store API. Dynatrace offers API calls to:

- Upload your lookup data to Grail
- Delete your lookup data from Grail
- Test parsing the lookup data you want to upload with DPL

To update a file's content, you need to reupload the whole file and overwrite the existing file.

The Resource Store API uses the [Dynatrace Pattern Language](https://docs.dynatrace.com/docs/platform/grail/dynatrace-pattern-language) to parse uploaded data and convert it into a tabular storage format. This provides complete flexibility regarding the uploaded data, supporting various text-based formats, including `CSV`, `JSONL`, or `XML`.

**Access API documentation**

To access the Swagger API documentation for the Resource Store API and to start making API requests using Swagger:

1. Search for and select **Dynatrace API**.
2. In the **Select a definition** field, select **Grail - Resource Store**.
3. (Optional) Authenticate with your API token if you want to use Swagger to execute your requests. For details, see [Authentication](https://docs.dynatrace.com/docs/manage/identity-access-management/access-tokens-and-oauth-clients/platform-tokens). Select the **Try it out** button to interact with the API directly from the documentation.
4. Perform one of the following actions.

| To do this | Go to **Lookup Data** and select this |
| --- | --- |
| Test parsing your to-be-uploaded lookup data without storing the result in Grail. | **POST/platform/storage/resource-store/v1/files/tabular/lookup:test-pattern** |
| Upload your lookup data and store it as a new tabular file in Grail or replace an existing one. | **POST/platform/storage/resource-store/v1/files/tabular/lookup:upload** |
| Delete the file from the Resource Store. | **POST/platform/storage/resource-store/v1/files:delete** |

**Parse lookup data**

The API provides the `/platform/storage/resource-store/v1/files/tabular/lookup:test-pattern` endpoint, which previews the uploaded results without persisting them as a file in Grail. The endpoint helps you define the DPL pattern that fits the format of your data.

The endpoint accepts input as `multipart/form-data` with a `content` part for the uploaded data and a `request` part for additional parameters. The only required parameter in the request part is the `parsePattern` parameter, which provides the DPL pattern to parse the uploaded text-based data. For more details, see the Swagger API documentation.

You can define any DPL pattern that matches your data. Every pattern match produces a record. The following example shows uploaded CSV data in the following format:

```dql
Code,Category,Message
100,informational,Continue
101,informational,Switching Protocols
...
```

The DPL pattern `INT:code ',' LD:category ',' LD:message` matches the content and produces a record with fields `code`, `category`, and `message` for every line except for the header line. You can use the `skippedRecords` parameter to exclude header lines where the pattern matches also the header lines.

With the same data in JSONL format you can use the `JSON:json` DPL pattern:

```dql
{"code": 100, "category": "informational", "message": "Continue"}
{"code": 101, "category": "informational", "message": "Switching Protocols"}
...
```

Suppose the specified DPL pattern results in a single record-type field. In that case, nested fields are extracted to the root level by default. This behavior is configurable via the `autoFlatten` parameter.

Suppose you also provide a `lookupField` parameter in the API request. In that case, the specified field will be used to deduplicate the result if identical values appear in multiple records.

The following example shows a curl command for interacting with the Resource Store API using a platform token to test a DPL pattern:

```bash
curl -X 'POST' \
'https://<environment>.apps.dynatrace.com/platform/storage/resource-store/v1/files/tabular/lookup:test-pattern' \
-H 'accept: */*' \
-H 'Content-Type: multipart/form-data' \
-H 'Authorization: Bearer <platformtoken>' \
-F 'request={
 "parsePattern":"JSON:json",
 "lookupField":"code"
}' \
-F 'content=@http_status_codes.jsonl'
```

The response includes the number of records that matched the pattern and a preview of up to 100 records.

**Store lookup data**

The API provides the `/platform/storage/resource-store/v1/files/tabular/lookup:upload` endpoint, which allows you to upload and store your lookup data as a tabular file in Grail.

The endpoint accepts input as `multipart/form-data` with a `content` part for the uploaded data and a `request` part for additional parameters. In the content part, you can submit your data in a text-based format. For details, see [Parse lookup data](https://docs.dynatrace.com#parse-lookup-data). The required parameters in the request part are:

- `parsePattern` for providing the DPL pattern to parse the uploaded data
- `lookupField` for defining the extracted field with the identifier of the record
- `filePath` as the fully qualified file path of the tabular file to store the lookup data in Grail

Use the `displayName` and `description` parameters to include additional meta information. For more details, see the Swagger API documentation.

If you want to update the contents of a file, you need to reupload it. If the `filePath` already exists, use the `overwrite` parameter.

The following example shows a curl command for interacting with the Resource Store API using a platform token to store your lookup data:

```bash
curl -X 'POST' \
 'https://<environment>.apps.dynatrace.com/platform/storage/resource-store/v1/files/tabular/lookup:upload' \
 -H 'accept: */*' \
 -H 'Content-Type: multipart/form-data' \
 -H 'Authorization: Bearer <platformtoken>' \
 -F 'request={
 "parsePattern":"JSON:json",
 "lookupField":"code",
 "filePath":"/lookups/http_status_codes",
 "displayName":"My lookup data",
 "description":"Description of my lookup data"
 }' \
 -F 'content=@http_status_codes.jsonl'
```

**Delete lookup data**

You can use the `/platform/storage/resource-store/v1/files:delete` endpoint to delete files that are no longer needed. The only required parameter is the `filePath` parameter, referencing the file to be deleted. Note that deleting a file is irreversible.

The following example shows a curl command for interacting with the Resource Store API using a platform token to delete an existing lookup file:

```bash
curl -X 'POST' \
 'https://<environment>.apps.dynatrace.com/platform/storage/resource-store/v1/files:delete' \
 -H 'accept: */*' \
 -H 'Content-Type: application/json' \
 -H 'Authorization: Bearer <platformtoken>' \
 -d '{"filePath": "/lookups/http_status_codes"}'
```

#### Manage lookup files with DQL

With DQL, you can fetch the `dt.system.files` table to get a list of all accessible files stored in Grail:

```dql
fetch dt.system.files
```

If you want to search for specific files, you can add the `search` or `filter` commands to the above example. The autocomplete suggestions within the DQL Code Editor will also help you find your files.

Use the `load` command if you want to inspect the contents of a file:

```dql
load "/lookups/http_status_codes"
```

### Enrich your data

You can use the `load` command to retrieve the tabular data from your lookup files in DQL and combine it with commands such as `lookup` or `join` to add additional context to your observability data:

```dql
fetch spans
| lookup [ load "/lookups/http_status_codes" ],
    sourcefield: http.response.status_code,
    lookupField: code
```

# Part 6 - Cookbook by data type

Worked queries for each kind of data in Grail.

## Logs

*Source: https://docs.dynatrace.com/docs/analyze-explore-automate/logs/logs-on-grail-examples*

Log Management and Analytics powered by Grail enables you to pinpoint and retrieve any log data with the help of [Dynatrace Query Language](https://docs.dynatrace.com/docs/platform/grail/dynatrace-query-language). After reviewing the `fundamentals of DQL queries`, use the examples on this page to start getting answers from your log data.

To run DQL queries with logs on Grail, go to Logs and Events **Logs & Events Classic** > **Advanced mode**.

- `Example 1` - Get the distribution of HTTP status codes and counts per error type.
- `Example 2` - Define an average cart size based on logs.
- `Example 3` - Track user changes with audit logs.
- `Example 4` - Create a log metric.
- `Example 5` - Create a log alert.

#### Example 1: Status codes and counts

In this example, you get the distribution of HTTP status codes and counts per error type.

The proxy server logs HTTP response status codes. You need to see the response code distribution over a certain timeframe, and focus on errors.

1. Search for relevant logs.

You need to start with a search for logs from the HAProxy instance. As the `haproxy` string is included in the log message, let's use the `contains()` function.

```dql
fetch logs
| filter contains(content, "haproxy")
```

A search for the `haproxy` string is performed across all records in the timeframe, so you should narrow it to optimize the query. If the entity that produces logs can be identified in advance, it's much more cost-effective to search within that specific entity.

```dql
fetch logs
| filter dt.entity.process_group=="PROCESS_GROUP-123F4A56BCDA0EA9"
```

**Results table**

| timestamp | content | log.source | dt.entity.host | … |
| --- | --- | --- | --- | --- |
| 2022-08-10 14:05:42 | 2022-08-10T11:05:42Z localhost haproxy[12529]: 123.45.67.891:23456 http-in~ individual_servers/abcde1 123/0/0/1/456 HTTP_STATUS 200 284 - - –NN 5749/5745/0/1/0… | /var/abcde/abc/defrghytji/HOST-1… | HOST-AB-12-34567 | … |
| 2022-08-10 14:05:46 | 2022-08-10T11:05:46Z localhost haproxy[12528]: 12.345.67.123:12345 http-in~ local/local1 5432/0/0/103/1234 HTTP_STATUS 200 138 - - – 7416/7413/407/408/0 0/… | /var/abcde/abc/defrghytji/HOST-A2… | HOST-CD-76-54321 | … |
| 2022-08-10 14:05:50 | 2022-08-10T11:05:50Z localhost haproxy[12529]: 11.222.33.123:45678 http-in~ local/local1 19/0/1/110/123 HTTP_STATUS 204 64 - - – 5753/5749/358/359/0 0/0… | /var/abcde/abc/defrghytji/HOST-A23… | HOST-AR-78-12345 | … |

2. Extract your metric from the content field.

The log content field includes the HTTP_STATUS codes you need. Now let's use the `parse` command to create a [Dynatrace Pattern Language](https://docs.dynatrace.com/docs/platform/grail/dynatrace-pattern-language) pattern with the following elements:

	- `LD`: start by matching any [line data](https://docs.dynatrace.com/docs/platform/grail/dynatrace-pattern-language/log-processing-lines-strings#line-data) at the beginning of the field
	- `'HTTP_STATUS '`: [literal expression](https://docs.dynatrace.com/docs/platform/grail/dynatrace-pattern-language/log-processing-literal-expression) that immediately precedes the numerical Http Status, and takes into account a space
	- `INT:httpstatus`: [integer](https://docs.dynatrace.com/docs/platform/grail/dynatrace-pattern-language/log-processing-numeric#int-integer) that will be parsed out as a new field `httpstatus`

```dql
fetch logs
| filter dt.entity.process_group=="PROCESS_GROUP-123F4A56BCDA0EA9"
| parse content, "LD 'HTTP_STATUS ' INT:httpstatus"
```

**Results table**

| timestamp | content | httpstatus |
| --- | --- | --- |
| 2022-08-10 14:05:42 | 2022-08-10T11:05:42Z localhost haproxy[12529]: 123.45.67.891:23456 http-in~ individual_servers/abcde1 123/0/0/1/456 HTTP_STATUS 200 284 - - –NN 5749/5745/0/1/ 0… | 200 |
| 2022-08-10 14:05:46 | 2022-08-10T11:05:46Z localhost haproxy[12528]: 12.345.67.123:12345 http-in~ local/local1 5432/0/0/103/1234 HTTP_STATUS 200 138 - - – 7416/7413/407/408/0 0/… | 200 |
| 2022-08-10 14:05:50 | 2022-08-10T11:05:50Z localhost haproxy[12529]: 11.222.33.123:45678 http-in~ local/local1 19/0/1/110/123 HTTP_STATUS 204 64 - - – 5753/5749/358/359/0 0/0… | 204 |

3. Filter a range of values.

You can select a range of values for further analysis using DQL. We select only the HTTP status codes that begin with 400 and higher, as those include client side and server side errors.

```dql
fetch logs
| filter dt.entity.process_group=="PROCESS_GROUP-802F3A32CECA0EA9"
| parse content, "LD 'HTTP_STATUS ' INT:httpstatus"
| filter httpstatus >= 400
```

4. Aggregate the results.

You need to aggregate the results with count() to get a summary of how many times each status code occurs.

```dql
fetch logs
| filter dt.entity.process_group=="PROCESS_GROUP-802F3A32CECA0EA9"
| parse content, "LD 'HTTP_STATUS ' INT:httpstatus"
| filter httpstatus >= 400
| summarize count(), by:{httpstatus}
```

**Results table**

| count() | httpstatus |
| --- | --- |
| 4 | 403 |
| 779 | 404 |
| 1 | 500 |
| 9 | 503 |

#### Example 2: Average cart size

In this example, you will define an average cart size based on logs.

Your application logs context data that is relevant to your business. You need to retrieve that data from logs and create a report for a specific timeframe.

1. Select the specific process data for a defined timeframe.

You need to query logs from the last three hours, which is your timeframe, and then specify the process that handles cart actions in your store, `cartservice cartservice-*`.

```dql
fetch logs, from:now()-3h
| filter dt.process.name=="cartservice cartservice-*"
```

**Results table**

| timestamp | content | log.source | dt.process.name | … |
| --- | --- | --- | --- | --- |
| 2022-08-05 11:29:57 | {"@t":"2022-08-05T08:29:57.6864969Z","@m":"Slow GetCartAsync request detected for userId=a433448b-c38d-4144-9591-f510829d4gh2","@i":"abc0f94a"} | /var/log/pods/prod_cartservice-74c8d7d674-7dqf | cartservice cartservice-* | … |
| 2022-08-05 11:29:57 | {"@t":"2022-08-05T08:29:57.8068740Z","@m":"No carts for user ab51dc18-7724-44fb-cdf8-8bda633f0022","@i":"c9315217"} | /var/log/pods/prod_cartservice-74c8d7d674-7dqf | cartservice cartservice-* | … |
| 2022-08-05 11:29:58 | {"@t":"2022-08-05T08:29:57.6864541Z","@m":"GetCartAsync called with userId=z433448a-c38d-4123-9591-f510829d4ab2","@i":"1feab40c"} | /var/log/pods/prod_cartservice-74c8d7d674-7dqf | cartservice cartservice-* | … |
| 2022-08-05 11:30:01 | {"@t":"2022-08-05T08:30:01.1058085Z","@m":"Checking CartService Health","@i":"a01f1123"} | /var/log/pods/prod_cartservice-74c8d7d674-7dqf | cartservice cartservice-* | … |

2. Check the types and counts of products added to carts.

You need to get an overview of the type and quantity of products users added to their carts. Since logs contain various events, you need to specify the events where items were added to carts, using the `contains()` function. To clean up the results table, it is a good idea to leave only timestamp and log content.

```dql
fetch logs, from:now()-3h
| filter dt.process.name=="cartservice cartservice-*"
| filter contains(content, "AddItemAsync")
| fields timestamp, content
```

**Results table**

| timestamp | content |
| --- | --- |
| 2022-08-05 11:55:04 | {"@t":"2022-08-05T08:55:04.9934166Z","@m":"AddItemAsync called with userId=a332eabc-f52f-40d5-a09f-51bb96f5d119, productId=1ZYFJ3GM2N, quantity=1","@i":"18b35248"} |
| 2022-08-05 11:55:07 | {"@t":"2022-08-05T08:55:07.1405993Z","@m":"AddItemAsync called with userId=5ddcdd66-f0fd-4608-839e-0cd7841a3bbc, productId=L2ECAV7KIM, quantity=5","@i":"04fe325f"} |
| 2022-08-05 11:55:32 | {"@t":"2022-08-05T08:55:32.5027148Z","@m":"AddItemAsync called with userId=66734557-683c-4864-b3c7-8f08b52f0b17, productId=LS3PSXUNUM, quantity=5","@i":"987426bd"} |
| 2022-08-05 11:30:01 | {"@t":"2022-08-05T08:55:58.6888309Z","@m":"AddItemAsync called with userId=c673ca76-3966-4174-b950-4c3f3aa22dfe, productId=4SIQT8TOJO, quantity=2","@i":"99a07cd5"} |

3. Extract the products and corresponding quantities.

You need to extract the product identifiers and quantities from logs with the `parse` command.

Using the [Dynatrace Pattern Language](https://docs.dynatrace.com/docs/platform/grail/dynatrace-pattern-language), create a pattern and match the following parts of the `content` field:

	- `LD`: start by matching any [line data](https://docs.dynatrace.com/docs/platform/grail/dynatrace-pattern-language/log-processing-lines-strings#line-data) at the start of the field
	- `'userId='`: [literal expression](https://docs.dynatrace.com/docs/platform/grail/dynatrace-pattern-language/log-processing-literal-expression) that immediately precedes user ID
	- `LD:userId`: any line data that will be parsed out as a new field with the `userId` name
	- `', productId='`: literal expression that ends user ID and separates it from product ID
	- `LD:productId`: any line data that will be parsed out as a new field with the `productId` name
	- `', quantity='`: literal expression that ends product ID and separates it from quantity
	- `INT:productQuantity`: [integer](https://docs.dynatrace.com/docs/platform/grail/dynatrace-pattern-language/log-processing-numeric#int-integer) that will be parsed out as a new field with the `productQuantity` name

The remaining fields are ignored.

```dql
fetch logs, from:now()-3h
| filter dt.process.name=="cartservice cartservice-*"
| filter contains(content, "AddItemAsync")
| fields timestamp, content
| parse content, "LD 'userId=' LD:userId ', productId=' LD:productId ', quantity=' INT:productQuantity"
```

**Results table**

| timestamp | content | userId | productId | productQuantity |
| --- | --- | --- | --- | --- |
| 2022-08-05 11:55:04 | {"@t":"2022-08-05T08:55:04.9934166Z","@m":"AddItemAsync called with userId=a332efea-f52f-40d5-a09f-51bb96f5d119, productId=1ZYFJ3GM2N, quantity=1","@i":"18b35248"} | a332efea-f52f-40d5-a09f-51bb96f5d119 | 1ZYFJ3GM2N | 1 |
| 2022-08-05 11:55:07 | {"@t":"2022-08-05T08:55:07.1405993Z","@m":"AddItemAsync called with userId=5bdcdd66-f0fd-4608-839e-0cd7841a3bbc, productId=L2ECAV7KIM, quantity=5","@i":"04fe325f"} | 5bdcdd66-f0fd-4608-839e-0cd7841a3bbc | L2ECAV7KIM | 5 |
| 2022-08-05 11:55:32 | {"@t":"2022-08-05T08:55:32.5027148Z","@m":"AddItemAsync called with userId=66734557-683c-4864-c3c7-8f08b52f0b17, productId=LS3PSXUNUM, quantity=5","@i":"987426bd"} | 66734557-683c-4864-c3c7-8f08b52f0b17 | LS3PSXUNUM | 5 |
| 2022-08-05 11:30:01 | {"@t":"2022-08-05T08:55:58.6888309Z","@m":"AddItemAsync called with userId=d673ca76-3966-4174-b950-4c3f3aa22dfe, productId=4SIQT8TOJO, quantity=2","@i":"99a07cd5"} | d673ca76-3966-4174-b950-4c3f3aa22dfe | 4SIQT8TOJO | 2 |

4. Clean the data.

As the user ID and the original log record are no longer relevant, let's clean up the result table using the `fields` command.

```dql
fetch logs, from:now()-3h
| filter dt.process.name=="cartservice cartservice-*"
| filter contains(content, "AddItemAsync")
| fields timestamp, content
| parse content, "LD 'userId=' LD:userId ', productId=' LD:productId ', quantity=' INT:productQuantity"
| fields productId , productQuantity
```

**Results table**

| productId | productQuantity |
| --- | --- |
| 1ZYFJ3GM2N | 1 |
| L2ECAV7KIM | 5 |
| LS3PSXUNUM | 5 |
| 4SIQT8TOJO | 2 |

5. Summarize events per product.

To see the total amount of each product added to a cart, use the `sum()` function.

```dql
fetch logs, from:now()-3h
| filter dt.process.name=="cartservice cartservice-*"
| filter contains(content, "AddItemAsync")
| fields timestamp, content
| parse content, "LD 'userId=' LD:userId ', productId=' LD:productId ', quantity=' INT:productQuantity"
| fields productId , productQuantity
| summarize sum(productQuantity), by:{productId}
```

**Results table**

| productId | sum(productQuantity) |
| --- | --- |
| APUK6V6EV0 | 61 |
| B9ECA1YMWWN1N4OV7KIM | 47 |
| 66CDHSJNUP | 38 |
| 9DIQT8TOJO | 32 |

6. Find the most popular products.

To understand the behavior of an average user, we want to determine the average size of the cart for each product. To do that, we use the `avg()` function and name the new field `averageProductQuantity`. Then we sort the average values from highest to lowest, and we limit the results so that we see the five most popular products.

```dql
fetch logs, from:now()-3h
| filter dt.process.name=="cartservice cartservice-*"
| filter contains(content, "AddItemAsync")
| fields timestamp, content
| parse content, "LD 'userId=' LD:userId ', productId=' LD:productId ', quantity=' INT:productQuantity"
| fields productId , productQuantity
| summarize averageProductQuantity = avg(productQuantity), by:{productId}
| sort averageProductQuantity desc
| limit 5
```

**Results table**

| averageProductQuantity | productId |
| --- | --- |
| 4.746268656716418 | 1ZYFJ3GM2N |
| 4.4375 | 26VCHSJNUP |
| 4.415584415584416 | LS3PSXUNUM |
| 4.3604651162790695 | L4ECAV7KIM |
| 4.2682926829268295 | 1YMWWN1N4O |

#### Example 3: Track user changes

In this example, you track user changes with audit logs. You want to track the type and quantity of actions performed by users.

1. Check the availability of recent audits logs.

	- Find out if any audit logs have been available within the last five minutes.
	- Set the time range and filter only logs whose source path ends with your designated path.

```dql
fetch logs, from:now()-5m
| filter endsWith(log.source,"change.log")
```

**Results table**

| content | timestamp | dt.entity.host | dt.entity.process_group |
| --- | --- | --- | --- |
| 2022-07-15 09:08:00 UTC {"eventType":"UPDATE","tenantId":"abc","use… | 15.7.2022 12:08 | HOST-1 | PROCESS_GROUP-12ED48520DB559D1 |
| 2022-07-15 09:08:07 UTC {"eventType":"CREATE","tenantId":"efg","use… | 15.7.2022 12:08:07 | HOST-2 | PROCESS_GROUP-34ED48520DB559D2 |
| 2022-07-15 09:11:19 UTC {"eventType":"UPDATE","tenantId":"hij","use… | 15.7.2022 12:11:19 | HOST-3 | PROCESS_GROUP-56ED48520DB559D3 |
| 2022-07-15 09:11:19 UTC {"eventType":"DELETE","tenantId":"klm","use… | 15.7.2022 12:11:19 | HOST-4 | PROCESS_GROUP-78ED48520DB559D4 |

2. Extract relevant fields for a single user.

	- The retrieved table includes record updates, deletions, and creations.
	- If you limit your query to the last result, you can understand actions performed by a single user.

Then we do the following:

	- Use `parse` to turn the `content` field into a JSON object
	- Use `fieldsAdd` to extract relevant fields from that object
	- Use `fields` to add a relevant field
	- Use `fieldsRemove` to retrieve only the columns that you need

```dql
fetch logs, from:now()-5m
| filter endsWith(log.source,"change.log")
| limit 1
| parse content, "TIMESTAMP('yyyy-MM-dd HH:mm:ss'):ts LD JSON:settings"
| fields ts, settings
| fieldsAdd type = settings[eventType], tenant = settings[tenantId], user = settings[userId]
| fieldsRemove settings
```

**Results table**

| ts | type | tenant | user |
| --- | --- | --- | --- |
| 2022-07-14 09:19:34 | UPDATE | abc | 1aae042c-ab34-4f01-8d46-128971703d5a |

3. Get the users who performed updates and deletions.

To get users who made updates or deletions only:

	- Remove the `limit` command
	- Add a filter for the two action types: update and delete.

```dql
fetch logs, from:now()-5m
| filter endsWith(log.source,"change.log")
| parse content, "TIMESTAMP('yyyy-MM-dd HH:mm:ss'):ts LD JSON:settings"
| fields ts, settings
| fieldsAdd type = settings[eventType], tenant = settings[tenantId], user = settings[userId]
| fieldsRemove settings
| filter in(type,array("UPDATE","DELETE"))
```

**Results table**

| ts | type | tenant | user |
| --- | --- | --- | --- |
| 2022-07-14 09:19:34 | UPDATE | abc | 2aae042c-ab34-4f01-8d46-128971703d5b |
| 2022-07-14 05:11:04 | UPDATE | abc | 386b63fc-1516-4b46-9714-ee53dd76c99c |
| 2022-07-14 05:00:49 | DELETE | abc | 486b63fc-1516-4b46-9714-ee53dd76c99d |
| 2022-07-14 04:21:43 | DELETE | abc | 586b63fc-1516-4b46-9714-ee53dd76c99e |

4. Find out the change types and the number of changes performed by each user.

You can count the records using the `summarize` command.

```dql
fetch logs, from:now()-5m
| filter endsWith(log.source,"change.log")
| parse content, "TIMESTAMP('yyyy-MM-dd HH:mm:ss'):ts LD JSON:settings"
| fields ts, settings
| fieldsAdd type = settings[eventType], tenant = settings[tenantId], user = settings[userId]
| fieldsRemove settings
| filter in(type,array("UPDATE","DELETE"))
| summarize count(), by:{user,type}
```

**Results table**

| user | type | count() |
| --- | --- | --- |
| 686b63fc-1516-4b46-9714-ee53dd76c99f | DELETE | 78 |
| 786b63fc-1516-4b46-9714-ee53dd76c99g | UPDATE | 34 |
| 8aae042c-ab34-4f01-8d46-128971703d5h | UPDATE | 20 |
| 9d4a7ac8-e451-6469-cced-6f4358ef343i | UPDATE | 17 |

5. Count the events per user, split by action type (create, update, delete).

You can perform the calculation by combining the `summarize` commmand with the `countIf` function.

```dql
fetch logs, from:now()-5m
| filter endsWith(log.source,"change.log")
| parse content, "TIMESTAMP('yyyy-MM-dd HH:mm:ss'):ts LD JSON:settings"
| fields ts, settings
| fieldsAdd type = settings[eventType], tenant = settings[tenantId], user = settings[userId]
| fieldsRemove settings
| filter in(type,array("UPDATE","DELETE"))
| summarize {countIf(type=="CREATE"), countIf(type=="UPDATE"), countIf(type=="DELETE")}, by:{tenant, user}
```

**Results table**

| tenant | user | countIf(type=="CREATE") | countIf(type=="UPDATE") | countIf(type=="DELETE") |
| --- | --- | --- | --- | --- |
| def | 186b63fc-1516-4b46-9714-ee53dd76c99a | 0 | 34 | 78 |
| ghi | 2aae042c-ab34-4f01-8d46-128971703d5b | 19 | 20 | 8 |
| jkl | 3d4a7ac8-e451-6469-cced-6f4358ef343c | 2 | 17 | 11 |

#### Example 4: Create a log metric

In this example, you need to count how many refused connections are recorded in your log data. For that, filter the correct logs and turn the number of occurrences into a log metric.

- [Create connections refused metric](https://docs.dynatrace.com/docs/analyze-explore-automate/logs/lma-use-cases/lma-e2e-create-log-metric#lma-uc-create-connections-refused-metric)

In this example, you need to monitor an attribute of your logs, and you need to keep an eye on the error levels reported in your logs from your K8s cluster.

- [Create log attribute metric](https://docs.dynatrace.com/docs/analyze-explore-automate/logs/lma-use-cases/lma-e2e-create-log-metric#lma-uc-create-log-attribute-metric)

#### Example 5: Create a log alert

In this example, you need to set an alert based on the occurrence of log events. See how you can extract data from logs, create a processing rule, build an alert by forming a log event, and check if your alert captures logs that meet predefined criteria.

- [Set up alerts based on events extracted from logs](https://docs.dynatrace.com/docs/analyze-explore-automate/logs/lma-use-cases/lma-alert-log-based-events)

#### Create anomaly detection metric

In this use case, you need to automate anomaly detection. See how you can extract data from logs, create a processing rule, create a metric, and create an alert that generates a notification if an anomaly occurs.

- [Set up custom alerts based on metrics extracted from logs](https://docs.dynatrace.com/docs/analyze-explore-automate/logs/lma-use-cases/lma-alert-log-based-metrics)

## Metrics and timeseries

*Source: https://docs.dynatrace.com/docs/analyze-explore-automate/metrics/dql-examples*

Metrics on Grail enable you to pinpoint and retrieve any metric data with the help of [Dynatrace Query Language](https://docs.dynatrace.com/docs/platform/grail/dynatrace-query-language). After reviewing the `fundamentals of DQL queries` and the `timeseries command`, use the examples on this page to start getting answers from your metrics.

#### Example 1: Average CPU usage across all hosts

In this example, you'll query the average CPU usage across all monitored hosts in your environment.

OneAgent collects CPU measurements from its host machine. These metrics are accessible through metric keys beginning with `dt.host.cpu`.

Observing the aggregate CPU usage across all hosts can help you visually confirm how your infrastructure responds to and recovers from usage spikes or slow, imperceptible growth trends over time.

```dql
timeseries usage=avg(dt.host.cpu.usage)
```

#### Example 2: Average CPU usage by host, limit to top 3 hosts

In this example, you get every monitored host's average CPU usage and focus on the three hosts with the highest usage.

OneAgent collects CPU measurements from its host machine. These metrics are accessible through metric keys beginning with `dt.host.cpu`.

Charting individual hosts' CPU usage helps to visualize normal and outlier usage. By focusing on the three hosts with highest CPU usage, you can begin investigating under-provisioned applications. Likewise, focusing on hosts with the lowest CPU usage may reveal over-provisioning and lead to cost-saving opportunities.

1. Query the data.

```dql
timeseries usage = avg(dt.host.cpu.usage), usage_summary = avg(dt.host.cpu.usage, scalar: true), by: {dt.smartscape.host}
| fieldsAdd host_name = getNodeName(dt.smartscape.host)
| sort usage_summary desc
| limit 3
```

2. Simplify results.

Tables are easier to scan than line charts when comparing values across hosts. To simplify your results, query only the columns you need—`dt.smartscape.host` and `usage`. This example is similar to the previous one, but drops the time series and keeps only the columns you need.

```dql
timeseries usage = avg(dt.host.cpu.usage, scalar: true), by: {dt.smartscape.host}
| fieldsAdd host_name = getNodeName(dt.smartscape.host)
| sort usage desc
| limit 3
| fields dt.smartscape.host, host_name, usage
```

#### Example 3: Average CPU usage based on host tags

In this example, you'll use an `in` condition to query hosts based on their tags.

By using the `in` operator with `smartscapeNodes`, you can filter on `tags` and other host attributes.

```dql
timeseries usage=avg(dt.host.cpu.usage), filter:dt.smartscape.host in [smartscapeNodes "HOST"|filter tags ~ "BF"|fields id]
```

#### Example 4: Number of hosts sending CPU usage data

In this example, you'll learn how to chain `timeseries` with `summarize`. You'll first query hosts sending CPU usage data, and then count the number of hosts in the result.

Other DQL commands can also be chained with `timeseries` as demonstrated in previous examples, but unlike those examples, `summarize` further aggregates the dataset returned by `timeseries`. You'll find this two-step aggregation helpful as your questions become more complex and nuanced.

```dql
timeseries usage = avg(dt.host.cpu.usage), by: {dt.smartscape.host}
| summarize count()
```

#### Example 5: Top hosts by bytes read with corresponding bytes written

In this example, you'll enrich a single result with context from another metric.

Even when focused on disk read operations, the corresponding disk writes can provide helpful context.

```dql
timeseries by:{dt.smartscape.host}, {
      bytes_read = sum(dt.host.disk.bytes_read, scalar: true),
      bytes_written = sum(dt.host.disk.bytes_written, scalar: true)
    }
| sort bytes_read desc
| limit 3
| fields
    dt.smartscape.host,
    host_name = getNodeName(dt.smartscape.host),
    bytes_read,
    bytes_written
```

#### Example 6: Available CPU by Kubernetes Node

In this example, you'll calculate the available CPU on all nodes of your hypothetical "openfeature" cluster.

To return a timeseries instead of a single value, we use the `[]` operator to take the difference of individual timeseries values. The result is another timeseries that you can visualize with a line chart.

The available CPU is integral for efficient resource utilization and avoiding resource contention. A timeseries visualized with a line chart is one way to show how the available CPU changes over time.

```dql
timeseries {
      cpu_allocatable = min(dt.kubernetes.node.cpu_allocatable),
      requests_cpu = max(dt.kubernetes.container.requests_cpu)
    },
    by:{dt.smartscape.k8s_cluster, dt.smartscape.k8s_node}
| fieldsAdd
    k8s_cluster_name = getNodeName(dt.smartscape.k8s_cluster),
    k8s_node_name = getNodeName(dt.smartscape.k8s_node)
| fieldsAdd result = cpu_allocatable[] - requests_cpu[]
| fieldsRemove cpu_allocatable, requests_cpu
```

#### Example 7: Average host CPU usage by host size

In this example, you'll learn how to use a `getNodeField` function to analyze host CPU usage by host size.

OneAgent collects local context from its host: information such as how many CPUs are installed and how much memory it has. You can add this information to your query with the `getNodeField` function.

Host-level information can sometimes be too fine-grained and difficult to interpret. In these situations, a well-chosen smartscape attribute can help you explore and analyze how individual hosts contribute to broader trends.

```dql
timeseries usage = avg(dt.host.cpu.usage, scalar: true), by:{dt.smartscape.host}
| fieldsAdd cores = getNodeField(dt.smartscape.host, "cores")
| summarize by:{cores}, avg(usage), count_hosts = count()
```

#### Example 8: Query multiple CPU usage metrics with a single query

In this example, you'll learn how to use the `append` command to return multiple CPU metrics with a single query.

Combining queries into one command can be useful for comparing measurements from different contexts, as they will be charted together.

As you query many metrics from a single host and perform no arithmetic, the `append` command here is preferred to querying multiple metrics with a single `timeseries` command. The `append` command is a comparatively more flexible option, as it doesn't require equivalent `by` or `filter` arguments, for example. Additionally, chaining `append` is more efficient from a DQL perspective.

```dql
timeseries idle = avg(dt.host.cpu.idle),
    by:{dt.smartscape.host},
    filter:{dt.smartscape.host == toSmartscapeId("HOST-EFAB6D2FE7274823")}
| append [
      timeseries system = avg(dt.host.cpu.system),
          by:{dt.smartscape.host},
          filter:{dt.smartscape.host == toSmartscapeId("HOST-EFAB6D2FE7274823")}
    ]
| append [
      timeseries user = avg(dt.host.cpu.user),
          by:{dt.smartscape.host},
          filter:{dt.smartscape.host == toSmartscapeId("HOST-EFAB6D2FE7274823")}
    ]
```

#### Example 9: Connection failure rate by host

In this example, you'll apply what you've learned from previous examples to calculate the failure rate and find hosts running processes with many failed connections.

This example uses the `default` parameter to control for the case where there are no failures. It inserts a `0` value anywhere data is missing.

Failure rate calculations are common and critical for monitoring service-level objectives. Spotting persistent or recurring high failure rates in testing environments could indicate a deployment problem before the application reaches production.

```dql
timeseries {
      new = sum(dt.process.network.sessions.new),
      reset = sum(dt.process.network.sessions.reset, default: 0),
      timeout = sum(dt.process.network.sessions.timeout, default: 0)
    },
    by:{dt.smartscape.host}
| fieldsAdd result = 100 * (reset[] + timeout[]) / new[]
| filter arrayAvg(result) > 0
| sort arrayAvg(result) desc
```

#### Example 10: Monitoring host availability

In this example you will monitor the availability of hosts and count those that are currently up.

You can use the timeseries command with the `nonempty` parameter to calculate host availability. This parameter ensures that you get a result even when no data match the filter–such as when no hosts are up. This provides a more accurate representation of host availability.

```dql
timeseries availability = sum(dt.host.availability, default:0),
    nonempty:true,
    filter:{availability.state == "up"}
```

#### Example 11: Readiness probe

In this example you'll query [log metrics](https://docs.dynatrace.com/docs/analyze-explore-automate/logs/lma-log-processing/lma-log-metrics) to count successful and failed readiness probes by host.

You can use the `union` parameter to capture all hosts, including those with no failures or no successes.

```dql
timeseries
    failure_count = sum(log.readiness_probe.failure_count, default: 0),
    success_count = sum(log.readiness_probe.success_count, default: 0),
    by:{dt.smartscape.host},
    union: true
```

The `union:true` argument captures all hosts, even if they had no failures or no successes.

#### Example 12: Failure rate

In this example, you will query the per-second failure rate for a specific endpoint ("/api/accounts"). By using the `rate` parameter, you can normalize the timeseries data to a specific duration.

Monitoring request failure rates is crucial for understanding application performance, identifying bottlenecks, and ensuring optimal user experience.

Dynatrace shows the per-minute request count by default, as Dynatrace service metrics collect one-minute granularity request data.

```dql
timeseries sum(dt.service.request.failure_count, rate:1s),
    filter:{startsWith(endpoint.name, "/api/accounts")}
```

#### Example 13: Capacity planning

In this example, you will query current host-disk availability and use the `shift` parameter to compare it to usage 7 days ago.

Monitoring host-disk availability helps with capacity planning. If today's disk space usage is consistently higher than 7 days ago, it may signal the need for additional storage resources. Conversely, a decrease in usage might allow for resource optimization.

```dql
timeseries avail = avg(dt.host.disk.avail), by:{dt.smartscape.host}, from:-24h
| append [
    timeseries avail.yesterday = avg(dt.host.disk.avail), by:{dt.smartscape.host}, shift:-168h
  ]
| filter startsWith(getNodeName(dt.smartscape.host), "prod-")
```

#### Example 14: Verify host availability and redundance

In this example you'll use the `count` aggregation to track the number of hosts monitored in each AZ of AWS region us-east-1.

Applications frequently deploy hosts across multiple availability zones (AZs) to ensure high availability. Counting hosts in each AZ helps verify that the distribution is balanced and, should one AZ experience network disruptions or other issues, the workload can fail over to another AZ.

```dql
timeseries num_hosts = count(dt.host.cpu.usage),
    by:{aws.availability_zone},
    filter:{startsWith(aws.availability_zone, "us-east-1")}
```

#### Example 15: Performance optimization

In this example you'll use the `percentile` aggregation to track the 90th percentile response time of the contrived /api/accounts endpoint.

Tracking the service response time [percentiles﻿](https://www.dynatrace.com/news/blog/why-averages-suck-and-percentiles-are-great/) helps identify bottlenecks and areas for improvement. If a specific transaction consistently exceeds this threshold, you can decide if it warrants investigation and additional optimization.

```dql
timeseries p90 = percentile(dt.service.request.response_time, 90),
    filter:{startsWith(endpoint.name, "/api/accounts")}
```

#### Example 16: Right-sizing deployments

In this example you'll use the `if` function to label underused host-disk pairs.

Identifying overprovisioned deployments helps reduce operating costs. By removing overprovisioned infrastructure, you can determine the right size deployment for your application.

```dql
timeseries avail = avg(dt.host.disk.avail, scalar: true),
    by:{dt.smartscape.disk, dt.smartscape.host},
    filter:{startsWith(getNodeName(dt.smartscape.host), "my-app-")}
| fieldsAdd disk_usage = if(avail > 450000000000, "underused", else: "optimal")
| limit 3
```

#### Example 17: Split CPU usage by kubernetes annotations

In this example you'll split CPU usage by kubernetes annotation.

You can use kubernetes annotation `app.kubernetes.io/component` to evaluate the performance of your application components. Annotations are cloud application attributes and aren't typically ingested with a metric. You should split by the cloud application and look up the relevant annotation.

Many `summarize` command functions accept iterative expressions like `cpu_usage[]` to preserve the timeseries.

```dql
timeseries cpu_usage = sum(dt.kubernetes.container.cpu_usage, rollup: max),by:{dt.smartscape.k8s_deployment}
| fieldsAdd annotations = getNodeField(dt.smartscape.k8s_deployment, "k8s.annotations")
| fieldsAdd component = annotations[`app.kubernetes.io/component`]
| summarize cpu_usage = sum(cpu_usage[]), by:{timeframe, interval, component}
```

## Davis problems and events

*Source: https://docs.dynatrace.com/docs/dynatrace-intelligence/use-cases/dynatrace-intelligence-dql-examples*

These examples illustrate how to build powerful and flexible health dashboards by using DQL to slice and dice all Dynatrace Intelligence reported problems and events.

Davis problems represent results that originate from the Dynatrace Intelligence root-cause analysis runs. In Grail, Davis problems and their updates are stored as Grail events.

- `Problem example 1`

Count the total number of problems in the last 24 hours.

- `Problem example 2`

Count the current number of active problems.

- `Problem example 3`

Chart the number of problems in the last 7 days to identify a trend within your environment stability.

- `Problem example 4`

Identify the top 10 problem-affected entities within your environment.

- `Problem example 5`

Join entity attributes with detected problems and apply a name filter.

- `Problem example 6`

Load the last state of a given problem.

- `Problem example 7`

Load all active problems and exclude all those that are marked as duplicates.

- `Problem example 8`

Calculate the mean time to resolve for problems over time.

- `Problem example 9`

Show a chart of the concurrently open problems over time.
Davis events represent raw events that originate from various custom alerts within Dynatrace or within the OneAgent. Examples here are OneAgent-detected CPU saturation events or high garbage collection time events.

- `Davis event example 1`

Chart the number of process restart events in the last 7 days.

### Count the total number of problems in the last 24 hours

- Fetches table `dt.davis.problems`.
- Uses the summarize DQL command to get the total number of distinct problems.
- The `event.id` holds the unique problem ID, which is stable across all refreshes and updates that Dynatrace Intelligence reports for the same problem.

```dql
fetch dt.davis.problems, from:now()-24h, to:now()
| summarize {problemCount = countDistinct(event.id)}
```

**Query result**

| problemCount |
| --- |
| 415 |

### Count the current number of distinct active problems

- Fetches table `dt.davis.problems`.
- Groups the result by the unique `event.id` field, which contains the problem ID.
- Filters out all problems that are no longer in state `ACTIVE`. To do this, the DQL command `takeLast` of the field `event.status` receives the last state.

```dql
fetch dt.davis.problems
| filter event.status == "ACTIVE"
| summarize {activeProblems = countDistinct(event.id)}
```

**Query result**

| activeProblems |
| --- |
| 15 |

### Chart the number of problems from the last 7 days

- Fetches table `dt.davis.problems`.
- Shows the number of problems that occurred during the day over the span of 7 days.
- Counts in a resolution of 6-hour bins.
- Allows to identify stability trends within your environment

```dql
fetch dt.davis.problems, from:now()-7d
| makeTimeseries count(default:0)
```

**Query result**

| timeframe | interval | count |
| --- | --- | --- |
| start: 20/11/2024, 12:00 end: 27/11/2024, 13:00 | 60 min | 0.00, 55.00, 143.00, 703.00, 504.00, 120.00, 117.00, 692.00, 534.00 |

### Identify the top 3 problem-affected entities within your environment

- Fetches table `dt.davis.problems`.
- Expands the arrays field containing all affected entity IDs into individual fields.
- Counts all unique problems grouped by the affected entity IDs.
- Sorts by that problem count.
- Returns the top 3 entity IDs.

```dql
fetch dt.davis.problems
| expand affected_entity_ids
| summarize count = countDistinct(display_id), by:{affected_entity_ids}
| sort count, direction:"descending"
| limit 3
```

**Query result**

| affected_entity_ids | count |
| --- | --- |
| HOST-A9449CACDE12B2BF | 10 |
| SERVICE-5624DD59D74FF453 | 5 |
| PROCESS_GROUP_INSTANCE-3184C659684130C7 | 3 |

### Fetch all problems for a host with the name "myhost"

This example joins entity attributes in order to filter all problems with a given host name.

- Fetches table `dt.davis.problems`.
- Expands the arrays field containing all affected entity IDs into individual fields.
- Does a topology and entity lookup on the `affected_entity_ids` field.
- Enriches the resulting records with two entity fields that are prefixed with `host.`: `host.id` and `host.name`.
- Applies a filter for the host name `myhost`.

```dql
fetch dt.davis.problems
| expand affected_entity_ids
| fieldsAdd host.name = entityName(affected_entity_ids, type: "dt.entity.host")
| filter host.name == "myhost"
```

**Query result**

| timestamp | affected_entity_ids | host.id | host.name | display_id |
| --- | --- | --- | --- | --- |
| 5/31/2023, 1:31:39 PM | HOST-27D70086952122CF | HOST-27D70086952122CF | myhost | P-23054243 |

### Load the last state of a given problem

This example shows you how to filter problems by a unique ID.

- Fetches table `dt.davis.problems`.
- Filters by the unique display identifier of the problem.
- Allows to find problems connected to a particular ID.

```dql
fetch dt.davis.problems
| filter display_id == "P-24051200"
```

**Query result**

| timestamp | affected_entity_ids | host.id | host.name | display_id |
| --- | --- | --- | --- | --- |
| 5/31/2023, 1:31:39 PM | HOST-27D70086952122CF | HOST-27D70086952122CF | myhost | P-23053506 |

### Load all active problems and exclude all those that are marked as duplicates

This example shows you how to fetch all active problems that weren't marked as duplicates.

Since the duplicate flag appears during the lifecycle of a problem, the update events need to be sorted by timestamp. Then, the events need to be summarized by taking the last state of the duplicate and status fields. It's possible to correctly apply the filter only after you sort the events by the timestamp.

- Fetches table `dt.davis.problems`.
- Filters out problems that are marked as duplicates.
- Filters out problems that were closed already.

```dql
fetch dt.davis.problems
| filter event.status == "ACTIVE" and not dt.davis.is_duplicate == "true"
```

**Query result**

| display_id | status | id | duplicate |
| --- | --- | --- | --- |
| P-230910385 | ACTIVE | P-230910385 | false |

### Calculate the mean time of resolving problems over time

This example shows you how to calculate the mean time that was needed to resolve all the reported problems by summarizing the delta between start and end of each problem over time.

- Fetches table `dt.davis.problems`.
- Flattens the problem fields into the record.
- Filters out all frequent and duplicate problems.
- Returns all closed problems.
- Converts the values into a time series of averages over time.

```dql
fetch dt.davis.problems, from:now()-7d
| filter event.status == "CLOSED"
| filter dt.davis.is_frequent_event == false and dt.davis.is_duplicate == false and maintenance.is_under_maintenance == false
| makeTimeseries `AVG Problem duration in hours` = avg(toLong(resolved_problem_duration)/3600000000000.0), time:event.end
```

### Show a chart of the concurrently open problems over time

This example shows how to create a chart displaying the number of concurrently open problems over time. The resolution gaps are filled with the `spread` command.

- Fetches table `dt.davis.problems`.
- Creates a time series of the problem count.
- Fills the gaps between start and end timestamps of a problem with the correct count by using the `spread` command.

```dql
fetch dt.davis.problems
| makeTimeseries count = count(), spread: timeframe(from: event.start, to: coalesce(event.end, now()))
```

### Chart the number of CPU saturation and high-memory events in the last 7 days

- Fetches table `dt.davis.events` for the last 7 days.
- Counts in a resolution of 60-minute bins.

```dql
fetch dt.davis.events, from:now()-7d, to:now()
| filter event.kind == "DAVIS_EVENT"
| filter event.type == "OSI_HIGH_CPU" or event.type == "OSI_HIGH_MEMORY"
| makeTimeseries count = count(default: 0)
```

**Query result**

| 60min interval | count |
| --- | --- |
| 5/25/2023, 3:00 PM | 146 |
| 5/25/2023, 4:00 PM | 312 |
| 5/25/2023, 5:00 PM | 201 |

## Business events

*Source: https://docs.dynatrace.com/docs/observe/business-observability/bo-analysis*

Once stored in Grail, you can query your business event data interactively and analyze it using [DQL](https://docs.dynatrace.com/docs/platform/grail/dynatrace-query-language). DQL is the starting point for analysis, whether you use [Notebooks](https://docs.dynatrace.com/docs/analyze-explore-automate/dashboards-and-notebooks/notebooks), [Dashboards](https://docs.dynatrace.com/docs/analyze-explore-automate/dashboards-and-notebooks/dashboards-new), or the DQL Query API (latest Dynatrace). You can use query results interactively or pin them to a dashboard as charts, tiles, or tables.

### Query and analyze your data

1. Select **Notebooks** Notebooks or **Dashboards** Dashboards.
2. Build and run your query.

You can use your queries to create metrics and charts for dashboards. You can also run queries via API to use the data externally.

### Metric examples in Notebooks

Using DQL, you can create metrics on an ongoing basis from any numeric data collected as business events. There are multiple options for charting results in Notebooks Notebooks, with suggestions that are optimized to your metric data.

#### Average trading dollar volume: Single value

This example calculates the average total trading dollar volume generated by EasyTrade in the last 24 hours.

- Assets bought through EasyTrade are captured by the `com.easytrade.quick-buy` and `com.easytrade.long-buy` event types.
- The total trading dollar volume is calculated as the number of assets bought multiplied by the asset price.

The metric below yields a single numerical value, displayed as a **Record list** in Notebooks.

```dql
fetch bizevents, from:now()-24h, to:now()
| filter event.type == "com.easytrade.quick-buy" or event.type == "com.easytrade.long-buy"
| summarize dollar_volume = avg(amount*price)
```

#### Total trading dollar volume in time intervals: Line chart

You can create interval-based metrics. This example queries the total trading dollar volume in the last 24 hours in intervals of five minutes. This example uses the DQL `makeTimeseries command` to build a time series from a measure (the sum of dollar volume), which you can then use to leverage the power of charting in Notebooks or Dashboards.

- Assets sold through EasyTrade are captured by the `com.easytrade.nginx.quick-sell` event type.
- Trading dollar volume is calculated as the number of assets sold multiplied by their price.
- This query returns a value representing the dollar volume in intervals of five minutes.

```dql
fetch bizevents, from:now()-24h, to:now()
| filter event.type == "com.easytrade.nginx.quick-sell"
| makeTimeseries dollar_volume= sum (amount*price), interval: 5m
```

The image below shows a **Line chart** for query results in Notebooks.

#### Average asset price

This example fetches the average asset price for both buy and sell orders through EasyTrade.

- Assets can be bought and sold through EasyTrade, captured, for example, by the `com.easytrade.quick-buy` and `com.easytrade.nginx.quick-sell` event types.
- Without filtering by `event.type`, this query returns the average asset price for both buy and sell orders.

```dql
fetch bizevents
| filter event.provider == "www.easytrade.com"
| filter isNotNull(price)
| summarize average_price_assets = avg(price)
```

This query is best displayed as a **Single value** (shown below) or a **Record list**.

#### Daily deposit value in the last 30 days

Find out how much money was transferred to EasyTrade accounts per day, within the last 30 days.

- Money transferred to EasyTrade is captured by the `com.easytrade.deposit` event type.
- The query logic involves:

	- Summarizing the amount of each event to provide the total amount of money transferred to EasyTrade.
	- Splitting this amount into days.

```dql
fetch bizevents, from: now()-30d, to: now()-1d
| filter event.type == "com.easytrade.deposit"
| makeTimeseries moneyTransfered= sum(amount), interval: 1d
```

The images below show the results as an expanded **Record list** and a **Line chart**.

#### Distribution of trades by buckets of 2000 shares

This query shows how many shares were traded in EasyTrade over the last 24 hours.

- This query shows the distribution of trades (or trade counts) by buckets of 2000 affected shares, so we can see how many trades affect 0–2000 shares, 2001–4000 shares, and so on.
- The **Categorical chart** is the best choice for displaying this data in columns showing the number of trades for each bucket.

```dql
fetch bizevents, from:now()-1d, to:now()
| filter event.provider == "www.easytrade.com"
| filter event.type == "com.easytrade.nginx.long-sell" OR event.type == "com.easytrade.nginx.long-buy"
| summarize numberOfTrades = count(), by:{sharesAffected=bin(amount, 2000)}
| fields sharesAffected = concat(toString(toLong(sharesAffected)+1), " - ", toString(toLong(sharesAffected +2000))), numberOfTrades
| limit 10
```

#### Time elapsed between events

You need to know how long it takes for a customer to trade, that is, for how much time a customer's money is in the platform before being transferred outside. To achieve this, you need to find out the time elapsed between related events, namely, the first deposit of money in EasyTrade and the first withdrawal of assets.

```dql
fetch bizevents, from:now()-30d, to:now()
| filter event.provider == "www.easytrade.com"
| sort timestamp, direction:"descending"
| filter event.type == "com.easytrade.deposit" OR event.type == "com.easytrade.withdraw"
| fieldsAdd deposit_ts = if(event.type == "com.easytrade.deposit", timestamp)
| fieldsAdd withdraw_ts = if(event.type == "com.easytrade.withdraw", timestamp)
| summarize {first_deposit_ts = takeFirst(deposit_ts), first_withdraw_ts = takeFirst(withdraw_ts)}, by:{`accountId`}
| fieldsAdd timeDepositToDeposit= (first_withdraw_ts - first_deposit_ts) /(1000000000.0)
| filter timeDepositToDeposit > duration(0,unit:"ns")
| fields `accountId`, `Seconds From Deposit To Deposit`= timeDepositToDeposit
```

The image below shows query results displayed as a **Table** in Notebooks.

##### Query steps explained

- **Line 1**

```dql
fetch bizevents, from:now()-30d, to:now()
```

Fetches the business events table. In addition, the optional `from:` parameter specifies the query start timestamp.

- **Line 2**

```dql
| filter event.provider == "www.easytrade.com"
```

The `filter` command provides the business event records based on the defined [event provider](https://docs.dynatrace.com/docs/observe/business-observability/bo-events-capturing/bo-events-capturing-oneagent#definition).

- **Line 3**

```dql
| sort timestamp, direction:"descending"
```

To get the most recent events first, you can sort the results by the most recent timestamp.

- **Line 4**

```dql
| filter event.type == "com.easytrade.deposit" OR event.type == "com.easytrade.withdraw"
```

A new filter combines two different types of events: the deposit of money in EasyTrade and the withdrawal of money from the trading platform.

- **Line 5**

```dql
| fieldsAdd deposit_ts = if(event.type == "com.easytrade.deposit", timestamp)
```

The [`fieldsAdd` command](https://docs.dynatrace.com/docs/platform/grail/dynatrace-query-language/commands#fields-add) creates a new field: a timestamp. This is the deposit timestamp.

- **Line 6**

```dql
| fieldsAdd withdraw_ts = if(event.type == "com.easytrade.withdraw", timestamp)
```

The [`fieldsAdd` command](https://docs.dynatrace.com/docs/platform/grail/dynatrace-query-language/commands#fields-add) creates a new field: a timestamp. This is the withdrawal timestamp.

- **Line 7**

```dql
| summarize {first_deposit_ts = takeFirst(deposit_ts), first_withdraw_ts = takeFirst(withdraw_ts)}, by:{`accountId`}
```

The `summarize` command groups by account:

	- The first timestamp for a deposit event.
	- The first timestamp for a withdrawal event.
- **Line 8**

```dql
| fieldsAdd timeDepositToDeposit= (first_withdraw_ts - first_deposit_ts) /(1000000000.0)
```

Creates a new field to calculate the difference between two timestamps in order to calculate the time elapsed between the first deposit and first withdrawal actions per account (in seconds).

- **Line 9**

```dql
| filter timeDepositToDeposit > duration(0,unit:"ns")
```

This filter command removes all 0 and negative values, so any withdrawal of money that took place before the deposit of money is removed from the results.

- **Line 10**

```dql
| fields `accountId`, `Seconds From Deposit To Deposit`= timeDepositToDeposit
```

The `fields` command restricts the output to the account ID and the time elapsed between the first deposit and the first withdrawal.

#### Business events during office hours

To get business events (credit card transactions in this example) occurring only during business hours, choose the business hours to monitor and then remove the non-working days (for example, Saturdays and Sundays) and non-working hours (for example, 5 PM to 6 AM). crediut card transactions

Be conscious of the time zone: if you're based in the UK and analyze events during office hours in a Singapore-based company, timestamps need to be adjusted.

```dql
fetch bizevents
| filter event.provider == "www.easytrade.com"
| filter isNotNull(`cardType`)
| fieldsAdd hour = getHour(timestamp), day_of_week = getDayOfWeek(timestamp)
| filterOut day_of_week == "Sat" or day_of_week == "Sun" // Remove weekend days
| filterOut hour <= 6 or hour >= 17 // Remove hours not between 6 AM and 5 PM
| fields `Account ID`, event.type, amount, cardType, event.kind
```

The image below shows query results displayed as a **Record list**.

#### The top five accounts with the greatest decrease in account value

To find the top five accounts with the greatest decrease in the account value in the last 24 hours, this query compares total deposits to total withdrawals.

```dql
fetch bizevents, from:now()-1d, to:now()
| filter event.provider == "www.easytrade.com"
| filter event.type == "com.easytrade.withdraw" or event.type == "com.easytrade.deposit"
| fieldsAdd amount_withdrawal = if(event.type=="com.easytrade.withdraw", amount, else:0)
| fieldsAdd amount_deposit = if(event.type=="com.easytrade.deposit", amount, else:0)
| summarize {total_withdrawals = sum(amount_withdrawal), total_deposits = sum(amount_deposit)}, by:{accountId}
| fieldsAdd balance_change = total_deposits - total_withdrawals
| sort balance_change, direction:"ascending"
| filter balance_change < 0
| fields accountId, balance_change
| sort balance_change, direction:"ascending"
| limit 5
```

The image below shows query results displayed as a **Record list**.

#### Missing transactions

A retail company commits to same-day shipping, accepting orders from 8:00 AM to 5:00 PM. They track orders placed, payments confirmed, and orders closed. Shipping is complete by 9:00 PM. each day, at which point the number of events recorded for each event type should be the same; any discrepancies are flagged as an anomaly to be investigated. They run this query at 9:00 PM each day.

- Important event types for this query are `com.acme.order_confirmed`, `com.acme.payment_confirmed`, and `com.acme.close_order`.
- The query generates a series of counts from the three event types.
- The query creates a new field with a condition that should normally be `fulfilled`. Specifically, the condition is fulfilled when the counts for all three event types are identical.

```dql
`fetch bizevents, from:now()-24h, to:now()
| filter event.provider == "www.acme.com"
| summarize {A_place_order = countIf(event.type=="com.acme.order_confirmed"), B_payment_confirmed = countIf(event.type=="com.acme.payment_confirmed"), C_order_confirmed = countIf(event.type=="com.acme.close_order")},by:{order_id}
| fieldsAdd fulfilled = (A_place_order == B_payment_confirmed and A_place_order == C_order_confirmed)
| filter A_place_order==1
```

Results displayed as a **Table** show which order IDs are not fulfilled (`false`) on the dame day.

### Dashboards

You can also use Dashboards Dashboards to easily implement all the [metric examples in Notebooks](https://docs.dynatrace.com#notebooks) described above. The image below shows a dashboard containing tiles for some of the DQL queries explained above and some other queries that are simple modifications or variations of the examples above.

Select any tile and then select [**Open with** Open with](https://docs.dynatrace.com/docs/analyze-explore-automate/dashboards-and-notebooks/dashboards-new#dashboards-open-with) to reuse content from Dashboards in another app, such as Notebooks.

## Security data

*Source: https://docs.dynatrace.com/docs/secure/threat-observability/dql-examples*

The examples below illustrate how to slice and dice `security data` and build powerful and flexible security reports with [Dynatrace Query Language (DQL)](https://docs.dynatrace.com/docs/platform/grail/dynatrace-query-language).

### Query Dynatrace events

#### Total number of open vulnerabilities

Get the total number of open, non-muted vulnerabilities in your environment.

**Query example**:

```dql
fetch security.events
| filter dt.system.bucket=="default_securityevents_builtin"
     AND event.provider=="Dynatrace"
     AND event.type=="VULNERABILITY_STATE_REPORT_EVENT"
     AND event.level=="ENTITY"
// filter for the latest snapshot per entity
| dedup {vulnerability.display_id, affected_entity.id}, sort:{timestamp desc}
// filter for open non-muted vulnerabilities
| filter vulnerability.resolution.status=="OPEN"
     AND vulnerability.mute.status!="MUTED"
// count unique vulnerabilities
| summarize {`Open vulnerabilities`=countDistinctExact(vulnerability.display_id)}
```

**Query result**:

#### Total number of critical open vulnerabilities

Get the total number of critical open, non-muted vulnerabilities in your environment.

**Query example**:

```dql
fetch security.events
| filter dt.system.bucket=="default_securityevents_builtin"
     AND event.provider=="Dynatrace"
     AND event.type=="VULNERABILITY_STATE_REPORT_EVENT"
     AND event.level=="ENTITY"
// filter for the latest snapshot per entity
| dedup {vulnerability.display_id, affected_entity.id}, sort:{timestamp desc}
// filter for critical open non-muted vulnerabilities
| filter vulnerability.resolution.status=="OPEN"
     AND vulnerability.mute.status!="MUTED"
     AND vulnerability.risk.level=="CRITICAL"
// count unique vulnerabilities
| summarize {`Critical open vulnerabilities`=countDistinctExact(vulnerability.display_id)}
```

**Query result**:

#### Total number of open vulnerabilities in a management zone

Get the total number of open, non-muted vulnerabilities in a specific management zone (in this example, `AppSec: UNGUARD`).

**Query example**:

```dql
fetch security.events
| filter dt.system.bucket=="default_securityevents_builtin"
     AND event.provider=="Dynatrace"
     AND event.type=="VULNERABILITY_STATE_REPORT_EVENT"
     AND event.level=="ENTITY"
// filter for the latest snapshot per entity
| dedup {vulnerability.display_id, affected_entity.id}, sort:{timestamp desc}
// filter for open non-muted vulnerabilities in a specific management zone
| filter vulnerability.resolution.status == "OPEN"
     AND vulnerability.mute.status != "MUTED"
     AND in("AppSec: Unguard", affected_entity.management_zones.names)
// count unique vulnerabilities
| summarize {`Open vulnerabilities (unguard)`=countDistinctExact(vulnerability.display_id)}
```

**Query result**:

#### Total number of open vulnerabilities with internet exposure

Get the total number of open, non-muted vulnerabilities with public internet exposure in your environment.

**Query example**:

```dql
fetch security.events
| filter dt.system.bucket=="default_securityevents_builtin"
     AND event.provider=="Dynatrace"
     AND event.type=="VULNERABILITY_STATE_REPORT_EVENT"
     AND event.level=="ENTITY"
// filter for the latest snapshot per entity
| dedup {vulnerability.display_id, affected_entity.id}, sort:{timestamp desc}
// filter for open non-muted vulnerabilities with public internet exposure
| filter vulnerability.resolution.status == "OPEN"
     AND vulnerability.mute.status != "MUTED"
     AND vulnerability.davis_assessment.exposure_status=="PUBLIC_NETWORK"
// count unique vulnerabilities
| summarize {`With internet exposure`=countDistinctExact(vulnerability.display_id)}
```

**Query result**:

#### Total number of affected entities

Get the total number of affected entities in your environment.

**Query example**:

```dql
fetch security.events
| filter dt.system.bucket=="default_securityevents_builtin"
     AND event.provider=="Dynatrace"
     AND event.type=="VULNERABILITY_STATE_REPORT_EVENT"
     AND event.level=="ENTITY"
// filter for the latest snapshot per entity
| dedup {vulnerability.display_id, affected_entity.id}, sort:{timestamp desc}
// filter for open non-muted vulnerabilities
| filter vulnerability.resolution.status == "OPEN"
     AND vulnerability.mute.status != "MUTED"
// count unique entities
| summarize {`Affected entities`=countDistinctExact(affected_entity.id)}
```

**Query result**:

#### Total number of affected process groups

Get the total number of affected process groups in your environment.

**Query example**:

```dql
fetch security.events
| filter dt.system.bucket=="default_securityevents_builtin"
     AND event.provider=="Dynatrace"
     AND event.type=="VULNERABILITY_STATE_REPORT_EVENT"
     AND event.level=="ENTITY"
// filter for the latest snapshot per entity
| dedup {vulnerability.display_id, affected_entity.id}, sort:{timestamp desc}
// filter for open non-muted vulnerabilities detected in running processes
| filter vulnerability.resolution.status == "OPEN"
     AND vulnerability.mute.status != "MUTED"
     AND affected_entity.type=="PROCESS_GROUP"
// count unique entities
| summarize {`Affected process groups`=countDistinctExact(affected_entity.id)}
```

**Query result**:

#### Total number of affected entities over time

Get the total number of affected, non-muted entities over time (in three-hour buckets).

**Query example**:

```dql
fetch security.events
| filter dt.system.bucket=="default_securityevents_builtin"
     AND event.provider=="Dynatrace"
     AND event.type=="VULNERABILITY_STATE_REPORT_EVENT"
     AND event.level=="ENTITY"
     // filter for open non-muted vulnerabilities
     AND vulnerability.resolution.status == "OPEN"
     AND vulnerability.mute.status != "MUTED"
// count unique entities for each timestamp bucket of 3h
| sort timestamp desc
| summarize {entities=countDistinctExact(affected_entity.id)}, by: {timestamp=bin(timestamp, 3h)}
```

**Query result**:

#### Total number of hosts related to vulnerabilities

Get the total number of hosts that are indirectly affected by open vulnerabilities in your environment.

**Query example**:

```dql
fetch security.events
| filter dt.system.bucket=="default_securityevents_builtin"
     AND event.provider=="Dynatrace"
     AND event.type=="VULNERABILITY_STATE_REPORT_EVENT"
     AND event.level=="ENTITY"
// filter for the latest snapshot per entity
| dedup {vulnerability.display_id, affected_entity.id}, sort:{timestamp desc}
// filter for open non-muted vulnerabilities
|filter vulnerability.resolution.status == "OPEN"
     AND vulnerability.mute.status != "MUTED"
// count hosts
| summarize {`Related hosts`=arraySize(collectDistinct(related_entities.hosts.ids, expand:true))}
```

**Query result**:

#### Open vulnerabilities by risk level

Get a count of open vulnerabilities split by risk levels.

**Query example**:

```dql
fetch security.events
| filter dt.system.bucket=="default_securityevents_builtin"
     AND event.provider=="Dynatrace"
     AND event.type=="VULNERABILITY_STATE_REPORT_EVENT"
     AND event.level=="ENTITY"
// filter for the latest snapshot per entity
| dedup {vulnerability.display_id, affected_entity.id}, sort:{timestamp desc}
// filter for open non-muted vulnerabilities
| filter vulnerability.resolution.status == "OPEN"
     AND vulnerability.mute.status != "MUTED"
// summarize score per vulnerability
| summarize {vulnerability.risk.score=takeMax(vulnerability.risk.score)}, by: {vulnerability.display_id}
// map the risk level
| fieldsAdd vulnerability.risk.level=if(vulnerability.risk.score>=9,"CRITICAL",
                                     else:if(vulnerability.risk.score>=7,"HIGH",
                                     else:if(vulnerability.risk.score>=4,"MEDIUM",
                                     else:if(vulnerability.risk.score>=0.1,"LOW",
                                     else:"NONE"))))
// count vulnerabilities per risk level
| summarize { Vulnerabilities=count(), maxScore=takeMax(vulnerability.risk.score) }, by:{vulnerability.risk.level}
| sort maxScore, direction:"descending"
```

**Query result**:

#### Open vulnerabilities by type

Get a count of open vulnerabilities split by type.

**Query example**:

```dql
fetch security.events
| filter dt.system.bucket=="default_securityevents_builtin"
     AND event.provider=="Dynatrace"
     AND event.type=="VULNERABILITY_STATE_REPORT_EVENT"
     AND event.level=="ENTITY"
// filter for the latest snapshot per entity
| dedup {vulnerability.display_id, affected_entity.id}, sort:{timestamp desc}
// filter for open non-muted vulnerabilities
| filter vulnerability.resolution.status == "OPEN"
     AND vulnerability.mute.status != "MUTED"
// count vulnerabilities per type
| summarize { Vulnerabilities=countDistinctExact(vulnerability.display_id) }, by:{vulnerability.type}
| sort Vulnerabilities, direction:"descending"
| limit 10
```

**Query result**:

#### Open vulnerabilities over time

Get the open vulnerability count over time, in three-hour buckets.

**Query example**:

```dql
fetch security.events
| filter dt.system.bucket=="default_securityevents_builtin"
     AND event.provider=="Dynatrace"
     AND event.type=="VULNERABILITY_STATE_REPORT_EVENT"
     AND event.level=="ENTITY"
     // filter for open non-muted vulnerabilities
     AND vulnerability.resolution.status == "OPEN"
     AND vulnerability.mute.status != "MUTED"
| sort timestamp desc
| summarize {Open=countDistinctExact(vulnerability.display_id)}, by: {timestamp=bin(timestamp,3h)}
```

**Query result**:

#### Vulnerabilities on a library

Get the open vulnerabilities on a specific library (in this example, `log4j`).

**Query example**:

```dql
fetch security.events
| filter dt.system.bucket=="default_securityevents_builtin"
     AND event.provider=="Dynatrace"
     AND event.type=="VULNERABILITY_STATE_REPORT_EVENT"
     AND event.level=="ENTITY"
// filter for the latest snapshot per entity
| dedup {vulnerability.display_id, affected_entity.id}, sort:{timestamp desc}
// filter for open non-muted vulnerabilities
| filter vulnerability.resolution.status == "OPEN"
     AND vulnerability.mute.status != "MUTED"
     // filter by the vulnerable library/component name
     AND contains(affected_entity.vulnerable_component.name,"log4j",caseSensitive:false)
// now summarize on the vulnerability level
| summarize{
    vulnerability.risk.score=round(takeMax(vulnerability.risk.score),decimals:1),
    vulnerability.title=takeFirst(vulnerability.title),
    vulnerability.references.cve=takeFirst(vulnerability.references.cve),
    last_detected=coalesce(takeMax(vulnerability.resolution.change_date),takeMax(vulnerability.parent.first_seen)),
    affected_entities=countDistinctExact(affected_entity.id),
    vulnerable_function_in_use=if(in("IN_USE",collectArray(vulnerability.davis_assessment.vulnerable_function_status)),true, else:false),
    public_internet_exposure=if(in("PUBLIC_NETWORK",collectArray(vulnerability.davis_assessment.exposure_status)),true,else:false),
    public_exploit_available=if(in("AVAILABLE",collectArray(vulnerability.davis_assessment.exploit_status)),true,else:false),
    data_assets_within_reach=if(in("REACHABLE",collectArray(vulnerability.davis_assessment.data_assets_status)),true,else:false)
}, by: {vulnerability.display_id}
// map the risk level
| fieldsAdd vulnerability.risk.level=if(vulnerability.risk.score>=9,"CRITICAL",
                                     else:if(vulnerability.risk.score>=7,"HIGH",
                                     else:if(vulnerability.risk.score>=4,"MEDIUM",
                                     else:if(vulnerability.risk.score>=0.1,"LOW",
                                     else:"NONE"))))
| sort {vulnerability.risk.score, direction:"descending"}, {affected_entities, direction:"descending"}
```

**Query result**:

#### Vulnerabilities on a host

Get the open vulnerabilities directly or indirectly affecting a specific host (in this example, `i-05f1305a50721e04d`).

**Query example**:

```dql
fetch security.events
| filter dt.system.bucket=="default_securityevents_builtin"
     AND event.provider=="Dynatrace"
     AND event.type=="VULNERABILITY_STATE_REPORT_EVENT"
     AND event.level=="ENTITY"
// filter for the latest snapshot per entity
| dedup {vulnerability.display_id, affected_entity.id}, sort:{timestamp desc}
// filter for open non-muted vulnerabilities
| filter vulnerability.resolution.status == "OPEN"
     AND vulnerability.mute.status != "MUTED"
     // filter by the host name of the related/affected host
     AND in("easytravel-demo2",related_entities.hosts.names) OR affected_entity.name=="easytravel-demo2"
// now summarize on the vulnerability level
| summarize{
    vulnerability.risk.score=round(takeMax(vulnerability.risk.score),decimals:1),
    vulnerability.title=takeFirst(vulnerability.title),
    vulnerability.references.cve=takeFirst(vulnerability.references.cve),
    last_detected=coalesce(takeMax(vulnerability.resolution.change_date),takeMax(vulnerability.parent.first_seen)),
    affected_entities=countDistinctExact(affected_entity.id),
    vulnerable_function_in_use=if(in("IN_USE",collectArray(vulnerability.davis_assessment.vulnerable_function_status)),true, else:false),
    public_internet_exposure=if(in("PUBLIC_NETWORK",collectArray(vulnerability.davis_assessment.exposure_status)),true,else:false),
    public_exploit_available=if(in("AVAILABLE",collectArray(vulnerability.davis_assessment.exploit_status)),true,else:false),
    data_assets_within_reach=if(in("REACHABLE",collectArray(vulnerability.davis_assessment.data_assets_status)),true,else:false)
}, by: {vulnerability.display_id}
// map the risk level
| fieldsAdd vulnerability.risk.level=if(vulnerability.risk.score>=9,"CRITICAL",
                                     else:if(vulnerability.risk.score>=7,"HIGH",
                                     else:if(vulnerability.risk.score>=4,"MEDIUM",
                                     else:if(vulnerability.risk.score>=0.1,"LOW",
                                     else:"NONE"))))
| sort {vulnerability.risk.score, direction:"descending"}, {affected_entities, direction:"descending"}
```

**Query result**:

#### Vulnerabilities on an application

Get the open vulnerabilities affecting a specific application (in this example, `www.easytravel.com`).

**Query example**:

```dql
fetch security.events
| filter dt.system.bucket=="default_securityevents_builtin"
     AND event.provider=="Dynatrace"
     AND event.type=="VULNERABILITY_STATE_REPORT_EVENT"
     AND event.level=="ENTITY"
// filter for the latest snapshot per entity
| dedup {vulnerability.display_id, affected_entity.id}, sort:{timestamp desc}
// filter for open non-muted vulnerabilities
| filter vulnerability.resolution.status == "OPEN"
     AND vulnerability.mute.status != "MUTED"
     // filter by name of the related applications
     AND in("www.easytravel.com",related_entities.applications.names)
// now summarize on the vulnerability level
| summarize{
    vulnerability.risk.score=round(takeMax(vulnerability.risk.score),decimals:1),
    vulnerability.title=takeFirst(vulnerability.title),
    vulnerability.references.cve=takeFirst(vulnerability.references.cve),
    last_detected=coalesce(takeMax(vulnerability.resolution.change_date),takeMax(vulnerability.parent.first_seen)),
    affected_entities=countDistinctExact(affected_entity.id),
    vulnerable_function_in_use=if(in("IN_USE",collectArray(vulnerability.davis_assessment.vulnerable_function_status)),true, else:false),
    public_internet_exposure=if(in("PUBLIC_NETWORK",collectArray(vulnerability.davis_assessment.exposure_status)),true,else:false),
    public_exploit_available=if(in("AVAILABLE",collectArray(vulnerability.davis_assessment.exploit_status)),true,else:false),
    data_assets_within_reach=if(in("REACHABLE",collectArray(vulnerability.davis_assessment.data_assets_status)),true,else:false)
}, by: {vulnerability.display_id}
// map the risk level
| fieldsAdd vulnerability.risk.level=if(vulnerability.risk.score>=9,"CRITICAL",
                                     else:if(vulnerability.risk.score>=7,"HIGH",
                                     else:if(vulnerability.risk.score>=4,"MEDIUM",
                                     else:if(vulnerability.risk.score>=0.1,"LOW",
                                     else:"NONE"))))
| sort {vulnerability.risk.score, direction:"descending"}, {affected_entities, direction:"descending"}
```

**Query result**:

#### Top 10 affected entities by vulnerability count

Get the top 10 affected entities by the number of open vulnerabilities.

**Query example**:

```dql
fetch security.events
| filter dt.system.bucket=="default_securityevents_builtin"
     AND event.provider=="Dynatrace"
     AND event.type=="VULNERABILITY_STATE_REPORT_EVENT"
     AND event.level=="ENTITY"
// filter for the latest snapshot per entity
| dedup {vulnerability.display_id, affected_entity.id}, sort:{timestamp desc}
// filter for open non-muted vulnerabilities
| filter vulnerability.resolution.status == "OPEN"
     AND vulnerability.mute.status != "MUTED"
| summarize {
    `Affected entity name` = takeFirst(affected_entity.name),
    Type = takeFirst(affected_entity.type),
    Vulnerabilities = countDistinctExact(vulnerability.display_id)
}, by: {dt.source_entity=affected_entity.id}
| sort {Vulnerabilities, direction:"descending"}
| limit 10
```

**Query result**:

#### Top 10 process groups with owners

Get the top five process groups by the count of open vulnerabilities, with their respective owners.

**Query example**:

```dql
fetch security.events
| filter dt.system.bucket=="default_securityevents_builtin"
     AND event.provider=="Dynatrace"
     AND event.type=="VULNERABILITY_STATE_REPORT_EVENT"
     AND event.level=="ENTITY"
// filter for the latest snapshot per entity
| dedup {vulnerability.display_id, affected_entity.id}, sort:{timestamp desc}
// filter for open non-muted vulnerabilities
| filter vulnerability.resolution.status == "OPEN"
     AND vulnerability.mute.status != "MUTED"
     AND affected_entity.type=="PROCESS_GROUP"
// summarize per process group
| summarize {
    `Affected entity name` = takeFirst(affected_entity.name),
    Type = takeFirst(affected_entity.type),
    Vulnerabilities = countDistinctExact(vulnerability.display_id)
}, by: {dt.source_entity=affected_entity.id}
| sort {Vulnerabilities, direction:"descending"}
| limit 10
// add ownership information
| lookup [
    fetch dt.entity.process_group
    | parse toString(tags), "LD ('owner:'|'owner\\\\:') (SPACE)? LD:Team ('\"')"
    | fields id, Team=coalesce(Team, "-")
], sourceField:dt.source_entity, lookupField:id, fields:{Team}
| sort Vulnerabilities, direction:"descending"
```

**Query result**:

#### Hosts related to vulnerabilities on a library with owners

Get the hosts that are indirectly related to open vulnerabilities on a specific library (in this example, `tomcat`), with their respective owners.

**Query example**:

```dql
fetch security.events
| filter dt.system.bucket=="default_securityevents_builtin"
     AND event.provider=="Dynatrace"
     AND event.type=="VULNERABILITY_STATE_REPORT_EVENT"
     AND event.level=="ENTITY"
// filter for the latest snapshot per entity
| dedup {vulnerability.display_id, affected_entity.id}, sort:{timestamp desc}
// filter for open non-muted vulnerabilities
| filter vulnerability.resolution.status == "OPEN"
     AND vulnerability.mute.status != "MUTED"
     AND related_entities.hosts.count > 0
     // filter by the vulnerable component name
     AND contains(affected_entity.vulnerable_component.name,"tomcat")
| expand entity_id=related_entities.hosts.ids
| summarize Vulnerabilities=countDistinctExact(vulnerability.display_id), by: {entity_id}
//add ownership information
| lookup [
    fetch dt.entity.host
    | parse toString(tags), "LD ('owner:'|'owner\\\\:') (SPACE)? LD:Team ('\"')"
    | fields id, Host=entity.name, Team=coalesce(Team, "-")
], sourceField:entity_id, lookupField:id, fields: {Host,Team}
| sort Vulnerabilities, direction:"descending"
```

**Query result**:

#### Vulnerable software components of a host with owners

Get the vulnerable components of a specific host (in this example, `HOST-4CF0F659B8823D74`) with owners.

**Query example**:

```dql
fetch security.events
| filter dt.system.bucket=="default_securityevents_builtin"
     AND event.provider=="Dynatrace"
     AND event.type=="VULNERABILITY_STATE_REPORT_EVENT"
     AND event.level=="ENTITY"
// filter for the latest snapshot per entity
| dedup {vulnerability.display_id, affected_entity.id}, sort:{timestamp desc}
// filter for open non-muted vulnerabilities
| filter vulnerability.resolution.status == "OPEN"
     AND vulnerability.mute.status != "MUTED"
     // filter by ID of the related or affected host
     AND in("HOST-DBF63A01C27E4B50",related_entities.hosts.ids) or affected_entity.id=="HOST-DBF63A01C27E4B50"
| summarize{
    entities=countDistinctExact(affected_entity.id),
    vulnerable_functions=arraySize(collectDistinct(affected_entity.vulnerable_functions, expand:true)),
    vulnerable_component.name=takeAny(affected_entity.vulnerable_component.name)
}, by: {dt.entity.software_component=affected_entity.vulnerable_component.id}
| filterOut isNull(dt.entity.software_component)
// add component information
| lookup [
    fetch dt.entity.software_component
    | fieldsAdd softwareComponentFileName
], sourceField:dt.entity.software_component, lookupField:id, fields:{softwareComponentFileName}
| fields dt.entity.software_component, vulnerable_component.name, softwareComponentFileName, entities, vulnerable_functions
| sort {entities, direction:"descending"}, {vulnerable_functions, direction:"descending"}
```

**Query result**:

#### Vulnerable functions of a software component

Get the vulnerable functions of a specific software component (in this example, `SOFTWARE_COMPONENT-1D466FB7ADEBF92E`).

**Query example**:

```dql
fetch security.events
| filter dt.system.bucket=="default_securityevents_builtin"
     AND event.provider=="Dynatrace"
     AND event.type=="VULNERABILITY_STATE_REPORT_EVENT"
     AND event.level=="ENTITY"
// filter for the latest snapshot per entity
| dedup {vulnerability.display_id, affected_entity.id}, sort:{timestamp desc}
// filter for open non-muted vulnerabilities
| filter vulnerability.resolution.status == "OPEN"
     AND vulnerability.mute.status != "MUTED"
     // filter for the software component ID
     AND affected_entity.vulnerable_component.id=="SOFTWARE_COMPONENT-1D466FB7ADEBF92E"
| expand vulnerable_function=affected_entity.vulnerable_functions
| filter isNotNull(vulnerable_function)
| summarize{Usages=countIf(in(vulnerable_function,affected_entity.vulnerable_functions))}, by: {vulnerable_function}
| sort {Usages, direction:"descending"}
```

**Query result**:

### Query ingested events

#### Total number of critical vulnerability findings

Get the total number of critical vulnerability findings ingested into Dynatrace.

**Query example**:

```dql
fetch security.events
| filter dt.system.bucket == "default_securityevents"
     AND event.type == "VULNERABILITY_FINDING"
     AND isNotNull(component.name)
// latest findings per affected object, vulnerability and component
| dedup {object.id, vulnerability.id, component.name, component.version}, sort: {timestamp desc}
// aggregation and custom filtering
| filter dt.security.risk.level=="CRITICAL"
| summarize {Vulnerabilities=countDistinctExact(vulnerability.id)}
```

**Query result**:

#### Total number of vulnerable container images

Get the total number of container images containing vulnerability findings ingested into Dynatrace.

**Query example**:

```dql
fetch security.events
| filter dt.system.bucket == "default_securityevents"
     AND event.type == "VULNERABILITY_FINDING"
     AND isNotNull(component.name)
// latest findings per affected object, vulnerability and component
| dedup {object.id, vulnerability.id, component.name, component.version,
         container_image.registry, container_image.repository, container_image.tags}, sort: {timestamp desc}
// aggregation and custom filtering
| summarize {containerImages=countDistinctExact(container_image.digest)}
```

**Query result**:

#### Total number of vulnerable components

Get the total number of vulnerable components in the container images containing vulnerability findings ingested into Dynatrace.

**Query example**:

```dql
fetch security.events
| filter dt.system.bucket == "default_securityevents"
     AND event.type == "VULNERABILITY_FINDING"
     AND isNotNull(component.name)
// latest findings per affected object, vulnerability and component
| dedup {object.id, vulnerability.id, component.name, component.version}, sort: {timestamp desc}
// aggregation and custom filtering
| summarize {components=countDistinctExact(component.name)}
```

**Query result**:

#### Most recent vulnerability findings

Get the most recent vulnerability findings ingested into Dynatrace.

**Query example**:

```dql
fetch security.events
// data access
| filter dt.system.bucket == "default_securityevents"
     AND event.type == "VULNERABILITY_FINDING"
     AND isNotNull(component.name)
// latest findings per affected object, vulnerability and component
| dedup {object.id, vulnerability.id, component.name, component.version}, sort: {timestamp desc}
| sort timestamp desc
```

**Query result**:

#### Number of scanned container images

Get the total number of ingested container images that have been scanned.

**Query example**:

```dql
fetch security.events
| filter dt.system.bucket == "default_securityevents"
| filter object.type == "CONTAINER_IMAGE" // includes both SCAN_EVENTS and VULNERABILITY_FINDINGS without scan events
| dedup {container_image.digest}, sort: {timestamp desc}
| summarize {containerImages=count()}
```

**Query result**:

#### Number of container image scan events

Get the total number of scan events from ingested container images.

**Query example**:

```dql
fetch security.events
| filter dt.system.bucket == "default_securityevents"
| filter event.type == "VULNERABILITY_SCAN"
  AND object.type == "CONTAINER_IMAGE"
| summarize {scanEvents=count()}
```

**Query result**:

### Query compliance events

#### Latest results for all covered systems

Get the latest compliance results of supported standards for all systems [covered by Security Posture Management](https://docs.dynatrace.com/docs/secure/xspm/assess-coverage#coverage).

**Query example**:

```dql
fetch security.events
| filter dt.system.bucket == "default_securityevents_builtin"
  AND event.type == "COMPLIANCE_SCAN_COMPLETED"
// filter for the latest assessment
| dedup {object.name}, sort:{timestamp desc}
// parse the compliance percentage from json
| parse `scan.result.summary_json`, """JSON{JSON_ARRAY{JSON{ STRING:standardCode, INT:compliancePercentage }}:standardResultSummaries}(flat=true)"""
| expand standardResultSummaries
| fieldsFlatten standardResultSummaries
| fields timestamp, object.name, standard = standardResultSummaries.standardCode, compliance = standardResultSummaries.compliancePercentage
```

**Query result**:

#### Historical compliance results for a standard for all covered systems

Get the historical compliance results for a standard (in this case, DORA) for all systems [covered by Security Posture Management](https://docs.dynatrace.com/docs/secure/xspm/assess-coverage#coverage).

**Query example**:

```dql
fetch security.events
| filter dt.system.bucket == "default_securityevents_builtin"
  AND event.type == "COMPLIANCE_SCAN_COMPLETED"
// parse the compliance percentage from json
| parse `scan.result.summary_json`, """JSON{JSON_ARRAY{JSON{ STRING:standardCode, INT:compliancePercentage }}:standardResultSummaries}(flat=true)"""
| expand standardResultSummaries
| fieldsFlatten standardResultSummaries
// filter for the specific standard
| filter standardResultSummaries.standardCode == "DORA"
| fields timestamp, object.name, standardResultSummaries.compliancePercentage
```

**Query result**:

#### Latest analysis results for a system in a selected timeframe

Get the latest analysis results for a given system in a selected timeframe.

> **Tip:**
>
> This results in a view similar to that displayed in xSPM **Security Posture Management** on the **Assessment results** page.

**Query example**:

```dql
fetch security.events
| filter dt.system.bucket == "default_securityevents_builtin"
  AND event.type == "COMPLIANCE_FINDING"
// filter for the latest rule assessment results in the timeframe
| join [
  fetch security.events
    | filter dt.system.bucket == "default_securityevents_builtin"
      AND event.type == "COMPLIANCE_SCAN_COMPLETED"
    // filter for desired system
      AND object.name == "demo-kspm"
    | dedup object.name, sort: { timestamp desc }
    | fields scan.id
  ], on: {scan.id}
// summarize findings on rule level
| summarize {
        compliance.rule.severity.level = takeFirst(compliance.rule.severity.level),
        compliance.standard.short_name = takeFirst(compliance.standard.short_name),
        compliance.rule.title = takeFirst(compliance.rule.title),
        compliance.standard.url = takeFirst(compliance.standard.url),
        finding.time.created = takeFirst(finding.time.created),
        compliance.result.count.passed = countIf(compliance.result.status.level == "PASSED"),
        compliance.result.count.failed = countIf(compliance.result.status.level == "FAILED"),
        compliance.result.count.manual = countIf(compliance.result.status.level == "MANUAL"),
        compliance.result.count.not_relevant = countIf(compliance.result.status.level == "NOT_RELEVANT"),
        compliance.rule.metadata_json = takeFirst(compliance.rule.metadata_json)
      },
      by: { compliance.rule.id }
 // add rule level status
 | fieldsAdd compliance.result.status.level =
      if(compliance.result.count.failed > 0, "FAILED",
      else: if(compliance.result.count.manual > 0, "MANUAL",
      else: if(compliance.result.count.passed > 0, "PASSED",
      else: "NOT_RELEVANT"
   )))
 | filterout compliance.result.status.level == "NOT_RELEVANT"
```

**Query result**:

#### Historical assessment results for selected rule and system

Get the counts for every assessment that happened in a selected period for a selected rule and system (in this case, `dt-cluster-01`).

**Query example**:

```dql
fetch security.events
| filter dt.system.bucket == "default_securityevents_builtin"
  AND event.type == "COMPLIANCE_FINDING"
  AND k8s.cluster.name == "dt-cluster-01"
  // filter for the specific rule
  AND compliance.rule.id == "DORA-67950"
// summarize findings on rule level
| summarize {
  timestamp = takeFirst(timestamp),
  Passed=countIf(compliance.result.status.level == "PASSED"),
  Failed=countIf(compliance.result.status.level == "FAILED"),
  Manual=countIf(compliance.result.status.level == "MANUAL")
}, by: {scan.id}
| makeTimeseries avg(Passed), avg(Failed), avg(Manual)
```

**Query result**:

#### Latest misconfigurations of the object according to a specific standard

Get the counts of the latest misconfigurations of the object (in this case, `ip-10-45-243-57`) for a specific standard (in this case, CIS).

**Query example**:

```dql
fetch security.events
| filter dt.system.bucket == "default_securityevents_builtin"
  AND event.type == "COMPLIANCE_FINDING"
  // filter for desired object
  AND object.name == "ip-10-45-243-57"
  // filter for compliance findings reporting misconfigurations
  AND compliance.result.status.level == "FAILED"
  // filter for the specific standard
  AND compliance.standard.short_name == "CIS"
// filter for the latest rule assessment results in the timeframe
| join [
  fetch security.events
    | filter dt.system.bucket == "default_securityevents_builtin"
      AND event.type == "COMPLIANCE_SCAN_COMPLETED"
    // filter for desired system
      AND object.name == "demo-kspm"
    | dedup object.name, sort: { timestamp desc }
    | fields scan.id
  ], on: {scan.id}
```

**Query result**:

# Part 8 - Migrating from other query languages

## DQL compared to SQL and more

*Source: https://docs.dynatrace.com/docs/platform/grail/dynatrace-query-language/dql-comparison*

This page compares the most common use cases between DQL and other well-established data query and processing languages like SQL, Splunk's SPL, and Microsoft's Kusto Query Language.

#### Loading data for querying

##### Dynatrace Query Language (DQL)

```dql
fetch events
```

##### Structured Query Language (SQL)

```dql
SELECT * FROM events
```

##### Splunk Search Processing Language (SPL)

```dql
sourcetype = event*
```

##### Kusto Query Language (KQL)

```dql
events
```

#### Filtering

Narrows the number of records based on a filter expression. In this example, we are searching for payment events.

##### Dynatrace Query Language (DQL)

```dql
fetch events
| filter event.type == "travel.funnel.booking-payment"
```

##### Structured Query Language (SQL)

```dql
SELECT * FROM events WHERE 'event.type'="travel.funnel.booking-payment"
```

##### Splunk Search Processing language (SPL)

```dql
sourcetype = event* | where event.type = "travel.funnel.booking-payment"
```

##### Kusto Query Language (KQL)

```dql
events
| where ['event.type'] == "travel.funnel.booking-payment"
```

We can add as many filters as needed to the pipeline. For example, we can look for bookings made by higher level loyalty customers traveling with children.

##### Dynatrace Query Language (DQL)

```dql
fetch events
| filter event.type == "travel.funnel.booking-payment" and loyaltyStatus == "Platinum" and childrenTravelers > 0
```

##### Structured Query Language (SQL)

```dql
SELECT * FROM events WHERE 'event.type'="travel.funnel.booking-payment" AND loyaltyStatus = "Platinum" AND childrenTravelers > 0
```

##### Splunk Search Processing language (SPL)

```dql
sourcetype = event*
| where event.type = "travel.funnel.booking-payment" AND loyaltyStatus = "Platinum" AND childrenTravelers > 0
```

##### Kusto Query Language (KQL)

```dql
events
| where ['event.type'] == "travel.funnel.booking-payment" and loyaltyStatus == "Platinum" and childrenTravelers > 0
```

#### Field selection

Selecting just the relevant fields can be done in any pipeline stage. In this example, we will select only the product of successful bookings.

##### Dynatrace Query Language (DQL)

```dql
fetch events
| filter event.type == "travel.funnel.booking-payment"
| fields product
```

##### Structured Query Language (SQL)

```dql
SELECT product FROM events WHERE 'event.type'="travel.funnel.booking-payment"
```

##### Splunk Search Processing language (SPL)

```dql
sourcetype = event*
| where event.type = "travel.funnel.booking-payment"
| fields product
```

##### Kusto Query Language (KQL)

```dql
event
| where ['event.type'] == "travel.funnel.booking-payment"
| project product
```

#### Calculations and sorting

We can transform the selected records in the pipelines. For example, we select the booked trips' duration in days and we will turn it into weeks.

##### Dynatrace Query Language (DQL)

```dql
fetch event
| filter event.type == "travel.funnel.booking-payment"
| fieldsAdd journeyWeeks = journeyDuration/7
| sort journeyWeeks desc
```

##### Structured Query Language (SQL)

```dql
SELECT journeyDuration/7 AS journeyWeeks FROM events WHERE 'event.type'="travel.funnel.booking-payment" ORDER BY journeyWeeks DESC
```

##### Splunk Search Processing language (SPL)

```dql
sourcetype = event*
| where event.type = "travel.funnel.booking-payment"
| eval journeyweeks = journeyDuration/7
| sort -journeyweeks
```

##### Kusto Query Language (KQL)

```dql
event
| where ['event.type'] == "travel.funnel.booking-payment"
| project journeyWeeks = journeyDuration/7
| sort journeyweeks desc
```

#### Grouping

If we are interested only in unique values in our key, we can deduplicate the results by grouping them.

##### Dynatrace Query Language (DQL)

```dql
fetch events
| summarize count(), by:event.type
| fields event.type
```

##### Structured Query Language (SQL)

```dql
SELECT DISTINCT 'event.type' FROM events
```

##### Splunk Search Processing Language (SPL)

```dql
sourcetype = event*
| stats count by event.type
```

##### Kusto Query Language (KQL)

```dql
events
| summarize by event.type
```

#### Aggregation

After grouping selected records based on a field, we can aggregate the results to a new output.

##### Dynatrace Query Language (DQL)

```dql
fetch events
| filter event.type == "travel.funnel.booking-payment"
| summarize sum = sum(amount), by:travelAgency
```

##### Structured Query Language (SQL)

```dql
SELECT sum(amount) AS sum FROM events GROUP BY sum, travelAgency WHERE 'event.type' == "travel.funnel.booking-payment"
```

##### Splunk Search Processing Language (SPL)

```dql
sourcetype = event*
| where event.type = "travel.funnel.booking-payment"
| stats sum(amount) as total_amount by travelAgency
```

##### Kusto Query Language (KQL)

```dql
event
| filter event.type == "travel.funnel.booking-payment"
| summarize sum = sum(amount) by travelAgency
```

Let's take a look at a bit more complex use case, where we want to add a new field, based on a mathematical expression, to our result table.

##### Dynatrace Query Language (DQL)

```dql
fetch events
| filter event.type == "travel.funnel.booking-payment"
| summarize sum = sum(amount), by:{travelAgency, travelers}
| fieldsAdd has_more_than_2 = travelers > 2
```

##### Structured Query Language (SQL)

```dql
SELECT sum(amount) AS sum, travelers > 2 AS has_more_than_2 FROM events GROUP BY sum, has_more_than_2, travelAgency, travelers WHERE 'event.type' == "travel.funnel.booking-payment"
```

##### Splunk Search Processing Language (SPL)

```dql
sourcetype = event*
| where event.type = "travel.funnel.booking-payment"
| stats sum(amount) as total_amount by travelAgency, travelers
| eval has_more_than_2 = travelers > 2
```

##### Kusto Query Language (KQL)

```dql
events
| where ['event.type'] == "travel.funnel.booking-payment"
| summarize sumBytes = sum(amount) by travelAgency, travelers
| project has_more_than_2 = travelers > 2
```

# Appendix A - Gotchas and common mistakes

Points below are distilled from the callouts and best practice notes on the
source pages; each is a mistake that makes a query fail or silently return the wrong rows.

- **Eight words cannot be used bare as field names:** `true`, `false`, `null`, `mod`,
  `and`, `or`, `xor`, `not`. `| fields x = true` creates a boolean; `` | fields x = `true` ``
  reads the field named `true`.

- **Every query needs a timeframe.** `fetch` reads the timeframe from the query
  context (the timeframe selector, or `from:`/`to:`/`timeframe:` parameters). Narrow it
  first; it is the single biggest factor in query cost and speed.
- **Filter before you transform.** Put `filter` as early in the pipeline as possible so
  later stages process fewer records. Filtering on indexed and partitioned fields
  (timestamp, and the bucket a record lives in) is much cheaper than filtering on a
  parsed field.
- **String matching is case-sensitive by default.** `contains`, `startsWith`, `endsWith`
  and friends take a `caseSensitive:` parameter; pass `caseSensitive: false` when you
  need a case-insensitive match.
- **`filter` and `search` are not the same.** `search` does a full text scan over the
  record; `filter` evaluates a condition on named fields. `search` is convenient for
  exploration and expensive at scale.
- **Field names with unusual characters need backticks.** Anything outside
  `a-zA-Z0-9_.`, or a name starting with a digit, must be written as `` `my field` ``.
  Backslash is the escape character inside backticks.
- **Optional parameters must be named.** Positional arguments only work for the
  mandatory parameters of a command or function; everything else is `name: value`.
- **Group related parameters with braces.** For example
  `summarize {min(value), max(value)}, by:{host.name}`. Operators cannot be applied to a
  braced group.
- **`timeseries` versus `makeTimeseries`.** Use `timeseries` to read metrics from Grail;
  use `makeTimeseries` to turn non-metric records (logs, events, spans) into a series.
  They are not interchangeable.
- **Aggregation drops the fields you did not group by.** After `summarize`, only the
  aggregates and the `by:` fields remain; add anything else you need to keep to the
  `by:` list or re-join it afterwards.
- **Null is not empty.** A missing field is `null`, which is distinct from an empty
  string and propagates through most expressions; use `isNull`/`coalesce` to handle it
  explicitly, and remember that comparisons against `null` are not `true`.
- **Casting is explicit.** DQL is strongly typed; use the `to*` conversion functions
  (`toLong`, `toDouble`, `toString`, `toTimestamp`, ...) rather than expecting an
  implicit conversion, and check the type compatibility matrices under Operators before
  combining two types.
- **`parse` needs a DPL pattern, not a regex.** Dynatrace Pattern Language is its own
  syntax; a PCRE pattern pasted into `parse` will not work.
- **`limit` does not make a query cheap.** It caps the returned rows, not the rows
  scanned; narrow the timeframe and the filter instead.
- **`join` has a scan limit and a default `kind`.** Prefer `lookup` when you are
  enriching a stream from a smaller table, and always check which side is the sub-query.
