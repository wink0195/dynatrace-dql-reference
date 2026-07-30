# 01-dql-language-fundamentals.md

**Scope of this file:** Grail storage model, query syntax, data types and operators.

One of six files forming the Dynatrace DQL reference, assembled 2026-07-24 from docs.dynatrace.com. The others are:

- `00-dql-overview-and-index.md` - Start here: what DQL is, a one-page cheat sheet, and the index of every command and function.
- `02-dql-commands-reference.md` - All 31 DQL commands (the pipeline stages: fetch, filter, summarize, join and the rest) with syntax, parameters and examples.
- `03-dql-functions-reference.md` - All 217 DQL functions (string, time, math, aggregation, casting and the rest) with syntax, parameters and examples.
- `04-dql-cookbook-and-best-practices.md` - Query performance practice, lookup data, worked example queries for logs, metrics, Davis problems, business events and security data, migration from SQL and Splunk, and the list of common mistakes.
- `05-dql-field-reference.md` - Semantic Dictionary: the field names and types you can reference in a query, by namespace and by data model.

---

# Part 1 - Grail and the DQL execution model

How the data is stored and what a query actually does when you run it.

## What is Dynatrace Grail?

*Source: https://docs.dynatrace.com/docs/platform/grail/dynatrace-grail*

The Grail™ data lakehouse at the heart of the Dynatrace platform enables contextual analytics across unified observability, security, and business data. It is purpose-built for data observed and collected from digital services at exabyte scale.

As a data lakehouse, Grail combines the cost efficiency advantages of data lakes with the analytics capabilities of data warehouses, and adds extreme performance through massively parallel processing.

Grail provides:

