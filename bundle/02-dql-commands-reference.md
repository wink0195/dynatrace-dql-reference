# 02-dql-commands-reference.md

**Scope of this file:** All 31 DQL commands (the pipeline stages: fetch, filter, summarize, join and the rest) with syntax, parameters and examples.

One of six files forming the Dynatrace DQL reference, assembled 2026-07-24 from docs.dynatrace.com. The others are:

- `00-dql-overview-and-index.md` - Start here: what DQL is, a one-page cheat sheet, and the index of every command and function.
- `01-dql-language-fundamentals.md` - Grail storage model, query syntax, data types and operators.
- `03-dql-functions-reference.md` - All 217 DQL functions (string, time, math, aggregation, casting and the rest) with syntax, parameters and examples.
- `04-dql-cookbook-and-best-practices.md` - Query performance practice, lookup data, worked example queries for logs, metrics, Davis problems, business events and security data, migration from SQL and Splunk, and the list of common mistakes.
- `05-dql-field-reference.md` - Semantic Dictionary: the field names and types you can reference in a query, by namespace and by data model.

---

# Part 3 - Commands reference

Commands are the pipeline stages of a query, separated by `|`. Every command takes tabular input and produces tabular output.

## DQL data source commands

*Source: https://docs.dynatrace.com/docs/platform/grail/dynatrace-query-language/commands/data-source-commands*

### data (DQL data source command)

The `data` command generates sample data during query runtime. It is intended to test and document query scenarios based on a small, exemplary dataset.

- Based on an input according to the DQL record datatype, or passing a valid JSON string, a tabular list of records is returned.
- The data command is a starting command which can be used without a pipeline input.

**Syntax**

`data [ records ] [, json: json_string ]`

**Parameters**

| Parameter | Type | Description | Required |
| --- | --- | --- | --- |
| records | record expressions | A list of record expressions. Either records or JSON has to be specified. | (Optional) |
| json | string | A string that defines either a single JSON object or a JSON array. Either records or JSON has to be specified. | (Optional) |

**Basic examples**

**Example 1: Create records**

In this example, the `data` command generates three heterogeneous records.

```dql
data record(a = "DQL", b = 1, c = 0),
     record(a = "Dynatrace Query Language", b = 2.9, e = "1"),
     record()
```

Query result:

| a | b | c | e |
| --- | --- | --- | --- |
| `DQL` | `1` | `0` | *null* |
| `Dynatrace Query Language` | `2.9` | *null* | `1` |
| *null* | *null* | *null* | *null* |

**Example 2: Create records from json**

The following example generates records based on a JSON input.
The use of triple double quotes (`"""`) is intentional: in multiline strings, a string surrounded by triple double quotes respects new lines, and you don't need to escape double or single quotes inside the string.

```dql
data json:"""[
    {
      "amount": 1152,
      "accountId": 12
    },
    {
      "amount": 709,
      "accountId": 96
    }
  ]"""
```

Query result:

| amount | accountId |
| --- | --- |
| `1,152` | `12` |
| `709` | `96` |

### describe (DQL data source command)

Describes the on-read schema extraction definition for a given data object. It returns the specified fields and their consecutive datatypes. The on-read schema extraction in Grail ensures that every record returned by querying the data of a data object via the `fetch` command will contain at least those fields.

**Known fields:** Fields specified for a data object and returned by the `describe` command or by a DQL statement.

**Unknown/dynamic fields:** Any ingested field not part of the on-read schema extraction definition for a given data object. The field name and datatype are derived at runtime when using a field within a DQL statement.

**Syntax**

`describe dataObject`

**Basic example**

**Example: Describe business events**

The following example uses the `describe` command to retrieve information about all known fields for the `bizevents` data object.

```dql
describe bizevents
```

Query result:

| field | data_types |
| --- | --- |
| `dt.system.table` | `[string]` |
| `dt.system.environment` | `[string]` |
| `dt.system.bucket` | `[string]` |
| `dt.system.segment_id` | `[string]` |
| `timestamp` | `[timestamp]` |
| `dt.system.sampling_ratio` | `[long]` |

### fetch (DQL data source command)

Loads data from the specified data object.

**Syntax**

`fetch dataObject [, bucket: bucket, …] [, from] [, to] [, timeframe] [, samplingRatio] [, scanLimitGBytes]`

**Basic examples**

**Example 1: Query logs**

Here is an example of the `fetch` command in its simplest form.

```dql
fetch logs
```

**Relative query timeframes**

All duration literals valid for the `duration data type` are applicable for the `from:` and `to:` parameters.

This example with relative time ranges uses DQL time literals to query logs from the last 25 minutes:

- On the UI level: in the timeframe selector in the upper-right corner:

	- To choose one of the existing values (for example last 72 hours or last 365 days), select **Presets**
	- To create your own timeframe value, select **Custom**
	- To select the last 2 hours, select **Recent**
- `On the query level`

**Example 2: Query relative timeframe**

This example with relative time ranges uses DQL's time literals to set the time frame to query logs with the optional `from` and `to` parameters.

```dql
fetch logs, from: -24h, to: -2h
```

**Example 3: Query with absolute timeframe**

You can also use absolute time ranges with the `timeframe` parameter.

```dql
fetch logs, timeframe: "2021-10-20T00:00:00Z/2021-10-28T12:00:00Z"
```

**Bucket filter**

You can use the `bucket` parameter to select the buckets from which to fetch data. To optimize query performance, always limit the query to the relevant buckets.
The `bucket` parameter supports a single or a list of string literals containing the bucket names. Pattern matching using wildcards (`*`) is also supported.

**Example 4: Query selected buckets**

The following example fetches logs from the `default_logs` bucket and all buckets with names starting with `logs_365_`.

```dql
fetch logs, bucket:{"default_logs", "logs_365_*"}
```

**Sampling**

Currently, to improve query performance, sampling is applicable for **Log data** within the initial `fetch` pipeline stage. Sampling happens vertically across the data, resulting in the selection of a subset of Log records, according to the specified, optional `samplingRatio` parameter.

The applicable value ranges for sampling are:

- 1: Default value, resulting in no applied sampling.
- 10
- 100
- 1000
- 10000

Depending on the specified value, `1/<samplingRatio>` of available raw Log records are returned.

The selected `samplingRatio` is reported in the query result for each record through `dt.system.sampling_ratio`, which is a hidden field. To see the hidden field, you need to select it via the `fields` command.

> **Important - Sampling in practice:**
>
> Sampling in general is non-deterministic, and may return a different result set with each query run. Also, all the following commands will work based on the sampled set of input data, yielding unprecise aggregates.
>
> Furthermore, result sets may vary greatly with different `samplingRatio` values. This is the nature of sampling, as a high sampling ratio is more likely to leave out low-frequency logs. For example, if you had one `ERROR` log among millions of `INFO` logs, `filter loglevel == "ERROR"` would very likely return an empty result set for any sampled data.

**Example 5: Sampling ratio**

The following example estimates the occurrences of ERROR logs across the last 7 days.

- The `fetch` command's `samplingRatio` parameter defines the sampling ratio.
- The `summarize` command, combined with the `countIf` function, counts only error logs.
- You need to multiply the count with the sampling ratio to get an estimation.

```dql
fetch logs, from: -7d, samplingRatio: 100
| summarize c = countIf(loglevel == "ERROR") * takeAny(dt.system.sampling_ratio)
```

**Read data limit**

The optional `scanLimitGBytes` parameter controls the amount of uncompressed data to be read by the `fetch` stage. The default value is `500GB` unless specified otherwise. If set to `-1`, all data available in the query time range is analyzed.

**Permissions**