- Answers to questions you could never get before through contextual analytics.
- Unified observability, security and business data—cost effectively and at exabyte scale.
- Any-question-any-time real-time analytics with always hydrated zero-latency cold/hot storage.
- Increased productivity as no-index datawarping technology as well as schema-on-read drastically reduces data preparation efforts by magnitudes.
- Simplified compliance as Grail securely integrates with [Dynatrace Intelligence hypermodal AI](https://docs.dynatrace.com/docs/dynatrace-intelligence), [AppEngine](https://docs.dynatrace.com/docs/platform/appengine), [AutomationEngine](https://docs.dynatrace.com/docs/platform/automationengine), and more as part of the Dynatrace platform.

### Contextual analytics

Grail provides answers to questions you could never get before as it unifies observability, security, and business data, but, even more importantly, maintains a graph context with causal dependencies among data. This is only possible as Grail incorporates a unique combination of graph, event, timeseries, and NoSQL database approaches.

Contextual analytics works on heterogeneous data, including metrics, logs, traces, user-behavior, sessions, profiles, vulnerabilities, metadata, and much more, all equally well, and puts them into context. Contextualizing data is done fully automatically, without the need for tagging or defining schemas upon data ingestion or during storage.

Contextual analytics leverages Dynatrace Intelligence causal AI to follow dependencies and therefore, uniquely enabling investigations such as:

- Understanding a precise root-cause of an issue in a distributed microservice cloud application.
- Following the path of an attack in a security investigation to provide a risk assessment.
- Segmenting business data by revenue.
- Automatically showing and analyzing surrounding log and trace data when investigating problems such as user checkout degradation.

### Exabyte scale

Grail breaks through the limits of common index-enabled databases and thus is uniquely capable of bringing all data types together into a single place and de-siloing information, while retaining full granularity. It does this by:

- Processing and storing up to 1,000 TB of data per day, depending on the data ingestion channels (such as OneAgent or API) and the nature of the signals. To ensure optimal performance, a tailored scaling strategy is essential. To see the actual limits, see [OpenPipeline limits](https://docs.dynatrace.com/docs/platform/openpipeline/reference/limits).
- Providing a Massive Parallel Processing (MPP) query engine, enabling rapid processing of any query any time, without requiring any upfront definitions.
- Utilizing datawarping to retrieve data from always hydrated zero-latency cold/hot storage, while eliminating the overhead cost and scalability limits of indexes.

### Always hydrated zero-latency cold/hot storage

Grail revolutionizes data management by natively providing seamless data-lake technology, eliminating the traditional processes of rehydration and the need to export data to external storage solutions like AWS S3 for reducing costs, and thus streamlining operations.

Grail features an advanced automatic cold/hot data management system that ensures data remains fully accessible with zero latency, effectively offering always-hydrated data.

- Always-hydrated means that data is always available with zero latency, eliminating the need for rehydration.
- Grail doesn't need any index, removing the costly overhead and inflexibility of predefined schemas.
- Users will not notice any difference between cold and hot data, thanks to massively parallel processing and datawarping.
- Grail performs automatic data management based on access patterns.
- Grail eliminates the need to export data to external cloud storage and follow lengthy and costly rehydration operations, thus eliminating the need for a separate datalake.

### Capabilities of Grail

When using Grail, you benefit from capabilities such as:

- Data integration: unify all your heterogenous data in one single data store.
- Real-time data processing during high-volume ingest.
- Flexible data transformation on ingest via OpenPipeline.
- Easy retention management.
- Schemaless data organization: data is always stored in context without the need to define any schema. Ask any question any time.
- Realtime insights without index overhead, enabling you to search and analyze any kind of data—text, characters, or patterns, regardless of whether it's indexed.
- AI-powered analytics and automation utilizing Dynatrace Intelligence , Smartscape, and AutomationEngine.
- Exploratory data analytics running complex queries in Dashboards or Notebooks, utilizing an optimized query engine.
- Data governance: control access to your data as well as your applications using a single, unified system.
- Data observability: ensure availability, reliability, and quality of data.

### Meet compliance and data privacy requirements

At Dynatrace, we take our responsibility to safeguard your data seriously. We have implemented different levels of data protection and strictly adhere to the principles of privacy by design and privacy by default.

- Grail provides true hard deletion of data for enforcing strongest privacy requirements.
- Grail offers fine-grained access control at the table, bucket, and record level, including field-based permissions to exclude privacy-relevant fields from being displayed.
- With OneAgent and OpenPipeline, Dynatrace provides data masking and filtering at capture and ingest.
- Grail guarantees environment-specific keying for data isolation to protect against unauthorized access.
- Direct access to stored data by users is not permitted, safeguarding the integrity and security of the data. Instead, data retrieval and queries can only be conducted through DQL queries using the Query Processing layer, which acts as a secure gateway, ensuring that data retrieval is efficient, super-fast, and secure.

### Immutable data storage

Immutable data storage in Grail is designed with a fundamentally immutable data architecture. This means that once data is ingested, it can’t be altered. All data—whether logs, events, spans, or metrics—is stored as records, each of which is treated as an atomic, unchangeable unit.

These records are grouped into time-ordered data packets, each approximately 1 GB in size. These packets are stored in cloud object storage such as Amazon S3, Azure Blob, or Google Cloud Storage. When data is queried, Grail loads the entire packet into memory and evaluates the individual records from there.

Because of this architecture:

- Modifying a single record is not possible.
- To delete a record, the entire packet must be rewritten.
- Only authorized users can use the Deletion API to delete individual records or entire packets.
- Every deletion operation is fully audited and logged.
- Dynatrace itself does not modify or delete customer data. Deletion of data by Dynatrace can only occur through explicit customer support requests, and even then, only entire packets can be removed, not individual records within them. This approach ensures data integrity, auditability, and compliance, making Grail a secure and reliable foundation for observability and analytics.

### Guidance: using Grail vs. conventional databases

Grail is optimized for extreme throughput and extreme volumes of immutable data converged into one unified place for cost-effective storage and high-performance query. It incorporates elements of ACID and BASE providing full flexibility and contextual analytics.

| Scenario | Grail | Conventional DBs |
| --- | --- | --- |
| From tera- to exabyte scale of immutable data | Applicable | |
| For heterogeneous data in context | Applicable | |
| For real-time instant query any-question any-time | Applicable | |
| Observability, security data, and business data from digital systems | Applicable | |
| For cost-effectiveness as a data lake | Applicable | |
| Minimize data interfaces and data flow | Applicable | |
| ACID transactional guarantees | | Applicable |
| When you need highly frequent updates to data records | | Applicable |

Conventional databases are either built to handle transactional data in low volume following the ACID paradigm, or implement the BASE paradigm known from NoSQL databases.

ACID stands for:

- Atomicity: Ensures that a transaction either fully completes or fails entirely. No partial changes occur.
- Consistency: Guarantees that data remains consistent, adhering to all constraints even during transactional modifications.
- Isolation: Prevents concurrent transactions from interfering with each other. Each transaction sees the world as if executed sequentially.
- Durability: Once a transaction is complete, its changes are permanently recorded.

ACID databases are used for scenarios where data integrity and reliability is paramount. Most relational database management systems (such as Oracle, MySQL, and PostgreSQL) support the ACID paradigm.

BASE is an alternative to ACID and is especially suited for distributed systems where high availability, fault tolerance and scalability is required.

BASE stands for:

- Basically Available: The system remains operational even in the face of failures, albeit with potentially reduced functionality.
- Soft state: The system's state may change over time due to eventual consistency.
- Eventually consistent: Updates propagate through the system eventually, but not necessarily immediately.

NoSQL databases like Cassandra, Redis, and Amazon DynamoDB are examples of storage systems designed around the BASE paradigm.

## How to use DQL queries

*Source: https://docs.dynatrace.com/docs/platform/grail/dynatrace-query-language/dql-guide*

The Dynatrace Query Language (DQL) introduces important concepts you should understand as you get started.

A DQL query is a read-only request to process data and return results. The request is stated in plain text, using a pipeline-based data-flow model that is easy to read, author, and automate.

### Chaining commands with the pipe operator

A DQL query contains at least one or more commands, each of which returns tabular output containing records (lines or rows) and fields (columns). All commands are sequenced by a | (pipe). The data flows or is funneled from one command to the next. The data is filtered or manipulated at each step and then streamed into the following step.

After each operation, DQL returns a table or collection of tables containing data. The pipe operator funnels those tables into the next operation, where they're further processed or manipulated. This makes it easy to incrementally chain operations until the final, intended result is achieved.

Because the channeling of information from one operator to another is sequential, the query operator order is important and can affect both results and performance.

The best way to learn DQL is to start with some basic queries.

### Load data

The DQL `fetch` command defines which data to load from Dynatrace and optionally process in the following processing pipeline steps.

The `fetch` command requires a reference to the kind of data that should be retrieved by the initial processing pipeline. The following example uses logs.

```dql
fetch logs
| filter loglevel == "ERROR"
| summarize numErr = count()
```

The statement begins with loading (`fetch`) all ingested logs. Since no query timeframe was specified in the first stage, the time range specified in the Dynatrace user interface is applied. It contains three commands—`fetch`, `filter`, and `summarize`—each separated by a pipe.

The log records are fed into the filter command, which reduces the number of output records based on the specified filter expression. The last line returns a table with one field and one record containing the count of remaining rows.

| **numErr** |
| --- |
| `34` |

You can also change the data type to `events` by using the `fetch` command and following it with `events`. The example query shows the sum value for the `amount` field in the events data set.

```dql
fetch events
| summarize Total_amount = sum(amount)
```

| Total_amount |
| --- |
| `1,064,497` |

### Specify timeframe

We suggest using the controls offered by the user interface to select your query time frame.

However, the DQL statement allows you to override the UI selection by using the `from` or `to` parameter to specify your intended time range.
Unless specified in the application or in the API, the default timeframe is 2 hours.

This example with relative time ranges queries logs from the last two hours:

```dql
fetch logs, from:now() - 2h
```

This example queries logs from the last 24 hours, excluding the last two hours:

```dql
fetch logs, from:now() - 24h, to:now() - 2h
```

You can also use absolute time ranges with the `timeframe` parameter:

```dql
fetch logs, timeframe:"2021-10-20T00:00:00Z/2021-10-28T12:00:00Z"
```

### Filter by Boolean expression

Narrow down the requested records with `filter`. Use operators like `==` or `!=` to include or exclude fields with specific values. Functions like `endsWith` or `contains` let you include fields that end with or contain a specific string.

```dql
fetch logs, from:now() - 2h
| filter loglevel == "SEVERE" or loglevel == "ERROR" and not endsWith(log.source,"audit.log")
```

### Select a subset of fields

```dql
fetch logs
| fields timestamp, loglevel, log.source, content
```

### Order results with sort

By default, the sort command sorts records in ascending order. In the following example, we sort results in descending order.

```dql
fetch logs
| filter loglevel == "SEVERE" or loglevel == "ERROR"
| fields timestamp, loglevel, dt.process.name, host.name, content
| limit 5
| sort timestamp desc
```

### Aggregations

This example calculates the number of `booking.process.started` events. Intentionally only business days and hours (Mon-Fri, 8:00 AM to 5:00 PM) are accepted by the aggregation.

```dql
fetch bizevents
| filter event.type=="booking.process.started"
| fieldsAdd hour=formatTimestamp(timestamp,format:"hh"), day_of_week=formatTimestamp(timestamp,format:"EE")
| filterOut (day_of_week == "Sat" or day_of_week == "Sun") or (toLong(hour) <= 08 or toLong(hour) >= 17)
| summarize numStarts = count(), by:{product}
```

### Aggregations over time

DQL provides dedicated commands such as `makeTimeseries` to aggregate a list of raw event records into a chartable timeseries. Let's observe the logs grouped by the log level and a 5-minute aggregation interval:

```dql
fetch logs
| filter loglevel == "SEVERE" or loglevel == "ERROR"
| makeTimeseries count = count(), by:loglevel, interval:5m
```

### Learn DQL App

You can learn DQL through hands-on experience with interactive tutorials in the Learn DQL App. You can use the app, if you are a customer with access to Dynatrace SaaS environment or if you are a registered member of the Dynatrace Community. You can also sign up for a 15 day free trial to try out the app. To find out more about the Learn DQL app see the [Dynatrace Hub﻿](https://www.dynatrace.com/hub/detail/learn-dql/?query=learn+dql&filter=all). To access the app visit [Discover Dynatrace﻿](https://wkf10640.apps.dynatrace.com/ui/apps/dynatrace.learndql/).

# Part 2 - Language fundamentals

Syntax, types and operators. Read this before the command and function references.

## Syntax and language reference

*Source: https://docs.dynatrace.com/docs/platform/grail/dynatrace-query-language/dql-reference*

A DQL query contains at least one or more [commands](https://docs.dynatrace.com/docs/platform/grail/dynatrace-query-language/commands), each of which returns tabular output containing records (lines or rows) and fields (columns). All commands are sequenced by a | (pipe). Data flows or is piped from one command to the next. The data is filtered or manipulated at each step and then streamed into the following step.

### DQL Syntax

The syntax can be described as follows:

`command parameter,.. [, optionalparameter],... | command …`

A syntactically valid example of a DQL query is:

```dql
fetch bizevents | summarize count()
```

A DQL command consists of mandatory and optional parameters which are comma-separated:

`summarize [field=] aggregation [, ...] [, by:{ [field=] groupexpression [, ...]}]`

- Mandatory parameters

	- aggregation
- Optional parameters

	- field
	- groupexpression

The required parameter is `aggregation`. For this command to be syntactically valid, at least one call to an `aggregation function` has to be specified.

```dql
| summarize count()
```

Optionally, an assignment by using the equals sign `(=)` overrides the default field name from `count()` to `event_count`.

```dql
| summarize event_count = count()
```

The optional `by:` parameter defines a list of `groupexpression`. The output will have as many records as there are distinct values of all the `groupexpression`.

```dql
| summarize event_count = count(), by:{country=client.loc_cc, customer}
```

### Field naming rules

DQL Syntax verification applies the following naming rules:

- Field names can use any sequence of Unicode characters.
- Field names using any character other than `a-zA-Z0-9_.` must be enclosed in backticks.
- Field names starting with any character other than `a-zA-Z_` must be enclosed in backticks.
- Backslash `\` is used as escape character.
- You need to escape backticks and backslashes in the field name.

Examples of valid field names are:

- `dt.entity.host`
- `location_US_EAST_1`
- ``my host*`` — must be enclosed in backticks
- ``LOCAL_MACHINE\\Software`` — uses a single backslash in the field name

### Parameters

Parameters for commands or functions have to be separated with a comma. Optional parameters need to be named.

Parameters can be:

- a value or an expression (for example: `now()-1h`)
- an execution block (for example: `[fetch logs]`). The execution block holds a sub-query.
- a group of parameters (see below)

#### Parameter groups

If several parameters, either mandatory or optional, belong together, you should group them with curly braces (`{}`). This is especially important if the group is named. Using curly braces doesn't affect the data type. If you choose to group your parameters, you won't be able to use `DQL operators` with them.

The below example shows two groups of parameters. The first group holds the aggregations (not named), while the second group holds the fields by which to summarize (`by:`).

```dql
| summarize {min(value), max(value)}, by:{field1, field2}
```

### Sequential data processing

The following DQL query uses seven pipeline steps to get from raw log data to an aggregated table showing performance statistics for task execution.

- **Line 1**

```dql
fetch logs, from:now()-10m
```

You retrieve the log data using the `fetch` command. In addition, the optional `from:` parameter specifies the query start timestamp.

- **Line 2**

```dql
// fetched all logs from the last hour: now() – 1h to now()
```

Commented out line. This line will be omitted in query execution.

- **Line 3**

```dql
| filter endsWith(log.source, "pgi.log")
```

The `filter` command filters the log records based on the `endsWith` function that retrieves log files whose names end with the predefined string (the `pgi.log` string).

- **Line 4**

```dql
| parse content, "LD IPADDR:ip ':' LONG:payload SPACE LD 'HTTP_STATUS' SPACE INT:http_status LD (EOL| EOS)"
```

We use the `parse` command to extract key-value pairs containing execution statistics out of the raw log text string. In this case, it adds the `IP address`, `payload` and `http_status` fields to the result and transforms their data types into required formats.

- **Line 5, 6, 7, 8**

```dql
| summarize total_payload = sum(payload),
            failedRequests = countIf(http_status >= 400),
            successfulRequests = countIf(http_status < 400),
            by:{ip, host.name}
```

The `summarize` command is a key element of DQL as it allows multiple aggregations across one or more fields. This query groups the results by `ip` and `host.name`. The retrieved records include the total value of payload, calculated using the `sum` function, and two columns calculated using the `countif` function:

	- a column with numbers of failed requests (defined as those having `http_status` >=400)
	- a column with numbers of successful requests (defined as those having `http_status` <400)

	This query groups the retrieved records by `ip` and `host.name`.
- **Line 9**

```dql
|fieldsAdd total_payload_MB = total_payload/1000000
```

With the [`fieldsAdd`](https://docs.dynatrace.com/docs/platform/grail/dynatrace-query-language/commands#fields-add) command, you add a new field showing the total payload converted into megabytes, basing on a mathematical expression.

- **Line 10**

```dql
|fields ip, host.name, failedRequests, successfulRequests, total_payload_MB
```

With the `fields` command, you can determine which fields you need to retrieve.

- **Line 11**

```dql
| sort failedRequests desc
```

The `sort` command is used to finalize the result. In this case, the results are sorted according to the number of failed requests, from the highest to lowest.

### DQL key building blocks

- [Commands](https://docs.dynatrace.com/docs/platform/grail/dynatrace-query-language/commands)
- [Functions](https://docs.dynatrace.com/docs/platform/grail/dynatrace-query-language/functions)

Functions can be used to perform any desired computation on fields of [DQL commands](https://docs.dynatrace.com/docs/platform/grail/dynatrace-query-language/commands).

- `Data types`

The Dynatrace Query Language operates with strongly typed data: functions and operators accept only declared types of data. The type is assigned to data during parsing or by using casting functions. DQL also recognizes value types expressed in literal notation (for example, using constant values in functions).

## DQL data types

*Source: https://docs.dynatrace.com/docs/platform/grail/dynatrace-query-language/data-types*

The Dynatrace Query Language operates with strongly typed data: the functions and operators accept only declared types of data. The type is assigned to data during parsing or by using casting functions. DQL also recognizes value types expressed in literal notation (for example, using constant values in functions).

### Primitive types

#### Boolean

Boolean has only two possible values: `true` and `false`.

- **Literal notation**

A Boolean value can be expressed using either uppercase or lowercase letters: `true`, `TRUE`, `false`, `FALSE`

- **Converting to Boolean**

	- Converts string values `true`, `TRUE` to a `true` Boolean value, and other values to `false`.
	- Converts numeric value `0` to Boolean `false`. Converts other numeric values to Boolean `true`.

```dql
...
| fields toBoolean("true"), toBoolean("TrUe"), toBoolean("1"), toBoolean(3), toBoolean("test"), toBoolean(0)
```

- **Expressions**

```dql
boolean_expr1 AND boolean_expr2
boolean_expr1 OR boolean_expr2
boolean_expr1 XOR boolean_expr2
NOT boolean_expr
```

#### Long

The signed long has a minimum value of -2^63 and a maximum value of 2^63-1.

- **Literal notation**

LONG can be expressed in decimal or hexadecimal notation:

**decimal:** `-9223372036854775808` to `9223372036854775807`

**hexadecimal:** `0x0` to `0xFFFFFFFFFFFFFFFF`

- **Converting to Long**

```dql
..
| fields toLong("83457264009472472"), toLong(30), toLong(25.34)
```

#### Double

Double-precision 64-bit IEEE 754 floating point.

- **Literal notation**

**decimal:** `2.34`
**scientific:** `2.4e2`

- **Converting to Double**

Converts numeric values and expressions to a double value.

```dql
...
| fields toDouble("1234.5"), toDouble(4+3/2)
```

#### Timestamp

A reference to a point in time with the precision of a nanosecond.

The primary usage for time expressions is the specification of a custom query timeframe in the DQL query string:

```dql
fetch logs, from:-2h, to:-20m
```

**Functions and comparison**

```dql
...
| fields time = toTimestamp("2022-08-01T12:00:00+01:00")
| fieldsAdd time == now(), time > now()-10d, newTime = time + 3d
```

#### Timeframe

A specific time frame with a start time and an end time as timestamps with nanosecond precision.
To execute the full query result including nanoseconds, change the visualization of the data in Notebooks to raw.

```dql
data record(tf = timeframe(from:now()-2h, to:now()))
| fields tf, tf[start], tf[end]
```

#### Duration

A duration between two timestamps, consisting of an amount and a time unit.

```dql
...
| fields duration = 1s
```

**Time literals**

The following time literals can be used to express durations:

- `ns`: nanoseconds
- `ms`: milliseconds
- `s`: seconds
- `m`: minutes
- `h`: hours
- `d`: days
- `w`: weeks
- `M`: months
- `q`: quarters
- `y`: years

1When you use `d` in calculations, it is treated as a calendar day, otherwise it represents a duration of `24h`.

**Calendar durations**

You can use calendar durations (`d`, `w`, `M`, `q` and `y`) in calculations as shown in the example below, but not as field values.

```dql
fetch logs, from: now()-1M+2w
```

**Creating a duration**

In many cases, a parsed numeric value semantically represents a duration. The `duration()` function allows the creation of a field of type `duration` with the intended unit using the available time literals.

```dql
...
| fields dur = 62
| fieldsAdd dur_ms = duration(dur, unit:"ms")
| fieldsAdd dur_ms > 50ms
```

**Converting to duration**

Converting a nanoseconds value to a `duration`:

```dql
...
...
| fields dur = toDuration(62*1000000000*60*60*24)
| fieldsAdd dur > 60d
```

Converting the period between timestamp1 and timestamp2 to a `duration`:

To illustrate, we calculate the age of the latest log message seen from a specific host.

```dql
...
...
fetch logs
| filter dt.entity.host == "HOST-DD5679D1A0C6426C"
| sort timestamp desc
| limit 1
| fields timestamp, age_message = now()-timestamp
```

#### String

Sequence of characters with a specified character set.

- **Literal notation**

Enclose the string in double quotes. Escape double quote in the string with a backslash `\` if needed. A string can contain single quotes.

Optionally, you can enclose strings in triple quotes, such as """someString""".

	- Inside triple quotes, no escaping is necessary.
	- Triple quotes are not allowed as part of the string. In such a scenario, you can use the standard strings or the `concat` function.
- **Converting to String**

All DQL datatypes can be converted to a string:

```dql
...
| fields toString(toBoolean(1)), toString(array(1,2,3)), toString(1), toString(toTimestamp(now())), toString(toIpAddress("192.168.0.1"))
```

#### IpAddress

Represents an IPv4 or IPv6 address.

#### UID

A data type that is used to represent 64-bit identifiers and 128-bit identifiers.

You can use the following DQL functions to create `UID` data:

- `uid64`
- `uid128`
- `toUid`

### Complex types

#### Array

A data structure that contains a sequence of values, each identified by index.

- **Accessing array elements**

```dql
...
| fieldsAdd int_array = array(1,2,2,3,4,5)
| fields first_element = int_array[0], fifth_element = int_array[4]
```

- **Comparing arrays**

Only the equals operator `==` can be directly used on arrays.

```dql
...
| ...
| fields a=array(1,2), b=array(1,2,3), c=array("a","b"), d=toArray("c,d")
| fields a == b, arraySize(b) > arraySize(c)
```
See the complete list of `DQL array functions` for further information.

#### Record

A set of key-value pair data whose value can be any DQL data type.

- **Accessing RECORD Elements**

Data elements can be accessed by the key:

```dql
...
| fields person = record({name="john", age=33, address=record({city="Atlanta", pcode="30308"})})
| fields person[name], person[address][pcode]
```

- **Converting to RECORD**

The function `record(expression,...)` converts one or more expressions returning any data type to `RECORD`:

```dql
...
| fields t = record(a=1+2,b=3,c=toString(timestamp))
```

> **Important - Parsing:**
>
> Parsing JSON or key-value pair strings results in `RECORD` data.

```dql
STRUCTURE{matcher_expr, ...}:fieldname
JSON{matcher_expr, ...}:fieldname
KVP{matcher_expr, ...}:fieldname
$subpattern:fieldname
```

- **Parsing Key-value pair data**

```dql
...
| fields str = "name=\"john\"; age=33; city=\"Atlanta\""
| parse str, "KVP{LD:key'='(LONG:valueLong | STRING:valueStr)'; '?}:person"
| fields person[name], person[age], person[city]
```

- **Parsing JSON data**

```dql
...
| fields str = "{\"type\":\"update\",\"host\":\"CI_preprod_1\",\"version\":\"10.2.2367\"}"
| parse str,"JSON:event"
| fields event[type], event[host], event[version]
```

## DQL operators

*Source: https://docs.dynatrace.com/docs/platform/grail/dynatrace-query-language/operators*

> **Reading the compatibility matrices below:** a type name in a cell means the operation is allowed and produces that type, `yes` means allowed, and `no` means not allowed. (The source pages show this as green check and red cross icons.)

The following table shows a list of all the DQL operators.

| Operator | Description |
| --- | --- |
| `+` | Addition |
| `-` | Subtraction or arithmetic negation |
| `*` | Multiplication |
| `/` | Division |
| `%` | Modulo |
| `<` | Less than |
| `<=` | Less than or equal to |
| `>` | Greater than |
| `>=` | Greater than or equal to |
| `==` | Equals |
| `!=` | Does not equal |
| `not` | Logical NOT (negation) |
| `and` | Logical AND |
| `or` | Logical OR |
| `xor` | Logical XOR (exclusive or) |
| `in` | Subquery comparison |
| `@` | Time alignment |
| `~` | Search |

The precedence for the operators is as follows (from strongest to weakest):

- `-` (arithmetic negation)
- `*`, `/`, `%`
- `@`
- `+`, `-` (subtraction)
- `~`
- `==`, `!=`, `>`, `>=`, `<`, `<=`
- `in`
- `not`
- `and`
- `xor`
- `or`

### Arithmetic operators

You can use arithmetic operators with numbers, represented by both the types `long` or `double`. In addition, some operators support the types `timestamp`, `timeframe`, `duration` or `ip`.

| Operator | Description | Example |
| --- | --- | --- |
| `+` | Addition | `2 + 2.5` |
| `-` | Subtraction | `0.2 - 0.11` |
| `*` | Multiplication | `4 * 5`, `60 * 1s` |
| `/` | Division | `10 / 2`, `1h / 60` |
| `%` | Modulo | `4 % 2` |
| `-` | Arithmetic negation | `-1` |

#### ADDITION

| ADDITION | Long | Double | String | Boolean | Timestamp | Duration | Timeframe | Binary | IP | UID | Array | Record |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Long | long | double | no | no | no | no | no | no | IP | no | no | no |
| Double | double | double | no | no | no | no | no | no | IP | no | no | no |
| String | no | no | no | no | no | no | no | no | no | no | no | no |
| Boolean | no | no | no | no | no | no | no | no | no | no | no | no |
| Timestamp | no | no | no | no | no | timestamp | no | no | no | no | no | no |
| Duration | no | no | no | no | timestamp | duration | timeframe | no | no | no | no | no |
| Timeframe | no | no | no | no | no | timeframe | no | no | no | no | no | no |
| Binary | no | no | no | no | no | no | no | no | no | no | no | no |
| IP | IP | IP | no | no | no | no | no | no | IP | no | no | no |
| UID | no | no | no | no | no | no | no | no | no | no | no | no |
| Array | no | no | no | no | no | no | no | no | no | no | no | no |
| Record | no | no | no | no | no | no | no | no | no | no | no | no |

#### SUBTRACTION

| SUBTRACTION | Long | Double | String | Boolean | Timestamp | Duration | Timeframe | Binary | IP | UID | Array | Record |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Long | long | double | no | no | no | no | no | no | no | no | no | no |
| Double | double | double | no | no | no | no | no | no | no | no | no | no |
| String | no | no | no | no | no | no | no | no | no | no | no | no |
| Boolean | no | no | no | no | no | no | no | no | no | no | no | no |
| Timestamp | no | no | no | no | duration | timestamp | no | no | no | no | no | no |
| Duration | no | no | no | no | no | duration | no | no | no | no | no | no |
| Timeframe | no | no | no | no | no | timeframe | no | no | no | no | no | no |
| Binary | no | no | no | no | no | no | no | no | no | no | no | no |
| IP | IP | IP | no | no | no | no | no | no | IP | no | no | no |
| UID | no | no | no | no | no | no | no | no | no | no | no | no |
| Array | no | no | no | no | no | no | no | no | no | no | no | no |
| Record | no | no | no | no | no | no | no | no | no | no | no | no |

#### MULTIPLICATION

| MULTIPLICATION | Long | Double | String | Boolean | Timestamp | Duration | Timeframe | Binary | IP | UID | Array | Record |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Long | long | double | no | no | no | duration | no | no | no | no | no | no |
| Double | double | double | no | no | no | duration, rounded to full nanos | no | no | no | no | no | no |
| String | no | no | no | no | no | no | no | no | no | no | no | no |
| Boolean | no | no | no | no | no | no | no | no | no | no | no | no |
| Timestamp | no | no | no | no | no | no | no | no | no | no | no | no |
| Duration | duration | duration, rounded to full nanos | no | no | no | no | no | no | no | no | no | no |
| Timeframe | no | no | no | no | no | no | no | no | no | no | no | no |
| Binary | no | no | no | no | no | no | no | no | no | no | no | no |
| IP | no | no | no | no | no | no | no | no | no | no | no | no |
| UID | no | no | no | no | no | no | no | no | no | no | no | no |
| Array | no | no | no | no | no | no | no | no | no | no | no | no |
| Record | no | no | no | no | no | no | no | no | no | no | no | no |

#### DIVISION

> **Note - Integer division:**
>
> When you divide a `long` value by another `long` value using the `/` operator, the result is also a `long` value, and any fractional part is discarded. To get a result with the fractional part (a `double` value), you need to convert or cast at least one of the operands to `double` (e.g., by using the `toDouble` function).

| DIVISION | Long | Double | String | Boolean | Timestamp | Duration | Timeframe | Binary | IP | UID | Array | Record |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Long | long | double | no | no | no | no | no | no | no | no | no | no |
| Double | double | double | no | no | no | no | no | no | no | no | no | no |
| String | no | no | no | no | no | no | no | no | no | no | no | no |
| Boolean | no | no | no | no | no | no | no | no | no | no | no | no |
| Timestamp | no | no | no | no | no | no | no | no | no | no | no | no |
| Duration | duration rounded to full nanos | duration rounded to full nanos | no | no | no | double | no | no | no | no | no | no |
| Timeframe | no | no | no | no | no | no | no | no | no | no | no | no |
| Binary | no | no | no | no | no | no | no | no | no | no | no | no |
| IP | no | no | no | no | no | no | no | no | no | no | no | no |
| UID | no | no | no | no | no | no | no | no | no | no | no | no |
| Array | no | no | no | no | no | no | no | no | no | no | no | no |
| Record | no | no | no | no | no | no | no | no | no | no | no | no |

> **Note:**
>
> The data type resulting from the operation is indicated in parentheses in the table above.

#### MODULO

| MODULO | Long | Double | String | Boolean | Timestamp | Duration | Timeframe | Binary | IP | UID | Array | Record |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Long | long | double | no | no | no | no | no | no | no | no | no | no |
| Double | double | double | no | no | no | no | no | no | no | no | no | no |
| String | no | no | no | no | no | no | no | no | no | no | no | no |
| Boolean | no | no | no | no | no | no | no | no | no | no | no | no |
| Timestamp | no | no | no | no | no | no | no | no | no | no | no | no |
| Duration | no | no | no | no | no | duration | no | no | no | no | no | no |
| Timeframe | no | no | no | no | no | no | no | no | no | no | no | no |
| Binary | no | no | no | no | no | no | no | no | no | no | no | no |
| IP | no | no | no | no | no | no | no | no | no | no | no | no |
| UID | no | no | no | no | no | no | no | no | no | no | no | no |
| Array | no | no | no | no | no | no | no | no | no | no | no | no |
| Record | no | no | no | no | no | no | no | no | no | no | no | no |

#### ARITHMETIC NEGATION

| NEGATION | Long | Double | String | Boolean | Timestamp | Duration | Timeframe | Binary | IP | UID | Array | Record |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| SELF | long | double | no | no | no | duration | no | no | no | no | no | no |

### Comparison operators

| Operator | Description | Example |
| --- | --- | --- |
| `<` | Less than | `8 < 9`, `now()-1m < now()` |
| `<=` | Less than or equal to | `4 <= 5` |
| `>` | Greater than | `5 > 4`, `"a" > "A"` |
| `>=` | Greater than or equal to | `4 >=4` |

#### Comparison operators (<, <=, >, >=)

- ( Applicable ) - `true` or `false` based on the result of the operator
- ( Not applicable ) - `null`

| <, <=, >, >= | Long | Double | String | Boolean | Timestamp | Duration | Timeframe | Binary | IP | UID | Array | Record |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Long | yes | yes | no | no | no | no | no | no | no | no | no | no |
| Double | yes | yes | no | no | no | no | no | no | no | no | no | no |
| String | no | no | yes | no | no | no | no | no | no | no | no | no |
| Boolean | no | no | no | no | no | no | no | no | no | no | no | no |
| Timestamp | no | no | no | no | yes | no | no | no | no | no | no | no |
| Duration | no | no | no | no | no | yes | no | no | no | no | no | no |
| Timeframe | no | no | no | no | no | no | no | no | no | no | no | no |
| Binary | no | no | no | no | no | no | no | no | no | no | no | no |
| IP | no | no | no | no | no | no | no | no | yes | no | no | no |
| UID | no | no | no | no | no | no | no | no | no | no | no | no |
| Array | no | no | no | no | no | no | no | no | no | no | no | no |
| Record | no | no | no | no | no | no | no | no | no | no | no | no |

### Equality operators

| Operator | Description | Example |
| --- | --- | --- |
| `==` | Equals | `2 == 2` |
| `!=` | Does not equal | `1 != 2` |

Equality comparisons (`==`, `!=`) use a tri-state boolean algebra (`true`, `false`, `null`). This means that if any side of the equality comparison is `null`, the overall result of the comparison is `null`.
There are four DQL functions that cover scenarios where missing or `null` records need to be retrieved:

- The `isTrueOrNull` function
- The `isFalseOrNull` function
- The `isNull` function
- The `isNotNull` function

For example, the below query that uses basic filtering does not provide records with `null` or missing values:

```dql
fetch logs
| filter log.source != "logsourcename" // does not provide the records where `log.source` is null or missing
```

However, using the `isTrueOrNull` function includes those records with `null` and missing values:

```dql
fetch logs
| filter isTrueOrNull(log.source != "logsourcename") // also provides the records where `log.source` is null or missing
```

#### Equality operators (==, !=)

- ( Not applicable ) - `false` for non-comparable types in case of `==` operator, `true` for non-compatible types in case of `!=` operator
- ( Applicable ) - `true` or `false` based on the result of the operator
- `null` - if one of the operands is `null`
- `null == null` - `null`

| ==, != | Long | Double | String | Boolean | Timestamp | Duration | Timeframe | Binary | IP | UID | Array | Record |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Long | yes | yes | no | no | no | no | no | no | no | no | no | no |
| Double | yes | yes | no | no | no | no | no | no | no | no | no | no |
| String | no | no | yes | no | no | no | no | no | no | no | no | no |
| Boolean | no | no | no | yes | no | no | no | no | no | no | no | no |
| Timestamp | no | no | no | no | yes | no | no | no | no | no | no | no |
| Duration | no | no | no | no | no | yes | no | no | no | no | no | no |
| Timeframe | no | no | no | no | no | no | yes | no | no | no | no | no |
| Binary | no | no | no | no | no | no | no | yes | no | no | no | no |
| IP | no | no | no | no | no | no | no | no | yes | no | no | no |
| UID | no | no | no | no | no | no | no | no | no | yes | no | no |
| Array | no | no | no | no | no | no | no | no | no | no | yes | no |
| Record | no | no | no | no | no | no | no | no | no | no | no | yes |

### Logical operators

| Operator | Description | Example (yields true) |
| --- | --- | --- |
| `not` | Logical NOT (negation) - Negates a logical state | `not 2==1` |
| `and` | Logical AND (multiplication) - Yields `true` if both operands are `true`. | `not 2==1 and 1<2` |
| `or` | Logical OR (addition) - Yields `true` if one of the operands is `true`, regardless of the other operand. | `1 < 2 or 1 > 2` |
| `xor` | Logical XOR (exclusive OR) - Yields `true` if one of the operands is `true`, but `false` in case both are `true`. | `1 < 2 xor 1 > 2` |

The behavior of logical operators follows the tri-state boolean logic.

- **AND**

	- `true` AND `null` = `null`
	- `null` AND `true` = `null`
	- `false` AND `null` = `false`
	- `null` AND `false` = `false`
	- `null` AND `null` = `null`
- **OR**

	- `true` OR `null` = `true`
	- `null` OR `true` = `true`
	- `false` OR `null` = `null`
	- `null` OR `false` = `null`
	- `null` OR `null` = `null`
- **XOR**

	- `true` XOR `null` = `null`
	- `null` XOR `true` = `null`
	- `false` XOR `null` = `null`
	- `null` XOR `false` = `null`
	- `null` XOR `null` = `null`
- **NOT**

	- NOT `null` = `null`

### Iterative expressions

Iterative expressions allow you to perform element-wise operations on arrays without expanding them into separate records.

The core mechanism behind iterative expressions is the `[]` operator appended to an array, which can be referenced by a field name or any array expression in general. Writing `myArray[]` tells DQL to iterate over each element of `myArray`. You can also access nested fields within arrays of records using the syntax `myArray[][fieldName]`, which iterates over each record in the array and extracts the specified field. Similarly, you can also use nested arrays and iterate along one dimension such as with `myArray[][0]`.

DQL provides iterative functions such as `iAny()` and `iCollectArray()`, that consume the per-element results. `iIndex()` is a companion function available in any iterative expression that returns the 0-based integer index of the current element.

**How iterative expressions work**

When DQL encounters an iterative expression, it follows these steps:

1. Identify all `[]` references to determine which arrays drive the iteration.
2. Determine the iteration length by the size of the array(s) referenced by `[]`. If multiple arrays are referenced, they must all have the same length, otherwise the result is `null`.
3. Evaluate the expression for each index by substituting the `i`-th element of each `[]` referenced array.
4. Process results: pass the per-index results to the enclosing iterative function, or `iCollectArray()` if no iterative function is present.

###### Implicit wrapping

When an iterative expression appears outside of an explicit iterative function, such as `iAny()` or `iCollectArray()`, DQL implicitly wraps it in `iCollectArray()`. This means the per-element results are automatically collected into a new array.

In other words, these two statements are equivalent:

```dql
| fieldsAdd a[] * b[]
```

```dql
| fieldsAdd iCollectArray(a[] * b[])
```

Both evaluate `a[i] * b[i]` for each index `i` and collect the results into an array. This implicit wrapping allows you to write concise element-wise expressions directly in DQL without always spelling out `iCollectArray(...)`.

###### Element-wise evaluation

When arrays are referenced with `[]`, DQL performs element-wise operations. The implicit `iCollectArray()` wrapping applies in the following example as well:

```dql
data record(a = array(1, 2, 3), b = array(10, 20, 30)),
     record(a = array(1, 2, 3), b = array(10, 20)),
     record(a = array(1, 2, 3), b = null)
| fieldsAdd a[] * b[]
```

Query result:

| a | b | a[] * b[] |
| --- | --- | --- |
| `[1, 2, 3]` | `[10, 20, 30]` | `[10, 40, 90]` |
| `[1, 2, 3]` | `[10, 20]` | `null` |
| `[1, 2, 3]` | `null` | `null` |

The iterative expression evaluates to `null` for records where `a` and `b` are not both arrays of equal size.

#### iAny

Checks an iterative boolean expression. Returns `true` if the expression evaluated to `true` for at least one element, `false` if it was never `true` (non-boolean values are treated as `false`), or `null` if all elements are `null`.

###### Example 1: Check for any array element to match a condition

```dql
data record(a = array(1, 2, 3)),
     record(a = array(4, 5, 6))
| fieldsAdd iAny(a[] >= 4)
```

Query result:

| a | iAny(a[] >= 4) |
| --- | --- |
| `[1, 2, 3]` | `false` |
| `[4, 5, 6]` | `true` |

###### Example 2: Evaluate an array of records

```dql
data record(a = array(record(b = 1), record(b = 2), record(b = 3))),
     record(a = array(record(b = 4), record(b = 5), record(b = 6)))
| fieldsAdd iAny(a[][b] >= 4)
```

Query result:

| a | iAny(a[][b] >= 4) |
| --- | --- |
| [**b:** `1`, **b:** `2`, **b:** `3`] | `false` |
| [**b:** `4`, **b:** `5`, **b:** `6`] | `true` |

###### Example 3: Find out if any or all elements do not match a condition

```dql
data record(technologies = array("Java", "Python")),
     record(technologies = array("Go", "Rust")),
     record(technologies = array(null, null))
| fieldsAdd no_java = not iAny(technologies[] == "Java"),
            any_but_java = iAny(not technologies[] == "Java")
```

Query result:

| technologies | no_java | any_but_java |
| --- | --- | --- |
| `[Java, Python]` | `false` | `true` |
| `[Go, Rust]` | `true` | `true` |
| `[null, null]` | `null` | `null` |

When all array elements are `null`, both expressions return `null`. `iAny` cannot resolve to `true` or `false` without at least one definitive value. Consequently, records with fully `null` arrays will never pass a `filter iAny(...)` regardless of where `not` is placed.

###### Example 4: Check if all elements of an array are inside another array

This pattern uses double negation: `not in(needle[], haystack)` is `true` for each element of `needle` that is absent from `haystack`. `iAny(...)` returns `true` if at least one element is missing. Negating the whole result with `not` means the expression is `true` only when no element is missing — that is, all elements of `needle` are contained in `haystack`.

```dql
data record(needle = array(1, 2), haystack = array(1, 2, 3)),
     record(needle = array(3, 4), haystack = array(1, 2, 3))
| fieldsAdd not iAny(not in(needle[], haystack))
```

Query result:

| needle | haystack | not iAny(not in(needle[], haystack)) |
| --- | --- | --- |
| `[1, 2]` | `[1, 2, 3]` | `true` |
| `[3, 4]` | `[1, 2, 3]` | `false` |

#### iCollectArray

Collects the results of an iterative expression into a new array. Returns `null` if the expression can't be evaluated (for example, when referenced arrays differ in length or any referenced array is `null`).

###### Example 1: Collect per-element results into a new array

```dql
data record(a = array(1, 2, 3), b = array(10, 20, 30))
| fieldsAdd iCollectArray(a[] + b[])
```

Query result:

| a | b | iCollectArray(a[] + b[]) |
| --- | --- | --- |
| `[1, 2, 3]` | `[10, 20, 30]` | `[11, 22, 33]` |

###### Example 2: Process fields from an array of records

```dql
data record(services = array(record(name = "auth", latency = 12),
                             record(name = "gateway", latency = 8),
                             record(name = "cache", latency = 5)))
| fieldsAdd total_latency = arraySum(iCollectArray(services[][latency]))
| fieldsAdd service_names = iCollectArray(services[][name])
```

Query result:

| services | total_latency | service_names |
| --- | --- | --- |
| [**name:** `auth` **latency:** `12`, **name:** `gateway` **latency:** `8`, **name:** `cache`, **latency:** `5`] | `25` | `[auth, gateway, cache]` |

For `total_latency` it is important to place `iCollectArray()` inside `arraySum(...)`. Otherwise `iCollectArray()` would be implicitly added enclosing `arraySum()`. For `service_names`, explicitly adding `iCollectArray(...)` is optional.

###### Example 3: Element-wise operation on two arrays with `null` fallback

```dql
data record(a = array(1, 2, 3), b = array(10, 20, 30)),
     record(a = array(1, 2, 3), b = null)
| fieldsAdd c = if(isNotNull(b), iCollectArray(a[] * b[]), else: a)
```

Query result:

| a | b | c |
| --- | --- | --- |
| `[1, 2, 3]` | `[10, 20, 30]` | `[10, 40, 90]` |
| `[1, 2, 3]` | `null` | `[1, 2, 3]` |

It is important to add `iCollectArray()` explicitly within the `if(...)` function. Otherwise, the whole `if()` function gets evaluated repeatedly, and the iterative expression evaluates to `null` when `a` or `b` are not arrays or are not the same size.

#### iIndex

Returns the 0-based integer index of the current element in the enclosing iterative expression. Use it to pair each array element with its position or to compute index-dependent transformations.

> **Note:**
>
> `iIndex()` only works in expressions where at least one iterative expression (`[]`) is present.

###### Example 1: Pair each element with its index

```dql
data record(a = array(2, 3, 7, 7, 1))
| fieldsAdd a_indexed = record(value = a[], index = iIndex())
```

Query result:

| a | a_indexed |
| --- | --- |
| `[2, 3, 7, 7, 1]` | [**index:** `0` **value:** `2`, **index:** `1` **value:** `3`, **index:** `2` **value:** `7`, **index:** `3` **value:** `7`, **index:** `4` **value:** `1`] |

###### Example 2: Expand an array with its indices

```dql
data record(a = array(2, 3, 7, 7, 1))
| fields a = record(value = a[], index = iIndex())
| expand a
| fields index = a[index], value = a[value]
```

Query result:

| index | value |
| --- | --- |
| `0` | `2` |
| `1` | `3` |
| `2` | `7` |
| `3` | `7` |
| `4` | `1` |

### Operators for subqueries

#### in

The `in` comparison operator evaluates the occurrence of a value returned by the left side's expression within a list of values returned by the right side's DQL subquery.

**Syntax**

`expression in [execution block]`

**Usage and constraints**

| Name | Type | Mandatory | Constraints | Description |
| --- | --- | --- | --- | --- |
| left side | expression | yes | Either a field identifier or an expression. | The element to be found in the list returned by the right side's subquery. |
| right side | execution block | yes | It has to return a single field providing a list of values. | The DQL Subquery which returns the list of values to compare against. |

**Example**

This example shows how to use the `in` keyword for filtering a host metric for the host's attribute:

```dql
timeseries avg(dt.host.cpu.usage), filter:dt.entity.host in [fetch dt.entity.host
 | fieldsAdd tags
 | expand tags
 | filter tags == "ServiceNow" | fields id]
```

### Time alignment

The `@` operator aligns a timestamp to the provided time unit. It rounds down the timestamp to the beginning of the time unit.

##### Syntax

`[timestamp|duration|calendarDuration] @ unit`

##### Left side

On the left side of the `@` operator, you can use a `timestamp` expression, a `duration` expression, or a calendar duration.

If you use the `@` operator without an expression on the left side, the operator will use the timestamp expression `now()` and will align the current time to the time unit. For example, `@h` is the beginning of the current hour, and equivalent to `now()@h`. Expressions of type `duration` and calendar durations are considered as an offset to `now()`.

For example, `-2M@..`. is equivalent to `(now() - 2M)@...`.

##### Right side

The time unit can be any DQL supported `duration unit` including `s` (second), `m` (minute), `h` (hour), or a calendar duration unit like `d` (day), `w` (week), `M` (month), `q` (quarter), and `y` (year).

Duration units (`h`, `m`, `s`, `ms`, `us`, and `ns`) allow to add a factor, for example, `@3h`.

Leaving the factor out is equivalent to setting it to `1`. Note the following constraints when adding such factor:

- `h` supports all divisors of `24`: `1h`, `2h`, `3h`, `4h`, `6h`, `8h`, `12h`, `24h`. `@24h` is similar to `@1d` but might differ in the case of daylight-saving times.
- `m` and `s` support all divisors of `60`: `1m`, `2m`, `3m`, `4m`, `5m`, `6m`, `10m`, `12m`, `15m`, `20m`, `30m`, `60m`, and equivalently for `s`.
- `ms`, `us`, and `ns` support all divisors of `1000`.

By default, the week unit `w` uses the first day of the week as defined by your configured locale.
To explicitly specify the first day of the week, you can use the following time units:

- `w0` (Sunday)
- `w1` (Monday)
- `w2` (Tuesday)
- `w3` (Wednesday)
- `w4` (Thursday)
- `w5` (Friday)
- `w6` (Saturday)
- `w7` (Sunday)

For example, `@w1` means midnight of Monday of the current week.

###### Examples

For the following examples, the current time is Wednesday, 04 September 2024, 14:47:05+0200.

| Time modifier | Description | Resulting time |
| --- | --- | --- |
| `-2h@h` | 2 hours ago, aligned to the hour | Wednesday, 04 September 2024, 12:00:00+0200 |
| `-1d@d` | Yesterday, aligned to the day | Tuesday, 03 September 2024, 00:00:00+0200 |
| `-7d@d` | 7 days ago, aligned to the day | Wednesday, 28 August 2024, 00:00:00+0200 |
| `@w0` | Start of this week, from Sunday | Sunday, 01 September 2024, 00:00:00+0200 |
| `@w1` | Start of this week, from Monday | Monday, 02 September 2024, 00:00:00+0200 |
| `@M` | Start of this month | Sunday, 01 September 2024, 00:00:00+0200 |
| `-1M@M` | Start of last month | Thursday, 01 August 2024, 00:00:00+0200 |
| `@q` | Start of this quarter | Monday, 01 July 2024, 00:00:00+0200 |
| `@y` | Start of this year | Monday, 01 January 2024, 00:00:00+0100 |

### Search

You can use the `~` operator in expressions to match the value of an expression against a given search string. The performed comparison is case-insensitive and supports pattern matching using wildcards. The `~` operator returns a `boolean` value: `true` in case of a match, and `false` otherwise.

##### Syntax

`expression ~ "string literal"`

##### Left side

You can use any expression on the left side of the `~` operator. For details on how different data types work with this operator, see the [Returns](https://docs.dynatrace.com#search-returns) section.

##### Right side

The string literal to search for. It can be one of the following:

- A search string without a wildcard (`*`). For example:

```dql
content ~ "error"
```

- A search string with wildcard (`*`) characters. For example:

```dql
user ~ "*dynatrace.com"
```
A search string supports a maximum of 64 wildcard characters. Consecutive wildcards (for example, `**`) aren't supported.

##### Returns

###### Search strings without wildcards

The `~` operator searches the value as a string token inside a string. Its behavior depends on the data type of the expression on the left side:

- If the expression is of type `string`, the operator searches the value as a token inside the string. It's case-insensitive. For example, `"Hello World"` matches `~"world"`, but `"HelloWorld"` doesn't.
- If the expression is of type `long`, `double`, `smartscape ID`, `IP address`, or `UID`, the operator only matches if the string representation of its value is equal to the search string. For example, the IP address `192.0.0.1` matches `~"192.0.0.1"`, but not `~"192"`.
- If the expression is of type `array`, each element is checked. The operator matches if at least one of the elements in the array does.
- If the expression is of type `record`, the operator matches if any field name or value matches.
- If the expression is of type `boolean`, `timestamp`, `duration`, or `binary`, the result is always false.

| Expression type | Expression value | Operation | Result | Note |
| --- | --- | --- | --- | --- |
| String | `"Hello WORLD!"` | `~"world"` | `true` | |
| String | `"helloWorld"` | `~"World"` | `false` | `helloWorld` is one token since there are no separators. |
| String | `"192.168.0.7"` | `~"192"` | `true` | As it’s a string, the field has four tokens. |
| IP | `192.168.0.7` | `~"192"` | `false` | Only strings are tokenized. |
| IP | `192.168.0.7` | `~"192.168.0.7"` | `true` | The value is auto-converted, so there's an exact match. |
| Long | `12` | `~"12"` | `true` | The value is auto-converted, so there's an exact match. |
| UID | `uuid(1,2)` | `~"00000000-0000-0001-0000-000000000002"` | `true` | The value is not tokenized, but can be auto-converted. |
| Smartscape ID | `smartscapeId("HOST", 1)` | `~"HOST-0000000000000001"` | `true` | The value is auto-converted. |
| Smartscape ID | `smartscapeId("HOST", 1)` | `~"host-0000000000000001"` | `false` | For a Smartscape ID, the check is case-sensitive. |
| Smartscape ID | `smartscapeId("HOST", 1)` | `~"HOST"` | `false` | The value isn't tokenized. |
| Record | `record(firstName="John",lastName="Doe")` | `~"john"` | `true` | Search also works in nested fields. |
| Record | `record(firstName="John",lastName="Doe")` | `~"lastName"` | `true` | Search also works in the names of nested fields. |
| Record | `record(firstName="John",lastName="Doe")` | `~"name"` | `false` | `firstName` and `lastName` are one token since they don't contain separators. |
| Record | `record(first name="John",last name="Doe")` | `~"name"` | `true` | Search also works in the names of nested fields. |
| Array | `array(1,2,3,5,8,13)` | `~"3"` | `true` | One element of the array is 3, which can be auto-converted to match `~"3"`. |
| Boolean | `true` | `~"true"` | `false` | Booleans aren't supported. |
| Duration | `1h` | `~"1h"` | `false` | Durations aren't supported. |

###### Search strings with wildcards

The `~` operator searches the pattern in the tokens of a string. Its behavior depends on the data type of the expression on the left side:

- If the expression is of type `string`, the result is true if at least one of the tokens matches the pattern.
- If the expression is of type `array`, the result is true if one of the elements of the array matches the pattern.
- If the expression is of type `record`, the result is true if the name or value of a nested field matches the pattern.
- If the expression is of any other type (`long`, `double`, `smartscapeId`, `IP address`, `UID`, `boolean`, `timestamp`, `duration`, or `binary`) patterns aren't supported and the result is always `false`.

| Expression type | Expression value | Operation | Result | Note |
| --- | --- | --- | --- | --- |
| String | `"AuthenticationError"` | `~"*error"` | `true` | |
| String | `"There was an AuthenticationError"` | `~"authentication*"` | `true` | |
| String | `"There was an NoAuthenticationError"` | `~"authentication*"` | `false` | |
| String | `"helloWorld"` | `~"*ow*"` | `true` | |
| String | `"hello world"` | `~"*ow*"` | `false` | |
| String | `"192.168.0.7"` | `~"192.168.*"` | `true` | It matches as it's a string and not an IP address. |
| Record | `record(firstName="John",lastName="Doe")` | `~"*name"` | `true` | The string matches the name of the nested field in the record. |
| Record | `record(firstName="John",lastName="Doe")` | `~"*do*"` | `true` | The string matches the record. |
| Array | `array("hello", "world", "myCustomName")` | `~"my*"` | `true` | The string matches within the array. |
| IP | `192.168.0.7` | `~"192*"` | `false` | Only strings allow patterns. |
| Long | `192` | `~"1*"` | `false` | Only strings allow patterns. |
| Smartscape ID | `smartscapeId("HOST", 1)` | `~"HOST*"` | `false` | Only strings allow patterns. |
| Boolean | `true` | `~"t*"` | `false` | Only strings allow patterns. |
| Duration | `1h` | `~"*h"` | `false` | Only strings allow patterns. |