You need the respective bucket and table permissions to fetch data from the selected table. For details, see [Permissions in Grail](https://docs.dynatrace.com/docs/platform/grail/organize-data/assign-permissions-in-grail#grail-permissions-table).

### fieldsSnapshot (DQL data source command)

The `fieldsSnapshot` command returns a snapshot of the fields present in records of the specified data object. For each field, the command reports the percentage of records that contain it as `relative_count`. Use the optional `by:` parameter to break down results by bucket, data type, or other dimensions.
The `fieldsSnapshot` command queries data that is periodically collected for `logs`, `spans`, `smartscape.nodes` and `metrics`. Newly ingested fields can take some time to appear in the output.

**Syntax**

`fieldsSnapshot dataObject [, bucket: {bucket, ...}] [, by: {field, ...}]`

**Parameters**

| Parameter | Type | Description | Required |
| --- | --- | --- | --- |
| dataObject | data object | The data object to inspect. Supported values: `logs`, `spans`, `metrics`, `smartscape.nodes`. | (Required) |
| bucket | `string` (bucket name or pattern) | Limits the snapshot to records from the specified buckets. Supports a single name, a list of names, and name patterns (using wildcards `*`). | (Optional) |
| by | field identifier | Splits results by one or more dimensions. Supported values are `dt.system.bucket`, `data_type`, or both. For `smartscape.nodes`, you can use `node.type` instead of `dt.system.bucket`. For `metrics`, `metric.key` is additionally supported. The results are aggregated over all omitted dimensions. | (Optional) |

**Returns**

Each result record contains two fields: `field` and `relative_count`. Additional fields appear only when you specify them in the `by` parameter.

| Field | Description |
| --- | --- |
| field | The name of the field. |
| dt.system.bucket | The bucket the field was found in. Present only when `dt.system.bucket` is used in `by:`. |
| data_type | The data type of the field value. Present only when `data_type` is used in `by:`. |
| node.type | The Smartscape node type. Present only when querying `smartscape.nodes` with `by:{node.type}`. |
| metric.key | The metric key. Present only when querying metrics with `by:{metric.key}`. |
| relative_count | Percentage of records in the given scope that contain this field. The range is `[0.0, 100.0]`. |

**Basic examples**

**Example 1: List all fields in logs**

The following example returns all fields across all log buckets, aggregated into a single list.

```dql
fieldsSnapshot logs
```

**Example 2: List fields per bucket**

The following example lists fields separately for each log bucket. Use this to quickly compare which fields are present in different parts of your logs.

```dql
fieldsSnapshot logs, by:{dt.system.bucket}
```

**Example 3: List fields with data type breakdown**

The following example splits results by bucket and data type. `relative_count` informs you what percentage of records in that specific bucket match the field with that exact data type. For example, a result row with `field`: `"content"`, `dt.system.bucket`: `"default_logs"`, `data_type`: `"string"`, and `relative_count`: `97.5` means that 97.5% of records in the `default_logs` bucket have a `content` field with a value of type `string`.

```dql
fieldsSnapshot logs, by:{dt.system.bucket, data_type}
```

**Example 4: Find sparsely populated fields**

The following example identifies fields that are present in fewer than 10% of log records.

```dql
fieldsSnapshot logs, by:{dt.system.bucket}
| filter relative_count < 10
| sort relative_count asc
```

**Query data usage**

The `fieldsSnapshot` command doesn't scan raw data, which means that it doesn't produce any consumption.

**Permissions**

You must have at least `read` access to one bucket within the selected data object. The output is automatically filtered to include only data from buckets you have permission to.

### load (DQL data source command)

Loads data from the specified resource. The `load` command is used with `lookup data`.

**Syntax**

`load tabularFile [, offset]`

**Parameters**

| Parameter | Type | Description | Required |
| --- | --- | --- | --- |
| tabularFile | string | The name of the tabular file to load. | (Required) |
| offset | long | The number of skipped records. | (Optional) |

**Basic examples**

**Example 1: Query lookup data**

The following example shows how to query the content of a tabular file storing lookup data.

```dql
load "/lookups/pricelist"
```

**Example 2: Join lookup data**

In the following example, lookup data is joined to bizevents records.

```dql
fetch bizevents
| lookup [ load "/lookups/pricelist" ],
    sourceField: product.id,
    lookupField: product.id
```

## DQL metric commands

*Source: https://docs.dynatrace.com/docs/platform/grail/dynatrace-query-language/commands/metric-commands*

### timeseries (DQL metric command)

The `timeseries` command is a starting command of DQL. It combines loading, filtering and aggregating metrics data into a time series output.

**Syntax**

`timeseries [column =] aggregation(metricKey [, filter:] [, default:] [, rollup:] [, rate:] [, scalar:]) [, [column =] aggregation(metricKey, ...), ...] [, by:] [, filter:] [, union:] [, nonempty:] [, interval: | bins:] [, from:] [, to:] [,timeframe:] [,shift:] [,bucket: bucket, …]`

**Basic examples**

**Example 1**

```dql
timeseries usage=avg(dt.host.cpu.usage)
```

**Example 2**

```dql
timeseries min_cpu=min(dt.host.cpu.usage), max(dt.host.cpu.usage, default:99.9), by:dt.entity.host, filter:in(dt.entity.host, "HOST-1", "HOST-2"), interval:1h, from:-7d
```

**Timeseries response**

The `timeseries` command produces homogenous time series of aggregated data: all series have identical start and end timestamps, time interval and number of elements. The `timeframe` column holds the start and end timestamps. The `interval` column holds the time interval expressed as a `duration`. Each aggregation (`sum`, `avg`, `min`, `max`, `count`, `percentile` and `countDistinct`)
produces a column with the specified column name or a name derived from the aggregation expression. Each aggregation cell consists of the entire array of aggregated values for each time slot defined by `timeframe` and `interval`.

Here is an example of the result of the `timeseries` command. Note that:

- the first aggregation column name has been specified in the query (`min_cpu`)
- the second aggregation column name has not been specified in the query, hence the name is derived from the expression (`max(dt.host.cpu.usage)`)
- the first aggregation does not specify a `default` parameter, hence it can contain `null` for empty time slots
- the second aggregation does specify a `default` parameter, hence the empty time slots are replaced with the `default` value (`99.9` in this example)

| timeframe | interval | dt.entity.host | min_cpu | max(dt.host.cpu.usage) |
| --- | --- | --- | --- | --- |
| `{"start":"2022-10-24T07:00:00","end":"2022-10-31T07:00:00"}` | `"1h"` | `HOST-1` | `[35.1,35.9,35.5,36.7,...,37.9,39.4]` | `[36.9,37.8,38.8,38.8,...,38.6,39.5]` |
| `{"start":"2022-10-24T07:00:00","end":"2022-10-31T07:00:00"}` | `"1h"` | `HOST-2` | `[24.9,25.1,null,25.0,...,23.8,24.5]` | `[30.9,31.3,99.9,32.7,...,33.1,37.1]` |

**Aggregation functions**

You can use the following aggregation functions with the `timeseries` command:

- `sum` - Calculates the sum of the metric in each time slot.
- `avg` - Calculates the average of the metric in each time slot.
- `min` - Calculates the minimum of the metric in each time slot.
- `max` - Calculates the maximum of the metric in each time slot.
- `count` - Calculates the number of distinct metric series in each timeslot (cardinality).
- `percentile` - Calculates the percentile of the metric in each time slot. It applies to metrics of type `histogram`. If the metric is a `gauge` or a `count`, the `rollup` parameter needs to be specified.
- `percentRank` - Calculates the percentile rank for a given value. It applies to metrics of type `histogram`. If the metric is a `gauge` or a `count`, the `rollup` parameter needs to be specified. This aggregation is the inverse of the `percentile` aggregation, it returns the fraction of values that are below the provided parameter. The calculated value is a number between `0.0` and `1.0`.
- (Preview) `countDistinct` - Calculates an approximate count of distinct values in each timeslot. It applies to metrics of type `cardinality`.

It is also possible to use the following functions. However, they need to be used with one of the above aggregation functions:

- `start` - Generates the start timestamp of the timeslot.
- `end` - Generates the end timestamp of the timeslot.

**Syntax**

These functions have the following syntax:

- `sum(metric.key [, filter:] [, default:] [, rollup:] [, rate:] [, scalar:])`
- `avg(metric.key [, filter:] [, default:] [, rollup:] [, rate:] [, scalar:])`
- `min(metric.key [, filter:] [, default:] [, rollup:] [, rate:] [, scalar:])`
- `max(metric.key [, filter:] [, default:] [, rollup:] [, rate:] [, scalar:])`
- `count(metric.key [, filter:] [, default:] [, scalar:])`
- `percentile(metric.key, percentile [, filter:] [, default:] [, rollup:] [, rate:] [, scalar:])`
- `percentRank(metric.key, value [, filter:] [, default:] [, rollup:] [, rate:] [, scalar:])`
- `countDistinct(metric.key [, filter:] [, default:] [, scalar:])`
- `start()`
- `end()`

**Parameters**

| Parameter | Type | Description | Required |
| --- | --- | --- | --- |
| metric key | metric key identifier | The metric key the series should be created for. | (Required) |
| rollup | enumeration | The time rollup that should be used for the aggregation. Can be `min`, `max`, `sum`, `avg`, `total`. | (Optional) |
| default | number | The default value that should be used to fill empty time slots. The default value is null. | (Optional) |
| rate | duration | The duration that should be used to adjust the values using the following formula: `(value / interval) * rate`. | (Optional) |
| percentile | double, long | The nth-percentile, such that approximately n percent of observed measurements fall below this value. Must be between 0 and 100. | (Required) |
| scalar | boolean | Flag to indicate that a single value spanning the whole timeframe shall be calculated. Can be used on any aggregation function except `start` and `end`. | (Optional) |
| filter | boolean | An additional filter condition that shall be applied on the source records before time-/space-aggregation. If all aggregations are filtering on the same condition, the global `filter` parameter can be used over specifying the same condition in each aggregation individually. | (Optional) |
| value | double, long | The value for which to retrieve the percentile. | (Required) |

**Example 1**

```dql
timeseries sum(dt.host.availability)
```

**Example 2**

```dql
timeseries avg(dt.host.cpu.idle, rollup: avg, default: 0, rate: 10m)
```

**Example 3**

```dql
timeseries min(dt.host.cpu.iowait, default: -1), by: dt.entity.host
```

**Example 4**

```dql
timeseries max(dt.host.cpu.iowait, default: -1), by: dt.entity.host
```

**Example 5**

```dql
timeseries count(dt.host.cpu.load), by: dt.entity.host
```

**Example 6**

```dql
timeseries p99=percentile(dt.service.request.response_time, 99),
by:{dt.entity.service}
| limit 5
```

**Example 7**

```dql
timeseries rank=percentRank(dt.service.request.response_time, 70000),
// The upper value should use the same unit as the metric.
// The dt.service.request.response_time metric is reported in microseconds.
// 70000 means 70000 microseconds (us) or 70 milliseconds (ms).
by:{dt.entity.service}
| limit 5
```

**Example 8**

```dql
timeseries countDistinct(dt.frontend.user.active.estimated_count)
```

**Example 9**

```dql
timeseries min(dt.host.cpu.load), start(), end()
```

**Aggregating multiple timeseries**

Multiple timeseries can be aggregated using the `summarize` command with an iterative expression in the aggregation function. The `min`, `max`, `sum` and `avg` aggregation functions support iterative expressions.

**Example**

This example shows how to use the aggregation functions with iterative expressions.

```dql
timeseries usage=avg(dt.host.cpu.usage), by: dt.entity.host
| fieldsAdd entityName(dt.entity.host)
| filter dt.entity.host.name == "EasyTrade"
| summarize usage=avg(usage[]), by:{timeframe, interval}
```

**Percentile aggregation**

When used with the `timeseries` command, the `percentile` aggregation returns an estimated percentile. The estimates are not guaranteed to be exact but are accurate to ~2.2%. For example, if the estimated 90th percentile is 679 ms, then the exact, actual 90th percentile is between 664 - 693 ms.

In exceptional circumstances, a higher error guarantee may be necessary to optimize for exceptionally skewed distributions.
Two metrics support `timeseries percentile` without a `rollup` parameter:

- `dt.service.request.response_time`
- `dt.service.request.service_mesh.response_time`

All other metrics must use the `rollup` parameter, for example, to calculate the 90th percentile average CPU usage:

```dql
timeseries percentile(dt.host.cpu.usage, 90, rollup:avg)
```

When you use the percentile function for buckets from histograms ingested via OTLP or from Prometheus:

- It isn't guaranteed to align with the PromQL implementation.
- Percentile estimates cannot be smaller than `float.MIN_VALUE` or larger than `float.MAX_VALUE`.

**Default value for empty time slots**

The `timeseries` command produces homogenous time series of aggregated data: all series have identical start and end timestamps, time interval and number of elements. If data is missing for a particular time slot, it is filled with `null`. Specifying a `default` parameter fills empty time slots with the `default` parameter value instead of `null`.

**Nonempty parameter**

The `timeseries` command might not return any data. This can be a challenge when combining two metrics—for example, when calculating the percentage of all HTTP responses that are HTTP 503 responses. If the `timeseries` command returns no records (no HTTP 503 responses were found), the expected result is `0%`, but the actual result is empty, because, the default value of a `nonempty` parameter is `false`.

**Example 1**

```dql
timeseries http_503=sum(http_requests),
filter:{code==503}
| join on:interval, [timeseries http_total=sum(http_requests)], fields:{http_total}
| fieldsAdd ratio=http_503[]/http_total[]*100
```

Query result:

| http_503 | http_total | ratio |
| --- | --- | --- |
| No records | No records | No records |

**Example 2**

To achieve the desired result, you can combine the `nonempty` and `default` parameters.

```dql
timeseries http_503=sum(http_requests, default:0), filter:{code==503}, nonempty:true
| join on:interval, [timeseries http_total=sum(http_requests)], fields:{http_total}
| fieldsadd ratio=http_503[]/http_total[]*100
```

Query result:

| … | http_503 | http_total | ratio |
| --- | --- | --- | --- |
| … | `[0,0,0,0]` | `[1,5,2,4]` | `[0,0,0,0]` |

**Rate normalization**

The `rate` parameter divides the aggregated timeseries by the interval to normalize the timeseries to the selected specified duration. For instance, if `timeseries sum(dt.requests.failed)` returns `[300,300,600,900]` with a `5m` interval, then `timeseries sum(dt.requests.failed, rate:1s)` would return `[1,1,2,3]`.

**Join behavior (union parameter)**

The `union` parameter controls the way multiple series are combined when series are absent from one or more columns. The default is `union:false` meaning only series that are present on all columns are returned (equivalent to an intersection of the results, or SQL's `INNER JOIN`). Specifying `union:true` results in all matching series with possibly empty columns (equivalent to an union of the results, or SQL's `OUTER JOIN`).

For example, assuming two metrics `dt.requests.failed` and `dt.requests.success` and 3 hosts,

Results of `timeseries failed=sum(dt.requests.failed), by:host`

| host | failed |
| --- | --- |
| `HOST-1` | `[1,1,1,1]` |
| `HOST-2` | `[2,2,2,2]` |

Results of `timeseries success=sum(dt.requests.success), by:host`

| host | success |
| --- | --- |
| `HOST-2` | `[20,20,20,20]` |
| `HOST-3` | `[30,30,30,30]` |

Results of `timeseries failed=sum(dt.requests.failed), success=sum(dt.requests.success), by:host`

| host | failed | success |
| --- | --- | --- |
| `HOST-2` | `[2,2,2,2]` | `[20,20,20,20]` |

Results of `timeseries failed=sum(dt.requests.failed), success=sum(dt.requests.success), by:host, union:true`

| host | failed | success |
| --- | --- | --- |
| `HOST-1` | `[1,1,1,1]` | `[null,null,null,null]` |
| `HOST-2` | `[2,2,2,2]` | `[20,20,20,20]` |
| `HOST-3` | `[null,null,null,null]` | `[30,30,30,30]` |

**Time interval**

The `timeseries` command automatically calculates an appropriate time interval derived from the query timeframe. The timeframe is divided into time slots of identical time intervals, and data is then rolled up into each of these time slots so that the number of points per time series is suitable for graphing. For instance, to graph a metric over a 1-day timeframe, it is more manageable to use 10-minute interval data (144 points) than 1-minute interval data (1,440 points).

You can influence the calculated time interval by specifying either a custom `interval` parameter or, via the `bins` parameter, the desired number of time slots.

**Interval and bins parameters**

The `interval` and `bins` parameters are exclusive. Both parameters are optional.

> **Note:**
>
> The actual time interval, whether specified via `bins` or `interval` parameter, is adjusted to meet the following conditions:
>
> - It matches a well-known interval: 1, 2, 3, 5, 10, 15, or 30 minutes; 1, 2, 3, 4, 6, 8, 12, or 24 hours; or any multiple of 24 hours up to 30 days.
> - The resulting number of time slots does not exceed the maximum number of elements per series (1,500).

To further ensure a consistent time series result, the time slots are aligned to the next midnight in the specified timezone. Because of this alignment, the returned timeframe will always be equal to or larger than the originally requested one—the start time may shift earlier and the end time later to accommodate complete time slots at both ends.

Assuming a query with specified timeframe `July 14 10:00 – July 16 10:00` and time interval of `5h`. `5h` isn't in the list of well-known intervals, so the command selects 6h instead. The anchor point from which the bin alignment is done is the next midnight in the user's timezone, i.e., `July 17, 00:00`. From the anchor point the nearest full interval offset later than the specified query end is selected as new query end: `July 16, 12:00`. Finally, the first full interval offset that falls before the original query start becomes the new query start: `July 14, 06:00`.

**Rollup**

Data points are aggregated across time into time slots to deal with potentially large amounts of data. For instance, a day's data is combined into 10-minute time slots. This aggregation is called a `rollup` and happens in every `timeseries` query.

The aggregation function used to combine the data is dependent on the function used in the aggregation. For instance, assuming a metric with a `host` dimension, `timeseries min(dt.host.cpu.usage)` combines data into time slots using the `min` function for each time slot and each host, and then aggregates using the `min` function again across all hosts within each time slot, effectively performing a min of the min as expected.

**Example**

The `rollup` parameter can be used if it's necessary to specify a time aggregation function independently from the main aggregation, such as the average of the sums in the following example.

```dql
timeseries failed = avg(dt.requests.failed, rollup:sum)
```

The `rollup` parameter supports the following functions: `min`, `max`, `sum`, `avg`, and `total`.

**Shift parameter**

Timeseries `shift` parameter allows to compare two different timeframes for a metric series.

The `shift` parameter shifts the timeframe specified in the query parameters and maps the resulting data points to timestamps from the original timeframe.

A positive argument shifts the timeframe into the future; a negative argument shifts the timeframe into the past.

For example, a timeframe from March 12, 2021 13:00 CET to 15:00 CET and a time shift of -1d (one day into the past) will result in
the data points being queried for the timeframe from March 11, 2021 13:00 CET to 15:00 CET. Timestamps in the response will be aligned to the original timeframe. For example, the data point with a timestamp of March 11, 2021 13:30 CET will be returned as March 12, 2021 13:30 CET.

**Example**

In this example, we compare two timeframes.

```dql
timeseries avail=avg(dt.host.disk.avail), by:{dt.entity.host}, from:-24h
| append [
      timeseries avail.7d=avg(dt.host.disk.avail), by:{dt.entity.host}, shift:-7d
    ]
```

### metrics (DQL metric command)

The `metrics` command retrieves metric series, which can be used for exploring metric keys, dimension keys, and values. You can't use it for charting or calculations, as neither timestamp nor timeseries values are returned. For such use cases, we recommend that you use the `timeseries` command instead.

The timeframe of `metrics` is limited to the last ten days. We recommend filtering the results, as there's a limit to the number of series that can be scanned.

**Syntax**

`metrics [, bucket: bucket, …] [, from] [, to] [, timeframe]`

**Parameters**

| Parameter | Type | Description | Required |
| --- | --- | --- | --- |
| bucket | `string` (bucket name or pattern) | A bucket (name or pattern) to retrieve data from. | (Optional) |
| from | `timestamp`, `duration`, `string` | The start of the timeframe (if no explicit timeframe is specified). A duration is interpreted as an offset from `now()`. | (Optional) |
| to | `timestamp`, `duration`, `string` | The end of the timeframe (if no explicit timeframe is specified). A duration is interpreted as an offset from `now()`. | (Optional) |
| timeframe | `timestamp`, `string` | The desired timeframe (if not specified, global timeframe is used). | (Optional) |

**Limits**

The `metrics` command is intended for exploratory queries and is subject to the following limits:

- time range — up to the last 10 days
- series count — limited to `100,000` metric series per query

Use the `timeseries` command to query actual time series data for further analysis.

**Basic examples**

**Example 1: Query metric data**

This example shows how to use the `metrics` command in its simplest form.

```dql
metrics
```

**Example 2: Obtain metric keys**

In this example, we obtain a list of metric keys that are sent by a specific host.

```dql
metrics
| filter dt.entity.host == "HOST-6DF6DE092963F2AB"
| dedup metric.key
```

**Permissions**

You need the corresponding `storage:metrics:read` and `storage:buckets:read` permissions to read metrics data using the `timeseries` and `metrics` commands. For details, see [Permissions in Grail](https://docs.dynatrace.com/docs/platform/grail/organize-data/assign-permissions-in-grail#grail-permissions-table).

**Timeframe filtering behavior**

When using the `from`, `to`, or `timeframe` parameters to filter metric data, it's important to understand how the command determines which metric series to return. Metric queries use efficient storage groupings to decide which series are relevant to the requested time range. This means that the relevance of a series is determined at a coarse time window, not per individual data point. If a series has any data in a broader window that overlaps the requested timeframe, the series is considered relevant and may appear in the result even when its individual data points don't fall within the exact query time range.

Use the `timeseries` command to get data points strictly within the specified timeframe for more precise analysis.

## DQL filter and search commands

*Source: https://docs.dynatrace.com/docs/platform/grail/dynatrace-query-language/commands/filtering-commands*

### dedup (DQL filter and search command)

Removes duplicates from a list of records.

You can use multiple field names or expressions for deduplication. The output of the `dedup` command will have the same number of records as there are unique combinations in the given fields or expressions.

The original order of the records is not preserved. Therefore, by default the sequence of records that are chosen during deduplication is random. If you want to pick a particular record out of the duplicates, you can use the sort parameter.

The count of records following the `dedup` command will be identical to the count of records following the `summarize` command. The `summarize` command groups together records with the same values for a given field and aggregates them, whereas `dedup` removes duplicate values from a list of records.

**Syntax**

`dedup expr, [expr...], [sort:expr [asc|desc], [....expr [asc|desc]]]`

**Basic examples**

**Example 1: Show all locations**

In the following example, the input for the `dedup` command are records that show the number of bookings and their locations historically. The `dedup` command removes duplicate records based on the field location and keeps a random record per unique location.

```dql
data record(timestamp = 1, location = "Vienna", bookings = 1254),
     record(timestamp = 1, location = "London", bookings = 4564),
     record(timestamp = 2, location = "Vienna", bookings = 1457),
     record(timestamp = 2, location = "London", bookings = 8741),
     record(timestamp = 3, location = "Vienna", bookings = 1654)
| dedup location
```

Query result:

| timestamp | location | bookings |
| --- | --- | --- |
| `1` | `London` | `4,564` |
| `1` | `Vienna` | `1,254` |

**Example 2: Bookings per location**

In the following example, the input for the `dedup` command are records that show the number of bookings and their locations historically. The `dedup` command removes duplicate records based on the field location and for each location keeps the record with the latest timestamp.

```dql
data record(timestamp = 1, location = "Vienna", bookings = 1254),
     record(timestamp = 1, location = "London", bookings = 4564),
     record(timestamp = 2, location = "Vienna", bookings = 1457),
     record(timestamp = 2, location = "London", bookings = 8741),
     record(timestamp = 3, location = "Vienna", bookings = 1654)
| dedup location, sort: { timestamp desc }
```

Query result:

| timestamp | location | bookings |
| --- | --- | --- |
| `2` | `London` | `8,741` |
| `3` | `Vienna` | `1,654` |

**Example 3: Bookings over time**

In the following example, the input for the `dedup` command are records that show the number of bookings and their locations historically. The `dedup` command removes duplicate records based on the fields timestamp and location and per unique combination keeps the record with the largest value in the bookings field.

```dql
data record(timestamp = 1, location = "Vienna", bookings = 1254),
     record(timestamp = 1, location = "London", bookings = 4553),
     record(timestamp = 1, location = "London", bookings = 4564),
     record(timestamp = 2, location = "Vienna", bookings = 1451),
     record(timestamp = 2, location = "Vienna", bookings = 1457),
     record(timestamp = 2, location = "London", bookings = 8741)
| dedup { timestamp, location }, sort: { bookings desc }
```

Query result:

| timestamp | location | bookings |
| --- | --- | --- |
| `1` | `London` | `4,564` |
| `1` | `Vienna` | `1,254` |
| `2` | `London` | `8,741` |
| `2` | `Vienna` | `1,457` |

**Practical example**

**Example: List currently open vulnerabilities**

The following example shows the currently open vulnerabilities. Because vulnerabilities are stored as snapshot, the `dedup` command is used to retrieve the most recent snapshot of a vulnerability.

```dql
fetch security.events
| filter event.provider == "Dynatrace"
| filter event.type == "VULNERABILITY_STATE_REPORT_EVENT"
| filter event.level== "VULNERABILITY"
| filter vulnerability.resolution.status == "OPEN"
| filter vulnerability.mute.status != "MUTED"
| dedup vulnerability.display_id, sort: { timestamp desc }
```

### filter (DQL filter and search command)

Reduces the number of records in a list by keeping only those records that match the specified condition.

**Syntax**

`filter condition [, input]`

**Basic examples**

**Example 1: Filter on one condition**

The following query uses the `filter` command to filter on the field `event`.

```dql
data record(event = "search failed", prodId = 5, qty = 6, host = "A"),
     record(event = "product found", prodId = 3, qty = 3, host = "A"),
     record(event = "search failed", prodId = 4, qty = 7, host = "B"),
     record(event = "search failed", prodId = 2, qty = 7, host = "C")
| filter event == "search failed"
```

Query result:

| event | prodId | qty | host |
| --- | --- | --- | --- |
| `search failed` | `5` | `6` | `A` |
| `search failed` | `4` | `7` | `B` |
| `search failed` | `2` | `7` | `C` |

**Example 2: Filter on multiple conditions**

The following query uses the `filter` command to filter records based on evaluating multiple conditions.
`Logical operators` connect the conditions.

```dql
data record(event = "search failed", prodId = 5, qty = 6, host = "A"),
     record(event = "product found", prodId = 3, qty = 3, host = "A"),
     record(event = "search failed", prodId = 4, qty = 7, host = "B"),
     record(event = "search failed", prodId = 2, qty = 7, host = "C")
| filter in(host, array("B", "C")) or prodId == 3
```

Query result:

| event | prodId | qty | host |
| --- | --- | --- | --- |
| `product found` | `3` | `3` | `A` |
| `search failed` | `4` | `7` | `B` |
| `search failed` | `2` | `7` | `C` |

**Practical example**

**Example: Filter for critical logs**

The following example uses the `fetch` command to load data from logs.
The `filter` command keeps only error records containing the string `failed` in the `content` field.

```dql
fetch logs
| filter loglevel == "ERROR" and matchesPhrase(content, "failed")
```

### filterOut (DQL filter and search command)

Removes records that match a specific condition.

> **Note:**
>
> The `filterOut` command only removes records where the condition evaluates to `true`. If the condition evaluates to `null` (or to any non-`boolean` data type), the record is kept.
>
> This means that `filterOut x` and `filter not x` behave differently:
>
> - `filterOut x` keeps records where `x` is `null`.
> - `filter not x` removes records where `x` is `null`.

**Syntax**

`filterOut condition [, input]`

**Basic examples**

**Example 1: Filter out by one condition**

The following query uses the `filterOut` command to remove records based on the field `event`.

```dql
data record(event = "search failed", prodId = 5, qty = 6, host = "A"),
     record(event = "product found", prodId = 3, qty = 3, host = "A"),
     record(event = "search failed", prodId = 4, qty = 7, host = "B"),
     record(event = "search failed", prodId = 2, qty = 7, host = "C")
| filterOut event == "product found"
```

Query result:

| event | prodId | qty | host |
| --- | --- | --- | --- |
| `search failed` | `5` | `6` | `A` |
| `search failed` | `4` | `7` | `B` |
| `search failed` | `2` | `7` | `C` |

**Example 2: Filter out by multiple conditions**

The following query uses the `filterOut` command to remove records based on evaluating multiple conditions.
`Logical operators` connect the conditions.

```dql
data record(event = "search failed", prodId = 5, qty = 6, host = "A"),
     record(event = "product found", prodId = 3, qty = 3, host = "A"),
     record(event = "search failed", prodId = 4, qty = 7, host = "B"),
     record(event = "search failed", prodId = 2, qty = 7, host = "C")
| filterOut host == "A" and qty > 3 or prodId == 4
```

Query result:

| event | prodId | qty | host |
| --- | --- | --- | --- |
| `product found` | `3` | `3` | `A` |
| `search failed` | `2` | `7` | `C` |

**Practical example**

**Example: Filter out informational logs**

The following example uses the `fetch` command to load data from logs.
The `filterOut` command removes records with a `loglevel` value of `NONE` or `INFO`.

```dql
fetch logs
| filterOut loglevel == "NONE" or loglevel == "INFO"
```

### search (DQL filter and search command)

Searches for records that match the specified search condition.

The `search` command works like a search bar in DQL and allows you to explore your data with simple DQL queries. It filters the input data and keeps only those records that match the specified search condition. You can apply the command directly after the starting command - for example, `fetch` - or later in the query. With the `search` command, you can choose between searching across all fields of the records or within specific fields.
The `search` command performs a case-insensitive string matching.

**Syntax**

`search condition`

**Parameters**

| Parameter | Type | Description | Required |
| --- | --- | --- | --- |
| condition | search condition | The condition all records have to fulfill. | (Required) |

**Basic examples**

**Example 1: Search logs**

Here is an example of using the `search` command to find a particular keyword in your logs.

```dql
fetch logs
| search "nullpointer"
```

**Search terms and pattern matching**

The `search` command uses token-based string matching to find the search terms in your data (similar to the `matchesPhrase()` function).

You can use a string literal `"term"` as the search condition to search for a term in all fields of the record. If you want to search for a term in a particular field, use the `~` operator within the search condition. The syntax of the `~` operator is `field ~ "term"`. You can use a field identifier of a root-level field on the left side of the `~` operator. Search terms on the right side of the `~` operator are case-insensitive and must be string literals.

The `search` command also supports string matching using wildcards. To match any sequence of zero or more characters in a token, you can use a `*` character anywhere in the search term. A pattern supports a maximum of 64 wildcard characters. Consecutive wildcards (for example, `**`) aren't supported.

**Example 2: Simple search conditions**

The following examples illustrate the use of search terms and patterns within the search condition in the `search` command.

```dql
data record(id = 1, content = "Setting up page /Transaction-Error/", loglevel = "INFO"),
     record(id = 2, content = "/tmp/batch.go [51]: Queue full", loglevel = "ERROR"),
     record(id = 3, content = "Failed to get pod status.", loglevel = "WARN")
| search "error" // matches records 1,2
```

Query result:

| id | content | loglevel |
| --- | --- | --- |
| `1` | `Setting up page /Transaction-Error/` | `INFO` |
| `2` | `/tmp/batch.go [51]: Queue full` | `ERROR` |

```dql
data record(id = 1, content = "Setting up page /Transaction-Error/", loglevel = "INFO"),
     record(id = 2, content = "/tmp/batch.go [51]: Queue full", loglevel = "ERROR"),
     record(id = 3, content = "Failed to get pod status.", loglevel = "WARN")
| search content ~ "error" // matches record 1
```

Query result:

| id | content | loglevel |
| --- | --- | --- |
| `1` | `Setting up page /Transaction-Error/` | `INFO` |

```dql
data record(id = 1, content = "Setting up page /Transaction-Error/", loglevel = "INFO"),
     record(id = 2, content = "/tmp/batch.go [51]: Queue full", loglevel = "ERROR"),
     record(id = 3, content = "Failed to get pod status.", loglevel = "WARN")
| search "err*" // matches records 1,2
```

Query result:

| id | content | loglevel |
| --- | --- | --- |
| `1` | `Setting up page /Transaction-Error/` | `INFO` |
| `2` | `/tmp/batch.go [51]: Queue full` | `ERROR` |

**Example 3: Refine your search by specifying fields and using additional filters**

The following example fetches all logs and filters the result to include AWS specific logs only. The `search` command finds logs, which include the term `error` in the content field.

```dql
fetch logs
| filter in(aws.region, "us-east-1", "eu-west-1")
| search content ~ "error"
```

**Example 4: Aggregate and visualize the search result**

You can combine the search command with other DQL commands to perform more complex queries. The following example helps you to aggregate and visualize the search result.

```dql
fetch logs
| search content ~ "*timeout"
| summarize timeouts = count(), by:loglevel
| sort timeouts desc
```

**Multiple search terms and conditions**

Multiple search terms can be combined using `and` and `or` operators in the search condition. Within the search condition, you can also combine string matching of search terms with the standard comparison operators (`==`, `!=`, `<=` , `<`, `>`, `>=`). Note that string values are case-sensitive for those operators.

**Example 5: Multi-conditional search**

In the following example multiple conditions are combined using the `and` operator.

```dql
data record(id = 1, url = "/cart/view", status = 200),
     record(id = 2, url = "/cart/checkout", status = 429),
     record(id = 3, url = "/index", status = 200)
| search "cart" and status >= 400
```

Query result:

| id | url | status |
| --- | --- | --- |
| `2` | `/cart/checkout` | `429` |

**String matching with non-string data types**

In the case of numeric (`long`, `double`), `ip`, and `uid` field values, the `search` command finds a match where the search term is equal to the string representation of the field value. Search terms with wildcards don't produce a match for these data types.

For fields containing nested records, the `search` command matches the search term against field names and values within the nested record. In the case of arrays, the `search` command matches the search term against element values within the array. Records and arrays can be nested on multiple levels.

**Example 6: Searching in different data types**

The following examples demonstrate matching of search terms against different data types.

```dql
data record(id = 1, action = "login", error = 404),
     record(id = 2, action =" logout", elements = record(login = "OK")),
     record(id = 3, action = "timeout", elements = array(record(login = "OK", ip = ip("10.0.0.10")),
                                                         record(error = "IOException")))
| search "login" // matches records 1,2,3
```

Query result:

| id | action | error | elements |
| --- | --- | --- | --- |
| `1` | `login` | `404` | |
| `2` | `logout` | | **login:** `OK` |
| `3` | `timeout` | | [**login:** `OK` **ip:** `10.0.0.10`, **error:** `IOException`] |

```dql
data record(id = 1, action = "login", error = 404),
     record(id = 2, action =" logout", elements = record(login = "OK")),
     record(id = 3, action = "timeout", elements = array(record(login = "OK", ip = ip("10.0.0.10")),
                                                         record(error = "IOException")))
| search "elements" // no match (field names are matched only in nested records)
```

Query result:

| id | action | error | elements |
| --- | --- | --- | --- |
| | | | |

```dql
data record(id = 1, action = "login", error = 404),
     record(id = 2, action =" logout", elements = record(login = "OK")),
     record(id = 3, action = "timeout", elements = array(record(login = "OK", ip = ip("10.0.0.10")),
                                                         record(error = "IOException")))
| search elements ~ "IOException" // matches record 3
```

Query result:

| id | action | error | elements |
| --- | --- | --- | --- |
| `3` | `timeout` | | [**login:** `OK` **ip:** `10.0.0.10`, **error:** `IOException`] |

```dql
data record(id = 1, action = "login", error = 404),
     record(id = 2, action =" logout", elements = record(login = "OK")),
     record(id = 3, action = "timeout", elements = array(record(login = "OK", ip = ip("10.0.0.10")),
                                                         record(error = "IOException")))
| search "404" // matches record 1
```

Query result:

| id | action | error | elements |
| --- | --- | --- | --- |
| `1` | `login` | `404` | |

```dql
data record(id = 1, action = "login", error = 404),
     record(id = 2, action =" logout", elements = record(login = "OK")),
     record(id = 3, action = "timeout", elements = array(record(login = "OK", ip = ip("10.0.0.10")),
                                                         record(error = "IOException")))
| search "10.0.0.10" // matches record 3
```

Query result:

| id | action | error | elements |
| --- | --- | --- | --- |
| `3` | `timeout` | | [**login:** `OK` **ip:** `10.0.0.10`, **error:** `IOException`] |

**Example 7: Deep search in array of nested records**

In the following example we search for a particular keyword in the `span.events` field, which represents a collection of events stored as an array of nested records.

```dql
fetch spans
| search span.events ~ "exception"
```

**Best practices and limitations**

Specify the field identifier in your search expression (`field ~ "keyword"`) if you know in which field the relevant search string can be present. Otherwise, perform your search over all fields in the record.

It is best to apply the `search` command right after the starting command, such as `fetch`, and, optionally, some prefiltering. Between the starting command and the `search` command, you can use the following commands: `filter`, `filterOut`, `fieldsKeep`, `fieldsRemove`, `fieldsRename`, `limit`, and `append`.

For regular filtering or advanced conditions not supported by the search condition syntax, use the generic `filter` command instead or a combination of `search` and `filter` commands.

## DQL selection and modification commands

*Source: https://docs.dynatrace.com/docs/platform/grail/dynatrace-query-language/commands/selection-and-modification-commands*

### fields (DQL selection and modification command)

Keeps only the specified fields.

The `fields` command also ensures that the order of the fields in the output of the command aligns with the order of the fields specified as parameters of the command. Notably, the `fields` command creates a new field if a specified field is not present in the result generated by the previous pipeline stage.

**Syntax**

`fields fieldName [= Expression] [, ...]`

**Basic examples**

**Example 1: Keep only selected fields and order them**

The following query uses the `fields` command to keep only the fields `event`, `k8s.pod.name`, and `status` in the query result.

```dql
data record(event = "failed to find product",
            status = "NONE",
            dt.entity.process_group = "PROCESS_GROUP-01A48F48FA09FE4A",
            k8s.namespace.name = "unguard",
            k8s.pod.name = "unguard-user-simulator-28334535-tqqxt")
| fields event, k8s.pod.name, status
```

Query result:

| event | k8s.pod.name | status |
| --- | --- | --- |
| `failed to find product` | `unguard-user-simulator-28334535-tqqxt` | `NONE` |

Note that the order of the fields in the query result matches the order of the parameters of the `fields` command.

**Example 2: Rename existing fields and add new fields using expressions**

The following query uses the `fields` command to rename the field `dt.entity.process_group` and create two new fields based on the given expressions. The `fields` command removes all other fields from the query result.

```dql
data record(event = "failed to find product",
            dt.entity.process_group = "PROCESS_GROUP-01A48F48FA09FE4A",
            k8s.namespace.name = "unguard",
            k8s.pod.uid = "d3e93267-e7f9-4a2d-b5df-dc2ac226a7ce",
            status = "NONE")
| fields concat(status, ": ", event),
         process_group = dt.entity.process_group,
         uid = upper(k8s.pod.uid)
```

Query result:

| concat(status, ": ", event) | process_group | uid |
| --- | --- | --- |
| `NONE: failed to find product` | `PROCESS_GROUP-01A48F48FA09FE4A` | `D3E93267-E7F9-4A2D-B5DF-DC2AC226A7CE` |

Note that the expression `concat(status, ": ", event)` is also used as a field name in the query result since the `fields` command doesn't define an alias for this field.

**Practical example**

**Example: Fetch selected fields from logs**

The following query uses the `fetch` command to load the data from `logs`. By default, the query result includes all fields of the fetched data object. The `fields` command in the query below keeps only the fields listed as its parameters in the query result. In this example, the `fields` command also converts the `loglevel` field to lowercase by the DQL `lower` function and renames it to `severity`.

```dql
fetch logs
| fields timestamp, severity = lower(loglevel), content
```

### fieldsAdd (DQL selection and modification command)

Evaluates an expression and appends or replaces a field.

**Syntax**

`fieldsAdd fieldName [= Expression] [, ...]`

**Basic examples**

**Example 1: Add a field with an expression**

The following query adds the new field `uid` based on the expression `upper(k8s.pod.uid)`.

```dql
data record(
  event = "failed to find product",
  k8s.pod.uid = "d3e93267-e7f9-4a2d-b5df-dc2ac226a7ce",
  status = "NONE"
)
| fieldsAdd uid = upper(k8s.pod.uid)
```

Query result:

| event | k8s.pod.uid | status | uid |
| --- | --- | --- | --- |
| `failed to find product` | `d3e93267-e7f9-4a2d-b5df-dc2ac226a7ce` | `NONE` | `D3E93267-E7F9-4A2D-B5DF-DC2AC226A7CE` |

**Example 2: Add a field conditionally**

The following query adds the new field `severity` based on evaluating the expression with the `if` function.

```dql
data record(
  event = "failed to find product",
  dt.entity.process_group = "PROCESS_GROUP-01A48F48FA09FE4A",
  status = "NONE"
)
| fieldsAdd severity = if(status == "NONE", "INFO", else: status)
```

Query result:

| event | dt.entity.process_group | status | severity |
| --- | --- | --- | --- |
| `failed to find product` | `PROCESS_GROUP-01A48F48FA09FE4A` | `NONE` | `INFO` |

**Example 3: Add a field based on alternative conditions**

The following query adds a new field based on an alternative condition.
For every alternative condition, you need a separate `fieldsAdd` command.
In the first `fieldsAdd` command, you don't need to set the else parameter in the if expression.
For every subsequent `fieldsAdd` command, you must set the added field in the else parameter.

```dql
data record(type = "event", count = 4, month = 3),
     record(type = "event", count = 3, month = 5),
     record(type = "event", count = 6, month = 9)
| fieldsAdd quarter = if(month >= 1 and month <=3, "Q1")
| fieldsAdd quarter = if(month >= 4 and month <= 6, "Q2", else:quarter)
| fieldsAdd quarter = if(month >= 7 and month <= 9, "Q3", else: quarter)
| fieldsAdd quarter = if(month >= 10 and month <= 12, "Q4", else:quarter)
```

Query result:

| type | count | month | quarter |
| --- | --- | --- | --- |
| `event` | `4` | `3` | `Q1` |
| `event` | `3` | `5` | `Q2` |
| `event` | `6` | `9` | `Q3` |

**Practical example**

**Example: Add a field for logs**

The following example adds the new field `severity` based on the expression `lower(loglevel)`.

```dql
fetch logs
| fieldsAdd severity = lower(loglevel)
```

> **Important - Added fields override existing fields:**
>
> In case of identical field names, added fields override the existing fields in the processing stream. When two identical field names are specified in the DQL statement, a warning "The field `<fieldName>` overrides an existing field." is returned.

### fieldsKeep (DQL selection and modification command)

Keeps the selected fields. Contrary to the `fields` command, no new field is created in case it is not present on the record.

**Syntax**

`fieldsKeep fieldNameOrPattern [,...]`

**Basic examples**

**Example: Keep fields by field name**

The following example keeps the fields `event` and `status` in the query result.

```dql
data record(
  event = "failed to find product",
  dt.entity.host = "HOST-6DF6DE092963F",
  dt.entity.process_group = "PROCESS_GROUP-01A48F48FA09FE4A",
  k8s.namespace.name = "unguard",
  k8s.pod.name = "unguard-user-simulator-28334535-tqqxt",
  k8s.pod.uid = "d3e93267-e7f9-4a2d-b5df-dc2ac226a7ce",
  status = "NONE"
)
| fieldsKeep event, status
```

Query result:

| event | status |
| --- | --- |
| `failed to find product` | `NONE` |

**Working with string patterns**

The `fieldsKeep` command supports string patterns using wildcards for referencing more than one field. To match any sequence of zero or more characters in the field name, you can use a `*` character anywhere in the string pattern.

**Wildcard limits**

A pattern supports a maximum of 64 wildcard characters. Consecutive wildcards (for example, `**`) aren't supported.

**Example: Keep fields by pattern**

The following example keeps the fields where the field name starts with `dt.entity.` in the query result.

```dql
data record(
  event = "failed to find product",
  dt.entity.host = "HOST-6DF6DE092963F",
  dt.entity.process_group = "PROCESS_GROUP-01A48F48FA09FE4A",
  k8s.namespace.name = "unguard",
  k8s.pod.name = "unguard-user-simulator-28334535-tqqxt",
  k8s.pod.uid = "d3e93267-e7f9-4a2d-b5df-dc2ac226a7ce",
  status = "NONE"
)
| fieldsKeep event, "dt.entity.*"
```

Query result:

| event | dt.entity.host | dt.entity.process_group |
| --- | --- | --- |
| `failed to find product` | `HOST-6DF6DE092963F` | `PROCESS_GROUP-01A48F48FA09FE4A` |

**Practical example**

**Example: Keep selected fields for logs**

The following example fetches logs and keeps the `timestamp`, `content`, and all fields whose name starts with `dt.entity`.

```dql
fetch logs
| fieldsKeep timestamp, content, "dt.entity.*"
```

### fieldsRemove (DQL selection and modification command)

Removes fields from the result.

**Syntax**

`| fieldsRemove fieldNameOrPattern [,...]`

**Basic example**

**Example: Remove fields by name**

The following example removes the fields `k8s.namespace.name`, `k8s.pod.name`, and `k8s.pod.uid` from the query result.

```dql
data record(
  event = "failed to find product",
  dt.entity.host = "HOST-6DF6DE092963F",
  dt.entity.process_group = "PROCESS_GROUP-01A48F48FA09FE4A",
  k8s.namespace.name = "unguard",
  k8s.pod.name = "unguard-user-simulator-28334535-tqqxt",
  k8s.pod.uid = "d3e93267-e7f9-4a2d-b5df-dc2ac226a7ce",
  status = "NONE"
)
| fieldsRemove k8s.namespace.name, k8s.pod.name, k8s.pod.uid
```

Query result:

| event | dt.entity.host | dt.entity.process_group | status |
| --- | --- | --- | --- |
| `failed to find product` | `HOST-6DF6DE092963F` | `PROCESS_GROUP-01A48F48FA09FE4A` | `NONE` |

**Practical examples**

**Example: Remove field from logs**

The following example uses the `fieldsAdd` command to generate a new field called `severity`. The `fieldsRemove` command removes the original `loglevel` field because it is duplicate information.

```dql
fetch logs
| fieldsAdd severity = lower(loglevel)
| fieldsRemove loglevel
```

**Working with string patterns**

The `fieldRemove` command supports string patterns using wildcards for referencing more than one field. To match any sequence of zero or more characters in the field name, you can use a `*` character anywhere in the string pattern.

**Wildcard limits**

A pattern supports a maximum of 64 wildcard characters. Consecutive wildcards (for example, `**`) aren't supported.

**Example: Remove log fields by pattern**

The following example uses the `fieldsAdd` command to generate a new field called `severity`.
The `fieldsRemove` command removes the field `loglevel` and all fields where the name starts with `k8s.cluster.`.

```dql
fetch logs
| fieldsAdd severity = lower(loglevel)
| fieldsRemove loglevel, "k8s.cluster.*"
```

### fieldsRename (DQL selection and modification command)

Renames a field.

**Syntax**

`fieldsRename fieldName = originalName, [,...]`

**Basic example**

**Example: Rename selected fields**

The following example renames the fields `dt.entity.host` and `dt.entity.process_group`.

```dql
data record(
  event = "failed to find product",
  dt.entity.process_group = "PROCESS_GROUP-01A48F48FA09FE4A",
  dt.entity.host = "HOST-6DF6DE092963F",
  status = "NONE"
)
| fieldsRename host = dt.entity.host, `Process Group` = dt.entity.process_group
```

Query result:

| event | Process Group | host | status |
| --- | --- | --- | --- |
| `failed to find product` | `PROCESS_GROUP-01A48F48FA09FE4A` | `HOST-6DF6DE092963F` | `NONE` |

**Practical example**

**Example: Rename log fields**

The following example queries logs and renames the fields `loglevel`, `log.source`, and `content`.

```dql
fetch logs
| fieldsRename severity = loglevel, source = log.source, logmessage = content
```

> **Important - Added fields override existing fields:**
>
> In case of identical field names, renamed fields override the existing fields in the processing stream. If two identical field names are specified in the DQL statement, the warning "The field `<fieldName>` overrides an existing field." is returned.

## DQL extraction and parsing commands

*Source: https://docs.dynatrace.com/docs/platform/grail/dynatrace-query-language/commands/extraction-and-parsing-commands*

### parse (DQL extraction and parsing command)

Parses a record field and puts the result(s) into one or more fields as specified in the pattern.

The parse command works in combination with the [Dynatrace Pattern Language](https://docs.dynatrace.com/docs/platform/grail/dynatrace-pattern-language) for parsing strings.

**Syntax**

`parse expression, pattern [, preserveFieldsOnFailure] [, parsingPrerequisite]`

**Parameters**

| Parameter | Type | Description | Required |
| --- | --- | --- | --- |
| expression | string | A field or string expression to parse. | (Required) |
| pattern | | The parse pattern. | (Required) |
| preserveFieldsOnFailure | boolean | Determines if field values should be preserved if parsing fails. When used in OpenPipeline, the value is `true`. | (Optional) |
| parsingPrerequisite | boolean | Determines if record should be parsed. | (Optional) |

**Basic example**

**Example: Parse log content**

The following example parses the `content` field, which shows the content of a log line.
The `parse` command adds the parsed fields to the set of fields of the record.

```dql
data record(content="117.16.75.9--[14/Mar/2016:23:34:25 +0200] GET//setup.php HTTP/1.1 404 474")
| parse content, "IPV4:ip LD HTTPDATE:time ']' LD:text"
```

Query result:

| content | ip | time | text |
| --- | --- | --- | --- |
| `117.16.75.9--[14/Mar/2016:23:34:25 +0200] GET//setup.php HTTP/1.1 404 474` | `117.16.75.9` | `2016-03-14T21:34:25.000Z` | `" GET//setup.php HTTP/1.1 404 474"` |

**Example: Handle parsing failures when overwriting fields**

The following example parses the `content` field preserving existing fields specified in the pattern if parsing fails for the record.

```dql
data record(content = "1,alice,192.168.1.1"),
     record(content = "2,,10.6.24.18", username = "bob"),
     record(content = "3,mallory,192.168.1.3")
| parse content, "( INT:sequence LD:username IPADDR:ip)(fs=',')",
    preserveFieldsOnFailure: true
```

Query result:

| content | sequence | username | ip |
| --- | --- | --- | --- |
| `1,alice,192.168.1.1` | `1` | `alice` | `192.168.1.1` |
| `2,,10.6.24.18` | `null` | `bob` | `null` |
| `3,mallory,192.168.1.3` | `3` | `mallory` | `192.168.1.3` |

**Example: Conditional parsing of log content**

The following example conditionally parses the content field. The `parsingPrerequisite` parameter of the `parse` command determines which records to parse.

```dql
data record(content = "2016-03-14 23:37:07;www.example.com (192.168.0.1)"),
     record(content = "2016-03-14 23:37:06;www.example.com")
| parse content, "TIMESTAMP ';'LD ( '(' IPADDR:server ')' )",
    parsingPrerequisite: contains(content,"(")
```

Query result:

| content | server |
| --- | --- |
| `2016-03-14 23:37:07;www.example.com (192.168.0.1)` | `192.168.0.1` |
| `2016-03-14 23:37:06;www.example.com` | `null` |

**Practical example**

**Example: Apache access logs**

In the following example, the `parse` command extracts all the relevant fields from Apache access logs.

```dql
fetch logs
| filter dt.entity.process_group == "PROCESS_GROUP-628E1D4CAD1B41B9"
| fieldsKeep content
| parse content, """(IPADDR:'http.client_ip' | [! \n]+):host
    ' ' ('-' | NSPACE:ident)
    ' ' ('-' | (DATA{1,8096}:auth >>(' [' HTTPDATE)))
    ' ' '[' HTTPDATE:event_time ']'
    ' ' (('\"' [A-Z-_]+:'http.method' ' ' LD{0,8096}:uri ' ' LD{3,10}:'http.flavor' '\"')
            | DQS:invalid_request
      )
    ' ' LONG:'http.status_code'
    ' ' (LONG:'http.response.content_length' | '-')
    (' ' DQS:referer (' ' DQS:user_agent)?)?"""
| summarize count = count(), by: { http.status_code }
```

> **Important - Added fields override existing fields:**
>
> In case of identical names, fields added by the parse command override the existing fields. When two identical field names are specified in the DQL statement, a warning "The field `<fieldName>` overrides an existing field." is returned.

## DQL ordering commands

*Source: https://docs.dynatrace.com/docs/platform/grail/dynatrace-query-language/commands/ordering-commands*

### limit (DQL ordering command)

Limits the number of returned records.

> **Note:**
>
> If you do not specify the limit, the query renders 1000 results (this limit, by default, is appended as the last line of the query).

You can increase or decrease the limit depending on your needs. Changing the limit has an impact on your DDU consumption and query execution time.

**Syntax**

`limit numberOfQueryRecords`

**Basic example**

**Example: Query three records**

The following query uses the `limit` command to limit the result to three records.

```dql
data record(a = 2),
     record(a = 3),
     record(a = 7),
     record(a = 7),
     record(a = 1)
| limit 3
```

Query result:

| a |
| --- |
| `2` |
| `3` |
| `7` |

**Practical example**

**Example: Query up to five logs**

The following query uses the `fetch` command to load data from `logs`.
Up to one thousand log records are returned by default, but the `limit` command limits the result to five records.

```dql
fetch logs
| limit 5
```

### sort (DQL ordering command)

Sorts the records. When using the `sort` command, the default sorting order is ascending. You can control the order in which your records are displayed by adding `asc` for ascending and `desc` for descending. Sorting is case-sensitive, which means that inputs beginning with capital letters (for example, `K`) are listed before those beginning with lowercase (for example, `d`).

**Syntax**

`sort fieldname [asc | desc][, ...]`

**Basic examples**

**Example 1: Sort result by one field**

The following query uses the `sort` command to sort the result by field `a`.

```dql
data record(a = 2),
     record(a = 3),
     record(a = 7),
     record(a = 7),
     record(a = 1)
| sort a
```

Query result:

| a |
| --- |
| `1` |
| `2` |
| `3` |
| `7` |
| `7` |

**Example 2: Sort result by multiple fields**

The following query uses the `sort` command to sort the result by field `a` descending and field `b` ascending.

```dql
data record(a = 2),
     record(a = 3),
     record(a = 7, b = 2),
     record(a = 7, b = 1),
     record(a = 1)
| sort a desc, b asc
```

Query result:

| a | b |
| --- | --- |
| `7` | `1` |
| `7` | `2` |
| `3` | *null* |
| `2` | *null* |
| `1` | *null* |

**Practical example**

**Example: Sort business events by two fields**

The following query uses the `fetch` command to query business events. The `sort` command sorts the records by `timestamp` descending. If there are records with the same timestamp, they are sorted by `event.type` ascending.

```dql
fetch bizevents
| sort timestamp desc, event.type asc
```

**Sorting heterogeneous data**

Sorting by fields with heterogeneous data sorts the records primarily based on the data type of the field in each record in the following ascending order: `boolean`, `long` and `double`, `binary`, `string`, `timestamp`, `duration`, `timeframe`, `uid`, `ip`, `array`, `record`. `Long` and `double` are considered equivalent in the sorting by data type. This also means that for equal numeric (`long` or `double`) values the order of the records in the input is preserved in the output of the `sort` command.

**Example: Sort results by one field containing heterogeneous data**

The following query sorts the records by field `a`, where the field can be of different `data types`.

```dql
data record(a = "6"),
     record(a = 7.0),
     record(a = 7),
     record(a = 0),
     record(a = 0.0),
     record(a = ip("1.1.1.1")),
     record(a = record(b = 1)),
     record(a = array(0, 1, 2)),
     record(a = now()),
     record(a = array()),
     record(),
     record(a = toUid(1)),
     record(a = timeframe(now() - 5m, to: now())),
     record(a = duration(5, "d")),
     record(a = decodeBase64ToBinary(encodeBase64("A"))),
     record(a = true)
| sort a asc
| fieldsAdd type(a)
```

Query result:

| a | type(a) |
| --- | --- |
| `true` | `boolean` |
| `0` | `long` |
| `0` | `double` |
| `7` | `double` |
| `7` | `long` |
| `QQ==` | `binary` |
| `6` | `string` |
| `2024-02-22T09:55:18.354Z` | `timestamp` |
| `5 d` | `duration` |
| **start**: `2024-02-22T09:50:18.354Z`**end**: `2024-02-22T09:55:18.354Z` | `timeframe` |
| `0000000000000001` | `uid` |
| `1.1.1.1` | `ip` |
| `[ ]` | `array` |
| `[0, 1, 2]` | `array` |
| **b**: `1` | `record` |
| *null* | *null* |

## DQL structuring commands

*Source: https://docs.dynatrace.com/docs/platform/grail/dynatrace-query-language/commands/structuring-commands*

### expand (DQL structuring command)

Expands an array into separate records. This command takes an array, and for each incoming record, produces as many new records as there are elements in the array of the expression. The number of elements is limited by the `limit` parameter or the length of the array. If the array is empty, no records are produced. Elements are taken from the beginning of the array till the end of the array or the limit.

**Syntax**

`expand [alias =] expression [, limit]`

**Basic examples**

**Example 1: Expand field and add limit**

The following example uses the `expand` command to create new records for each element in the array `a`. Because no alias is specified, the expanded field `a` overwrites the existing array field `a`.
The `limit` parameter limits the number of created records to `2` elements per array.

```dql
data record(a = array(1, 2), b = "DQL"),
     record(a = array(3, 4, 5), b = "Dynatrace Query Language")
| expand a, limit: 2
```

Query result:

| a | b |
| --- | --- |
| `1` | `DQL` |
| `2` | `DQL` |
| `3` | `Dynatrace Query Language` |
| `4` | `Dynatrace Query Language` |

**Example 2: Expand field and introduce a new field**

The following example uses the `expand` command to create new records for each element in the array `events`.
The new field `event` contains the created values.

```dql
data record(ts = toTimestamp("2019-08-01T13:30"), events = array("start", "shutdown", "crash")),
     record(ts = toTimestamp("2019-08-01T14:40"), events = array("start", "shutdown"))
| expand event = events
```

Query result:

| ts | events | event |
| --- | --- | --- |
| `2019-08-01T13:30:00.000Z` | `[start, shutdown, crash]` | `start` |
| `2019-08-01T13:30:00.000Z` | `[start, shutdown, crash]` | `shutdown` |
| `2019-08-01T13:30:00.000Z` | `[start, shutdown, crash]` | `crash` |
| `2019-08-01T14:40:00.000Z` | `[start, shutdown]` | `start` |
| `2019-08-01T14:40:00.000Z` | `[start, shutdown]` | `shutdown` |

**Practical example**

**Example: Process groups and their services**

The following example shows the process groups and services they run. There is a many-to-many relationship between `dt.entity.service` and `dt.entity.process_group`. The field `runs[dt.entity.service]` represents the relationship and contains an array of services.

```dql
fetch dt.entity.process_group
| expand dt.entity.service = runs[dt.entity.service]
```

### fieldsFlatten (DQL structuring command)

The `fieldsFlatten` command can be used to extract/flatten fields from a nested record.

**Syntax**

`fieldsFlatten expression [, prefix] [, fields: { [field, …] }] [, depth]`

**Parameters**

| Parameter | Type | Description | Required |
| --- | --- | --- | --- |
| expression | string | An identifier returning the record from which to flatten the fields. | (Required) |
| prefix | string | Prefix that is applied to all fields that are going to be flattened out. It can't be used together with the fields parameter. Default: The provided field name and a dot. | (Optional) |
| fields | map of field identifiers and an optional alias | Fields from the record that are going to be flattened out. It can't be used together with the prefix parameter. | (Optional) |
| depth | long | Flatten nested records until the specified depth is reached. Must be between `1` and `10`. The default value is `1`. | (Optional) |

**Basic examples**

**Example 1: Extract fields and add prefix**

The following example extracts all fields from the nested field `r`.
The extracted fields have the `flat.` prefix.

```dql
data record(r = record(a = "DQL", b = 1, c = 0)),
     record(r = record(a = "Dynatrace Query Language", b = 2, c = "1"))
| fieldsFlatten r, prefix:"flat."
```

Query result:

| r | flat.a | flat.b | flat.c |
| --- | --- | --- | --- |
| **a**: `DQL`**b**: `1`**c**: `0` | `DQL` | `1` | `0` |
| **a**: `Dynatrace Query Language`**b**: `2`**c**: `1` | `Dynatrace Query Language` | `2` | `1` |

**Example 2: Extract selected fields**

The following example extracts the fields `a` and `b` from the nested field `r`.

```dql
data record(r = record(a = "DQL", b = 1, c = 0)),
     record(r = record(a = "Dynatrace Query Language", b = 2, c = "1"))
| fieldsFlatten r, fields: { a, b }
```

Query result:

| r | a | b |
| --- | --- | --- |
| **a**: `DQL`**b**: `1`**c**: `0` | `DQL` | `1` |
| **a**: `Dynatrace Query Language`**b**: `2`**c**: `1` | `Dynatrace Query Language` | `2` |

**Example 3: Extract fields with multiple levels of nesting**

The following example extracts all fields from the nested field `r` and the nested fields inside `r`.

```dql
data record(r = record(a = "DQL", b = 1, c = record(d = 0))),
     record(r = record(a = "Dynatrace Query Language", b = 2, c = "1"))
| fieldsFlatten r, depth: 2
```

Query result:

| r | r.a | r.b | r.c.d | r.c |
| --- | --- | --- | --- | --- |
| a:`DQL`<br>b: `1`<br>c: d: `0` | `DQL` | `1` | `0` | |
| a: `Dynatrace Query Language`<br>**b**: `2`<br>**c**: `1` | `Dynatrace Query Language` | `2` | | `1` |

**Practical example**

**Example: Extract offer details**

The following query fetches business events of `event.type` `com.easytrade.offer` and parses the `Response` field as nested JSON.
With the `fieldsFlatten` command, the fields from the nested JSON are extracted. The prefix `offerdetails.` is added to every extracted field.

```dql
fetch bizevents
| filter event.type == "com.easytrade.offer"
| parse Response, "JSON:json"
| fields timestamp, json
| fieldsFlatten json, prefix:"offerdetails."
```

## DQL aggregation commands

*Source: https://docs.dynatrace.com/docs/platform/grail/dynatrace-query-language/commands/aggregation-commands*

### fieldsSummary (DQL aggregation command)

The `fieldsSummary` command calculates the cardinality of field values that the specified fields have.

**Syntax**

`fieldsSummary field, … [, topValues] [, extrapolateSamples]`

**Parameters**

| Parameter | Type | Description | Required |
| --- | --- | --- | --- |
| field | field identifier | A field identifier. | (Required) |
| topValues | positive long | The number of top N values to be returned. The default value is `20`. | (Optional) |
| extrapolateSamples | boolean | Flag indicating if the cardinality shall be multiplied with a possible sampling rate. | (Optional) |

**Basic example**

**Example: Simple fields summary**

The following example shows the cardinality of values for the field `host`.

```dql
data record(host = "host-a"),
     record(host = "host-a"),
     record(host = "host-b")
| fieldsSummary host
```

Query result:

| field | rawCount | count | values |
| --- | --- | --- | --- |
| `host` | `3` | `3` | [**value:** `host-a` **count:** `2`, **value:** `host-b` **count:** `1`] |

**Practical example**

**Example: Log count by host**

In this example, the query fetches logs with a sampling ratio of 10,000 and calculates the cardinality of values for the `dt.entity.host` field, providing the 10 top values encountered when extrapolating the value count by the sampling ratio.

```dql
fetch logs, samplingRatio: 10000
| fieldsSummary dt.entity.host, topValues: 10, extrapolateSamples: true
```

### makeTimeseries (DQL aggregation command)

Creates timeseries from the data in the stream. The `makeTimeseries` command provides a convenient way to chart raw non-metric data (such as events or logs) over time.

**Syntax**

`makeTimeseries [by: { [expression, …] }] [, interval] [, bins] [, from] [, to] [, timeframe] [, time ,] [, spread ,] [, nonempty ,] [, scalar:] aggregation, …`

**Parameters**

| Parameter | Type | Description | Required |
| --- | --- | --- | --- |
| aggregation | aggregation function | The aggregation function that should be used to create the series.<br>Input values in the aggregation function need to be numeric. | (Required) |
| time | expression | The expression that provides the timestamp for a record, which will be assigned to a series bucket. If the current data does not contain a field `timestamp` the parameter needs to be specified, referencing the time field. The default value is `timestamp`. If the `timestamp` field doesn't exist, the second default value is `start_time`. | (Optional) |
| from | timestamp, duration | The start timestamp of the series. The actual series timeframe will be adjusted by the series alignment. | (Optional) |
| to | timestamp, duration | The end timestamp of the series. The actual series timeframe will be adjusted by the series alignment. | (Optional) |
| timeframe | timeframe | The timeframe of the series.<br>The actual series timeframe will be adjusted by the series alignment. The default value is query timeframe. | (Optional) |
| bins | positive integer | The number of buckets that should be created for the series.<br>Must not be specified if interval is specified. The default value is `120`. | (Optional) |
| interval | positive duration | The length of a bucket in the series. Must not be specified if bins is specified. Automatically calculated based on the number of bins. | (Optional) |
| by | list of expressions | The expressions the series should be split by. | (Optional) |
| spread | timeframe | A timeframe expression that provides the timeframe for the bucket calculation of the values in the series. `Spread` can only be used instead of `time` and you can only use it with the `count` or `countIf` functions. | (Optional) |
| nonempty | boolean | Produces empty series when there is no data. | (Optional) |
| scalar | boolean | Flag to indicate that a single scalar value spanning the whole timeframe shall be calculated. Can be used on any aggregation function except `start` and `end`. | (Optional) |

**Basic example**

**Example: Count records**

The following example counts the number of records per time interval.

```dql
data record(timestamp = toTimestamp("2019-08-01T09:30:00.000-0400")),
     record(timestamp = toTimestamp("2019-08-01T09:31:00.000-0400")),
     record(timestamp = toTimestamp("2019-08-01T09:31:30.000-0400")),
     record(timestamp = toTimestamp("2019-08-01T09:32:00.000-0400"))
| makeTimeseries count(),
    from: toTimestamp("2019-08-01T09:30:00.000-0400"),
    to: toTimestamp("2019-08-01T09:33:00.000-0400")
```

Query result:

| timeframe | interval | count() |
| --- | --- | --- |
| **start**: `2019-08-01T13:30:00.000Z`**end**: `2019-08-01T13:33:00.000Z` | `1 min` | `[1, 2, 1]` |

**Practical examples**

**Example 1: Error logs for host**

This example shows error logs for a host over time.

```dql
fetch logs
| filter dt.entity.host == "HOST-15FE58391F97B7AA" and loglevel == "ERROR"
| makeTimeseries count()
```

**Example 2: Buy activity for account**

The following example shows the buy activity for a specific account for the last 24 hours.
The `interval` parameter sets the time interval to 30 minutes, resulting in 48 bins in the query outcome.
A bin with no buy activity has the value `0` because the `default` parameter is `0`. Not setting this parameter results in `NULL` values for the bins.

```dql
fetch bizevents, from: now() - 24h
| filter accountId == 7
| filter in(event.category, array("/broker-service/v1/trade/long/buy", "/v1/trade/buy"))
| makeTimeseries count(default: 0), interval: 30m
```

**Example 3: Transaction statistics**

The following advanced example takes sell transactions of the last seven days recorded as business events and charts the total number of transactions and high-volume transactions based on the conditional `countIf()` function and the maximum price by `accountId`. The `interval` parameter defines a fixed chart resolution of 1 day.

```dql
fetch bizevents, from: now() - 7d
| filter in(event.type, array("com.easytrade.long-sell", "com.easytrade.quick-sell"))
| makeTimeseries {
      count(),
      high_volume = countIf(amount >= 100 and amount <= 10000),
      max(price)
    },
    by: { accountId },
    interval: 1d
```

**Example 4: Chart response time percentiles for a specific endpoint**

The `timestamp` field doesn't exist on spans, so the `makeTimeseries` command uses the `start_time` field for calculating the timeseries instead.

```dql
fetch spans
| filter request.is_root_span == true
| filter endpoint.name == "GET /api/cart"
| makeTimeseries {
    avg = avg(duration),
    p50 = median(duration),
    p90 = percentile(duration, 90)
  }
```

**Example 5: Distinct hosts sorted by k8s cluster name**

```dql
fetch logs
| makeTimeseries countDistinct(dt.entity.host, scalar: true),
by:{k8s.cluster.name}
```

**Bins parameter**

The `interval` and `bins` parameters are exclusive. Both parameters are optional.

> **Note:**
>
> The actual time interval, whether specified via `bins` or `interval` parameter, is adjusted to meet the following conditions:
>
> - It matches a well-known interval: 1, 2, 3, 5, 10, 15, or 30 minutes; 1, 2, 3, 4, 6, 8, 12, or 24 hours; or any multiple of 24 hours up to 30 days.
> - The resulting number of time slots does not exceed the maximum number of elements per series (1,500).

To further ensure a consistent time series result, the time slots are aligned to the next midnight in the specified timezone. Because of this alignment, the returned timeframe will always be equal to or larger than the originally requested one—the start time may shift earlier and the end time later to accommodate complete time slots at both ends.

Assuming a query with specified timeframe `July 14 10:00 – July 16 10:00` and time interval of `5h`. `5h` isn't in the list of well-known intervals, so the command selects 6h instead. The anchor point from which the bin alignment is done is the next midnight in the user's timezone, i.e., `July 17, 00:00`. From the anchor point the nearest full interval offset later than the specified query end is selected as new query end: `July 16, 12:00`. Finally, the first full interval offset that falls before the original query start becomes the new query start: `July 14, 06:00`.

**Default value for empty time slots**

The `makeTimeseries` command produces homogenous time series of aggregated data: all series have identical start and end timestamps, time interval and number of elements. If data is missing for a particular time slot, it is filled with `null`. Specifying a `default` parameter fills empty time slots with the `default` parameter value instead of `null`.

**Nonempty parameter**

There might be no record processed by the `makeTimeseries` command. For example, when no relevant data is available for the timeframe. The `makeTimeseries` command returns an empty result in this case. If the expected result is a chart with 0 values, using `nonempty: true` in combination with `default: 0` produces the desired result.

**Example 1**

```dql
fetch logs
| filter status >= 500
| makeTimeseries count = count(default: 0), interval: 30m
```

Query result:

| timeframe | interval | count |
| --- | --- | --- |
| No records | No records | No records |

**Example 2**

```dql
fetch logs
| filter status >= 500
| makeTimeseries count = count(default: 0), interval: 30m, nonempty: true
```

Query result:

| timeframe | interval | count |
| --- | --- | --- |
| **start**: `2019-08-01T13:00:00.000Z`**end**: `2019-08-01T15:30:00.000Z` | `30 min` | `[0, 0, 0, 0, 0]` |

**Aggregation functions**

Different aggregation functions are available to use with the `makeTimeseries` command. These functions are:

- `sum`
- `avg`
- `min`
- `max`
- `median`
- `percentile`
- `percentileFromSamples`
- `percentRank`
- `count`
- `countIf`
- `countDistinctExact`
- `countDistinctApprox`

It is also possible to use `start` and `end` with `makeTimeseries`. However, they need to be used together with another aggregation function.

**Syntax**

These functions have the following syntax:

- `sum(expression [, default] [, rate])`
- `avg(expression [, default] [, rate])`
- `min(expression [, default] [, rate])`
- `max(expression [, default] [, rate])`
- `median(expression [, weight] [, default] [, rate])`
- `percentile(expression, percentile [, weight] [, default] [, rate])`
- `percentileFromSamples(expression, percentile [, originalCount] [, default] [, rate])`
- `percentRank(expression, value [, default] [, rate])`
- `count([default] [, rate])`
- `countIf(expression [, default] [, rate])`
- `countDistinctExact(expression [, default] [, rate])`
- `countDistinctApprox(expression [, precision] [, default] [, rate])`
- `start()`
- `end()`

**Parameters**

| Parameter | Type | Description | Required |
| --- | --- | --- | --- |
| expression | expression | The expression the series should be created for. | (Required) |
| default | number | The default value that should be used to fill gaps/empty bins. The default value is null. | (Optional) |
| rate | duration | The duration that shall be used to adjust the bin values using the following formula: (binValue / interval) * rate. | (Optional) |
| percentile | double, long | The nth-percentile, such that approximately n percent of observed measurements fall below this value. Must be between `0` and `100`. | (Required) |
| precision | long | Parameter that sets the precision level of the estimation. Must be between `3` and `16`. The default value is `14`. | (Optional) |
| weight | double, long | The weight of the corresponding expression. The minimum value is: `0`.The default value is: `1`. | (Optional) |
| originalCount | double, long | The original element count of the given array expression. The minimum value is: `0`. | (Optional) |
| value | double, long | The value for which to retrieve the percentile. | (Required) |

### summarize (DQL aggregation command)

Groups together records that have the same values for a given field and aggregates them.

**Syntax**

`summarize [field =] aggregation, ... [, by: {[field =] expression, ...}]`

**Parameters**

| Parameter | Type | Description | Required |
| --- | --- | --- | --- |
| expression | array, boolean, counter, double, duration, ip, long, record, string, timeframe, timestamp | An expression to group by. | (Required) |
| aggregation | array, boolean, counter, double, duration, ip, long, record, string, timeframe, timestamp | An aggregation function | (Required) |

**Aggregation functions**

You can use different aggregation functions with the `summarize` command. See all available `aggregation` functions.

**Basic examples**

**Example 1: Sum field**

The below example uses the `summarize` command and the `sum` aggregation function to sum the field `value`.

```dql
data record(value = 2),
     record(value = 3),
     record(value = 7),
     record(value = 7),
     record(value = 1)
| summarize sum(value)
```

Query result:

| sum(value) |
| --- |
| `20` |

**Example 2: Summarize by category**

The following example calculates the sum of the field `value` and splits the result by the field `cat`. Furthermore, the resulting aggregation field gets the alias name `sum` and the grouping field the alias `category`.

```dql
data record(value = 2, cat = "a"),
     record(value = 3, cat = "b"),
     record(value = 7, cat = "a"),
     record(value = 7, cat = "b"),
     record(value = 1, cat = "b")
| summarize sum = sum(value),
    by: { category = cat }
```

Query result:

| category | sum |
| --- | --- |
| `a` | `9` |
| `b` | `11` |

**Example 3: Empty aggregation result**

If the `summarize` command has no input records and you don't use the `by` clause, the `summarize` command will still return a single record a as result.

```dql
data record(value = 2),
     record(value = 3),
     record(value = 7),
     record(value = 7),
     record(value = 1)
| filter value > 7
| summarize count(), sum(value), collectArray(value), takeAny(value)
```

Query result:

| count() | sum(value) | collectArray(value) | takeAny(value) |
| --- | --- | --- | --- |
| `0` | *null* | *null* | *null* |

**Example 4: Group by field doesn't exist for every record**

If the grouped field does not exist for every record, the summarize command adds a `null` group to the result.

```dql
data record(value = 2),
     record(value = 3, category = "b"),
     record(value = 7, category = "a"),
     record(value = 7, category = "b"),
     record(value = 1)
| summarize sum(value),
    by: { category }
```

Query result:

| category | sum(value) |
| --- | --- |
| `a` | `7` |
| `b` | `10` |
| *null* | `3` |

**Example 5: Using summarize instead of join**

You can use the `summarize` command instead of the `join` command when joining on the same table.
As input for the `summarize` command, there are two types of records.
In this example, there are records with fields `key` and `value` and records with fields `key` and `amount`. The `key` field is set as the `by` parameter.
The other fields are added to the aggregation list.
If a record type has duplicate key values, use the aggregation function `collectArray` for its fields.
Otherwise, use the `takeAny` aggregation function for its record type fields. As the last step, you need to expand the fields that use the `collectArray` function.
Use the `summarize` command instead of the `join` to avoid fetching the same table twice.

```dql
data record(key = "a", value = 1),
     record(key = "b", value = 2),
     record(key = "c", value = 4),
     record(key = "b", amount = 10),
     record(key = "c", amount = 20),
     record(key = "c", amount = 40),
     record(key = "d", amount = 50)
| summarize {
      value = takeAny(value),
      amount = arrayRemoveNulls(collectArray(amount))
    },
    by: { key }
| expand amount
```

Query result:

| key | value | amount |
| --- | --- | --- |
| `b` | `2` | `10` |
| `c` | `4` | `20` |
| `c` | `4` | `40` |
| `d` | *null* | `50` |

**Example 6: Element-wise aggregation**

The following example uses 'summarize' with an iterative expression in the 'sum' aggregation function to calculate the element-wise sum of arrays in the input records.

```dql
data record(a = array(2, 2)),
     record(a = array(7, 1))
| summarize sum(a[])
```

Query result:

| sum(a[]) |
| --- |
| `[9, 3]` |

**Practical example**

**Example: Count selected log levels**

The following example counts selected log levels and groups them by `dt.entity.host` and `dy.entity.process_group`.

```dql
fetch logs
| summarize {
      errors = countIf(loglevel == "ERROR"),
      warnings = countIf(loglevel == "WARN"),
      severe = countIf(loglevel == "DEBUG")
    },
    by: {
      dt.entity.host,
      dt.entity.process_group
    }
```

## DQL correlation and join commands

*Source: https://docs.dynatrace.com/docs/platform/grail/dynatrace-query-language/commands/correlation-and-join-commands*

### append (DQL correlation and join command)

Appends a given list of records by the records returned by a sub-query. It doesn't change the fields of the original records and does not remove duplicate records. The behavior of the `append` command is similar to the SQL **UNION ALL** operation.

**Syntax**

`append executionBlock`

**Basic example**

**Example: Append records**

The following example appends a set of records to an existing set of records.

```dql
data record(a = 2),
     record(a = 7)
| append [
      data record(a = 3),
           record(a = 7)
    ]
```

Query result:

| a |
| --- |
| `2` |
| `7` |
| `3` |
| `7` |

**Practical example**

**Example: Garbage collection and warning logs**

In this example, the `append` command is used to combine metric and log data.
The query shows the garbage collection and the number of warning logs for a given host.

```dql
timeseries gctime = sum(dt.runtime.jvm.pgi.cpu_time_suspension),
  filter: dt.entity.host == "HOST-84D65AF93A3C185A"
| fields total_gc = arraySum(gctime)
| append [
      fetch logs
      | filter dt.entity.host == "HOST-84D65AF93A3C185A" and loglevel == "WARN"
      | summarize warnings = count()
    ]
```

### join (DQL correlation and join command)

The join command merges the records of two tables and forms a new table by matching records from each table.

DQL offers three kinds of joins that each affect the rows in the resultant table in different ways:

- The **inner join**, which represents the default behavior of the DQL join, produces an output record whenever a record on the left side matches a record on the right side based on the join condition.
- The **leftOuter join** returns all the records from the left side and only matching records from the right side. In case of no match, the left side's record will remain.
- The **outer join** returns matched and unmatched records from either or both sides.

**Syntax**

`join joinTable [, kind] , on: condition, … [, prefix] [, fields: { [field, …] }] [, executionOrder]`

The join condition is formed from one or more criteria, where each criterion is an equality condition that links two fields, one from each side.

If the join field name is identical on the left and right sides, the join criterion is defined as follows:

`.. | join [...] on:id`

If the join field name differs between the left side and right side:

`.. | join [...] on:left[dt.entity.host] == right[id]`

The join command supports more complex join conditions by chaining multiple criteria in a comma-separated list.

`.. | join [...] on:{left[service.id] == right[id], left[cloudType] == right[cloud] , dt.entity.host}`

Each criterion is combined using AND boolean logic. This requires all criteria to be met in order to match records from both sides.

When key values on the right and left side of the query are both `null`, corresponding records aren't matched.

**Parameters**

| Parameter | Type | Description | Required |
| --- | --- | --- | --- |
| joinTable | | The sub-query producing the right side. | (Required) |
| kind | | Specifies the join kind. The default is `inner`. Possible options are `inner`, `outer` and `leftOuter`. | (Optional) |
| on | | The join condition. | (Required) |
| prefix | | The prefix to add to the joined fields. If not specified, the default prefix is `right`. | (Optional) |
| fields | | A field from the subquery to add to the input. | (Optional) |
| executionOrder | | Defines which side of the join will be executed first. The allowed values are `auto`, `leftFirst`, `rightFirst`. The default value is `auto`. | (Optional) |

**Basic examples**

**Example 1: Inner join**

Returns all known fields from both tables, including the fields mentioned in the join condition. Only the matching records from both tables are returned.

```dql
data record(key = "a", value = 1),
     record(key = "b", value = 2),
     record(key = "c", value = 4)
| join [
      data record(key = "b", amount = 10),
           record(key = "c", amount = 20),
           record(key = "c", amount = 40),
           record(key = "d", amount = 50)
    ],
    on: { key }
```

Query result:

| key | value | right.key | right.amount |
| --- | --- | --- | --- |
| `b` | `2` | `b` | `10` |
| `c` | `4` | `c` | `20` |
| `c` | `4` | `c` | `40` |

**Example 2: Left outer join**

Returns all known fields from both tables, including the fields mentioned in the join condition. All records from the left side plus matching records from the right side are returned.

```dql
data record(key = "a", value = 1),
     record(key = "b", value = 2),
     record(key = "c", value = 4)
| join [
      data record(key = "b", amount = 10),
           record(key = "c", amount = 20),
           record(key = "c", amount = 40),
           record(key = "d", amount = 50)

    ],
    kind: leftOuter,
    on: { key }
```

Query result:

| key | value | right.key | right.amount |
| --- | --- | --- | --- |
| `a` | `1` | *null* | *null* |
| `b` | `2` | `b` | `10` |
| `c` | `4` | `c` | `20` |
| `c` | `4` | `c` | `40` |

**Example 3: Outer join**

Returns the matching records from the left and right side as combined records and also the non matching records from both sides.

```dql
data record(key = "a", value = 1),
     record(key = "b", value = 2),
     record(key = "c", value = 4)
| join [
      data record(key = "b", amount = 10),
           record(key = "c", amount = 20),
           record(key = "c", amount = 40),
           record(key = "d", amount = 50)
    ],
    on: { key },
    kind: outer
```

Query result:

| key | value | right.key | right.amount |
| --- | --- | --- | --- |
| `a` | `1` | *null* | *null* |
| `b` | `2` | `b` | `10` |
| `c` | `4` | `c` | `20` |
| `c` | `4` | `c` | `40` |
| *null* | *null* | `d` | `50` |

**Practical example**

**Example: Ingested business events by host name**

The following example shows the number of ingested business events by host name.
The host name is retrieved with the help of the `join` command.

```dql
fetch bizevents
| filter event.provider == "www.easytrade.com"
| summarize count = count(),
    by: { dt.entity.host }
| join [ fetch dt.entity.host ],
    on: { left[dt.entity.host] == right[id] },
    fields: { host.name = entity.name }
| fields host.name, count
```

**Usage and best practices**

- Use the smallest dataset on the right side.
- Use the inner join if applicable.
- Select fields in the join subquery.
- Filter the right side's dataset in the join subquery.

**Limits**

In general, the right side's result size limit is 128 MB. If the limit is exceeded, the DQL query fails. To resolve this issue, reduce the right side's result set by filtering or aggregating the result set on the right side.

If the left side is expected to produce a smaller result size than the right side, set the `executionOrder` parameter to `leftFirst`. For inner and outer join, the size limit applies then to the left side. In case of an outerLeft join the result set from the left side, if executed first, can be used for additional filtering of the right side's result set to further reduce it.

**Example: Changing join execution order**

In this query, the left side produces only 100 rows from `bizevents`. However, the `logs` queried on the right side can potentially generate a large number of rows, which might exceed the size limit of a join table and cause the query to fail. By utilizing the `leftFirst` approach, we execute the smaller part first and then use it for the join operation.

```dql
fetch bizevents
| filter event.provider == "www.easytrade.com"
| limit 100
| join [ fetch logs ],
    kind: leftOuter,
    on: { trace_id },
    executionOrder: leftFirst,
    fields: { log.timestamp = timestamp, content }
| fieldsAdd timestamp.diff = timestamp - log.timestamp
```

### joinNested (DQL correlation and join command)

Adds matching results from the sub-query as an array of nested records.
The `joinNested` command functions as a variant of the `join` command, specifically utilizing the `leftOuter` type. Instead of replicating matching records, it incorporates the list of matching records into a newly added field on the left side.

**Syntax**

`joinNested alias = joinTable [, on: condition, …] [, fields: { [field, …] }] [, executionOrder:]`

**Parameters**

| Parameter | Type | Description | Required |
| --- | --- | --- | --- |
| joinTable | | The sub-query producing the right side. | (Required) |
| on | | Records must match this condition in order to be joined. | (Required) |
| fields | | The fields from the sub-query to add to the source. | (Optional) |
| executionOrder | | Defines which side of the join will be executed first. The allowed values are `auto`, `leftFirst`, `rightFirst`. The default value is `auto`. | (Optional) |

**Basic examples**

**Example 1: Simple nested join**

The `joinNested` command adds a new `nestedRecords` field to every record of the left side of the join. A `nestedRecords` field is an array of matching records of the left side of the join.

```dql
data record(key = "a", value = 1),
     record(key = "b", value = 2),
     record(key = "c", value = 4)
| joinNested nestedRecords = [
      data record(key = "b", amount = 10),
           record(key = "c", amount = 20),
           record(key = "c", amount = 40),
           record(key = "d", amount = 50)
    ],
    on: { key }
```

Query result:

| key | value | nestedRecords |
| --- | --- | --- |
| `a` | `1` | *null* |
| `b` | `2` | [**key:** `b` **amount:** `10`] |
| `c` | `4` | [**key:** `c` **amount:** `20`, **key:** `c` **amount:** `40`] |

**Example 2: Nested join with custom fields**

The `joinNested` command adds only those fields, that are specified in the `fields` parameter, into the `nestedRecords` field.

```dql
data record(key = "a", value = 1),
     record(key = "b", value = 2),
     record(key = "c", value = 4)
| joinNested nestedRecords = [
      data record(key = "b", amount = 10),
           record(key = "c", amount = 20),
           record(key = "c", amount = 40),
           record(key = "d", amount = 50)
    ],
    on: { key },
    fields: { amount }
```

Query result:

| key | value | nestedRecords |
| --- | --- | --- |
| `a` | `1` | *null* |
| `b` | `2` | [**amount:** `10`] |
| `c` | `4` | [**amount:** `20`, **amount:** `40`] |

**Practical example**

**Example: Process groups and their services**

In the following example, the `joinNested` command adds the field `services` to every record. That new field contains a list of all service IDs and service names running on that process group.

```dql
fetch dt.entity.process_group
| joinNested services = [
      fetch dt.entity.service
      | fieldsAdd dt.entity.process_group = runs_on[dt.entity.process_group]
    ],
    on: { left[id] == right[dt.entity.process_group] },
    fields: { id, name = entity.name }
```

**Limits**

The same `limits` as described for the `join` command apply.

### lookup (DQL correlation and join command)

Adds (joins) fields from a subquery (the lookup table) to the source table by finding a match between a field in the source table (`sourceField`) and the lookup table (`lookupField`). In case the lookup command finds more than one match in the lookup table, only the top result is retrieved (the first matching record). When key values in the source and lookup table are both `null`, corresponding records aren't matched.

**Syntax**

`lookup lookupTable [, sourceField] [, lookupField] [, prefix] [, fields: { [field, …] }] [, executionOrder]`

**Parameters**

| Parameter | Type | Description | Required |
| --- | --- | --- | --- |
| sourceField | | The matching field on the source table (left side). | (Required) |
| lookupField | | The matching field on the lookup table (right side). | (Required) |
| prefix | | The prefix to add to the joined fields. If not specified, the default prefix is `lookup.` | (Optional) |
| fields | | A field from the subquery to add to the input. | (Optional) |
| executionOrder | | Defines which side of the join will be executed first. The allowed values are `auto`, `leftFirst`, `rightFirst`. The default value is `auto`. | (Optional) |

**Basic example**

**Example: Lookup names to records**

The following example uses the `lookup` command to join names from the subquery to the source table.

```dql
data record(key = "a", value = 1),
     record(key = "b", value = 2),
     record(key = "c", value = 4)
| lookup [
      data record(key = "b", amount = 10),
           record(key = "c", amount = 20),
           record(key = "c", amount = 40),
           record(key = "d", amount = 50)
    ],
    sourceField: key,
    lookupField: key,
    prefix: "lookuptable."
```

Query result:

| key | value | lookuptable.key | lookuptable.amount |
| --- | --- | --- | --- |
| `a` | `1` | *null* | *null* |
| `b` | `2` | `b` | `10` |
| `c` | `4` | `c` | `20` |

**Practical examples**

**Example 1: Lookup cluster name to log**

The following example uses the `lookup` command to query the Kubernetes cluster name and add it to logs.

```dql
fetch logs
| filter isNotNull(dt.entity.kubernetes_cluster)
| lookup [ fetch dt.entity.kubernetes_cluster ],
    sourceField: dt.entity.kubernetes_cluster,
    lookupField: id,
    fields: { cluster.name = entity.name }
```

**Example 2: Nested field as join condition**

You can include nested fields in your queries as `sourceField` or `lookupField`. Nested fields can only come from inside a record and not from an array.

```dql
fetch dt.entity.service_instance
| lookup [ fetch dt.entity.host ],
    sourceField: runs_on[dt.entity.host],
    lookupField: id,
    fields: { host.name = entity.name }
```

**Lookup as a function**

You can also use `lookup` as a function to perform a lookup. In contrast to the `lookup` command, the `lookup` function nests all included fields as a record.
For further details, go to the `lookup` function documentation.

**Limits**

The same `limits` as described for the `join` command apply.

## DQL Smartscape commands

*Source: https://docs.dynatrace.com/docs/platform/grail/dynatrace-query-language/commands/smartscape-commands*

This page describes Smartscape commands in DQL.
For more information about the new Smartscape model and model definitions for entities, see the `Semantic Dictionary`.

### smartscapeNodes (DQL smartscape command)

Loads Smartscape nodes using a type pattern (use `*` for all types).

**Syntax**

`smartscapeNodes type [, from] [, to] [, timeframe], ...`

**Parameters**

| Parameter | Type | Description | Required |
| --- | --- | --- | --- |
| type | string, identifier, string pattern | The node type. You can filter types of nodes using patterns:- using `*` will match any node type.<br>- specific node types can be specified without quotes (`""`).<br>- patterns need to be wrapped in double quotes (`""`). | (Required) |
| timeframe | timeframe, string | The desired timeframe (if not specified, global timeframe is used). | (Optional) |
| from | timestamp, duration, string | The start of the timeframe (if no explicit timeframe is specified). A duration is interpreted as an offset from `now()`. | (Optional) |
| to | timestamp, duration, string | The end of the timeframe (if no explicit timeframe is specified). A duration is interpreted as an offset from `now()`. | (Optional) |

**Basic examples**

**Example 1**

Get a list of all unique smartscapeNodes.

```dql
smartscapeNodes "*"
| fields type
| dedup type
```

**Example 2**

Get a list of the first 10 `HOST` nodes.

```dql
smartscapeNodes HOST
| fields id, type
| limit 10
```

**Example 3**

Get a list of the first 10 `HOST` and `PROCESS` nodes.

```dql
smartscapeNodes { HOST, PROCESS }
| fields id, type
| limit 10
```

**Working with node type patterns**

The `smartscapeNodes` command supports node type patterns using wildcards. To match any sequence of zero or more characters in the node type, you can use a `*` character anywhere in the pattern. A pattern supports a maximum of 64 wildcard characters. Consecutive wildcards (for example, `**`) aren't supported.

**Example 4**

Get a list of the first 10 nodes fitting the pattern `*EC2*`.

```dql
smartscapeNodes "*EC2*"
| fields id, type
| limit 10
```

### smartscapeEdges (DQL smartscape command)

Loads Smartscape edges using an edge type pattern (use `*` for all types).

**Syntax**

`smartscapeEdges type [, from] [, to] [, timeframe ,] ...`

**Parameters**

| Parameter | Type | Description | Required |
| --- | --- | --- | --- |
| timeframe | timeframe, string | The desired timeframe (if not specified, global timeframe is used). | (Optional) |
| from | timestamp, duration, string | The start of the timeframe (if no explicit timeframe is specified). A duration is interpreted as an offset from `now()`. | (Optional) |
| to | timestamp, duration, string | The end of the timeframe (if no explicit timeframe is specified). A duration is interpreted as an offset from `now()`. | (Optional) |
| type | string, identifier, string pattern | The edge type that represents the relationship between two nodes. You can filter the edge type using patterns:- using `*` will match any edge type.<br>- specific edge types can be specified without quotes (`""`).<br>- patterns need to be wrapped in double quotes (`""`). | (Required) |

**Basic examples**

**Example 1**

Get a list of all `runs_on` edges.

```dql
smartscapeEdges runs_on
```

**Example 2**

Get a list of all edges starting at Kubernetes Pods.

```dql
smartscapeEdges "*"
| filter source_type == "K8S_POD"
| summarize by:{type, target_type}, edges = count()
```

**Example 3**

Get a list of all entity types that have a `belongs_to` edge leading to a Kubernetes Namespace.

```dql
smartscapeEdges belongs_to
| filter target_type == "K8S_NAMESPACE"
| dedup source_type
| fields source_type
```

**Example 4**

Get a list of all Kubernetes Deployment IDs that belong to a Kubernetes Namespace with a specific owner tag.

```dql
smartscapeEdges belongs_to
| filter source_type == "K8S_DEPLOYMENT" and target_type == "K8S_NAMESPACE"
| fieldsAdd namespace_tags = getNodeField(target_id, "tags")
| filter namespace_tags[owner] == "john.doe@example.com"
| fields source_id
```

**Example 5**

Get a list of all entity types that have a `belongs_to` or `runs_on` edge leading to a host.

```dql
smartscapeEdges {runs_on, belongs_to}
| filter target_type == "HOST"
| dedup type, source_type
| fields type, source_type
```

**Working with edge type patterns**

The `smartscapeEdges` command supports edge type patterns using wildcards. To match any sequence of zero or more characters in the edge type, you can use a `*` character anywhere in the pattern. A pattern supports a maximum of 64 wildcard characters. Consecutive wildcards (for example, `**`) aren't supported.

**Example 6**

Get a list of all entity types that have `*to` edges (for example, `is_attached_to` and `belongs_to`) leading to a Kubernetes Namespace.

```dql
smartscapeEdges "*to"
| filter target_type == "K8S_NAMESPACE"
| dedup source_type
| fields source_type
```

### traverse (DQL smartscape command)

Traverses source nodes to target nodes in the specified direction, following edge types defined by edgeTypes.

The `traverse` command follows the `smartscapeNodes` command. As an input for the source node, it takes records containing `nodeId`.

The command returns the target node with an additional field - `dt.traverse.history`, which is an array of records containing information about the source node. Every traverse operation adds a single record to `dt.traverse.history`. By default, the record contains the following fields: `id`, `edge_type`, and `direction`. More fields can be added to the record using the command's `fieldsKeep` parameter.

**Syntax**

`traverse edgeType, …, targetType, … [, direction] [, fieldsKeep: field, …] [, nodeId]`

**Parameters**

| Parameter | Type | Description | Required |
| --- | --- | --- | --- |
| edgeType | string, identifier, string pattern | The type of the edge to be traversed (one or more). You can filter types of nodes using patterns:- using `*` will match any edge.<br>- specific edges can be specified without quotes (`""`).<br>- patterns need to be wrapped in double quotes (`""`). | (Required) |
| targetType | string, identifier, string pattern | The type of the target node (one or more). You can filter types of nodes using patterns:- using `*` will match any node type.<br>- specific node types can be specified without quotes (`""`).<br>- patterns need to be wrapped in double quotes (`""`). | (Required) |
| direction | enumeration | The traversal direction. The possible values are: `forward`, `backward`. The default value is: `forward`. | (Optional) |
| fieldsKeep | string, field identifier, string pattern | A list of fields from the source node that should be preserved in `dt.traverse.history` column. | (Optional) |
| nodeId | field identifier | The field that contains the id of the source node that should be traversed. The default value is: `id`. | (Optional) |

**Basic examples**

**Example 1**

Traverse from all `PROCESS` nodes to the `HOST` they run on, keeping each process name in the traverse history.

```dql
smartscapeNodes PROCESS
 | traverse runs_on, HOST, direction: forward, fieldsKeep: name
```

**Example 2**

Get a list of all Kubernetes Services that belong to Kubernetes Namespaces with a specific annotation.

```dql
smartscapeNodes K8S_NAMESPACE
| filter tags[`example.com/annotation`] == "my-annotation"
| traverse belongs_to, K8S_SERVICE, direction: backward
```

**Example 3**

Get a list of process names and host names for all processes with a specific exe name by using the `fieldsKeep` parameter and accessing the `dt.traverse.history` field.

```dql
smartscapeNodes PROCESS
| filter process.metadata[EXE_NAME] == "envoy"
| traverse runs_on, HOST, fieldsKeep:name
| fields process_name = dt.traverse.history[0][name], host_name = name
```

**Example 4**

Find all EC2 volumes owned by a certain team that are attached to EC2 Instances.

```dql
smartscapeNodes AWS_EC2_INSTANCE
| filter tags[dt_owner_team] == "team-piranhas"
| traverse is_attached_to, AWS_EC2_VOLUME, direction: backward
```

**Example 5**

Get a list of container names and host or Kubernetes cluster names for all containers with a specific Kubernetes workload kind.

```dql
smartscapeNodes CONTAINER
| filter k8s.workload.kind == "daemonset"
| traverse {runs_on, belongs_to}, {HOST, K8S_CLUSTER}, fieldsKeep:name
| fields container_name = dt.traverse.history[0][name], node_name = name, node_type = type
```

**Working with type patterns**

The `traverse` command supports node type and edge type patterns using wildcards. To match any sequence of zero or more characters in the type, you can use a `*` character anywhere in the pattern. A pattern supports a maximum of 64 wildcard characters. Consecutive wildcards (for example, `**`) aren't supported.
