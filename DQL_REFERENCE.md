# Dynatrace Query Language (DQL) - complete reference

Reference for writing DQL, the query language of Dynatrace Grail. Assembled from the
official Dynatrace documentation on 2026-07-24. Every section names the
page it came from, so any claim here can be checked against the source.

Contents: all 31 DQL commands and all 217 DQL
functions with full syntax, parameters and worked examples; the Grail data model;
query performance practice; example queries for logs, metrics, problems, business
events and security data; and the Semantic Dictionary field names.

## DQL in one page

A DQL query starts with a data source and pipes records through commands:

```dql
fetch logs, bucket:{"astroshop_log_*"}, from:-1d@d, samplingRatio:10
| filter loglevel == "ERROR" and k8s.namespace.name ~ "astroshop"
| parse content, "ipaddr:ip ld ' POST ' ld:action ' HTTP/1.1 ' long:status ld"
| filter action == "/cart" or action == "/cart/checkout"
| summarize count = count(), by:{ ip, log.source }
| sort count desc
| limit 5
```

That is the recommended shape, in the recommended order: narrow the data
source, filter, reduce fields, transform, aggregate, then sort and limit last.

**Data sources you can `fetch`**, as used throughout this reference: `logs`,
`spans`, `events`, `bizevents`, `security.events`, `dt.davis.problems`,
`dt.davis.events`, `dt.entity.<type>` (for example `dt.entity.host`,
`dt.entity.service`, `dt.entity.process_group`), and `metrics` (though metrics
are normally read with `timeseries`, not `fetch`).

**The shapes you will use most:**

```dql
// metrics as a chart
timeseries avail = avg(dt.host.disk.avail), by:{dt.entity.host}, from:-24h

// non-metric records as a chart
fetch logs
| filter loglevel == "ERROR"
| makeTimeseries count(default: 0), by:{k8s.namespace.name}, interval:1h

// aggregate to a table
fetch spans, samplingRatio:100
| summarize c = count(), by:{ span.kind, code.namespace, code.function }

// enrich from another data object
fetch logs
| lookup [ fetch dt.entity.host ],
    sourceField: dt.entity.host,
    lookupField: id,
    fields: { host.name = entity.name }

// test an expression without touching stored data
data record(a = "DQL", b = "is", c = "awesome!")
| fieldsAdd concat(a, b, c, delimiter: " ")
```

**Matching:** `==` and `!=` when the value is known, `~` for partial or unknown
values (`k8s.container.name ~ "core*"`), `matchesPhrase(content, "...")` for
text in log content. String functions are case-sensitive unless you pass
`caseSensitive: false`.

**Timeframes:** `from:-2h`, `from:-1d@d` (aligned to the day), or explicit
`from:`/`to:` timestamps. If you omit them the query uses the timeframe of the
surrounding context.

## How to use this reference

- DQL is a pipeline language: a query is a sequence of commands separated by `|`,
  each taking records in and passing records out.
- Every code block tagged `dql` is a query as published by Dynatrace; tables titled
  "Query result" show the output that query produces.
- Field names come from the Semantic Dictionary (the field reference section). A query
  that invents field names parses fine and returns nothing, so check names there.
- The two indexes below name every command and every function, so they are the fastest
  way to find out whether a capability exists at all.

## Command index

All 31 DQL commands, grouped as the documentation groups them. Full syntax and examples are in the commands reference.

**Data source commands**

| Name | Description |
| --- | --- |
| [`data`](#data-dql-data-source-command) | Generates sample data during query runtime. |
| [`describe`](#describe-dql-data-source-command) | Describes the on-read schema extraction definition for a given data object. |
| [`fetch`](#fetch-dql-data-source-command) | Loads data from the specified resource. |
| [`fieldsSnapshot`](#fieldssnapshot-dql-data-source-command) | Returns a snapshot of the fields present in records of the specified data object. |
| [`load`](#load-dql-data-source-command) | Loads data from the specified resource. It's used with [lookup data](#lookup-data-in-grail). |

**Metric commands**

| Name | Description |
| --- | --- |
| [`timeseries`](#timeseries-dql-metric-command) | Combines loading, filtering and aggregating metrics data into a time series output. |
| [`metrics`](#metrics-dql-metric-command) | Retrieves metric series. |

**Filter and search commands**

| Name | Description |
| --- | --- |
| [`dedup`](#dedup-dql-filter-and-search-command) | Removes duplicates from a list of records. |
| [`filter`](#filter-dql-filter-and-search-command) | Reduces the number of records in a list by keeping only those records that match the specified condition. |
| [`filterOut`](#filterout-dql-filter-and-search-command) | Removes records that match a specific condition. |
| [`search`](#search) | Searches for records that match the specified search condition. |

**Selection and modification commands**

| Name | Description |
| --- | --- |
| [`fields`](#fields-dql-selection-and-modification-command) | Keeps only specified fields. |
| [`fieldsAdd`](#fieldsadd-dql-selection-and-modification-command) | Evaluates an expression and appends or replaces a field. |
| [`fieldsKeep`](#fieldskeep-dql-selection-and-modification-command) | Keeps selected fields. |
| [`fieldsRemove`](#fieldsremove-dql-selection-and-modification-command) | Removes fields from the result. |
| [`fieldsRename`](#fieldsrename-dql-selection-and-modification-command) | Renames a field. |

**Extraction and parsing commands**

| Name | Description |
| --- | --- |
| [`parse`](#parse-dql-extraction-and-parsing-command) | Parses a record field and puts the result into one or more fields as specified in the pattern. |

**Ordering commands**

| Name | Description |
| --- | --- |
| [`limit`](#limit-dql-ordering-command) | Limits the number of returned records. |
| [`sort`](#sort-dql-ordering-command) | Sorts the records. |

**Structuring commands**

| Name | Description |
| --- | --- |
| [`expand`](#expand-dql-structuring-command) | Expands an array into separate records. |
| [`fieldsFlatten`](#fieldsflatten-dql-structuring-command) | Extracts/flattens fields from a nested record. |

**Aggregation commands**

| Name | Description |
| --- | --- |
| [`fieldsSummary`](#fieldssummary-dql-aggregation-command) | Calculates the cardinality of field values that the specified fields have. |
| [`makeTimeseries`](#maketimeseries-dql-aggregation-command) | Creates timeseries from the data in the stream. |
| [`summarize`](#summarize-dql-aggregation-command) | Groups together records that have the same values for a given field and aggregates them. |

**Correlation and join commands**

| Name | Description |
| --- | --- |
| [`append`](#append-dql-correlation-and-join-command) | Appends a given list of records by the records returned by a sub-query. |
| [`join`](#join-dql-correlation-and-join-command) | Joins all records from the source and the sub-query as long as they fulfill the join condition. |
| [`joinNested`](#joinnested-dql-correlation-and-join-command) | Adds matching results from the sub-query as an array of nested records. |
| [`lookup`](#lookup-dql-correlation-and-join-command) | Adds fields from a subquery to the source table by finding a match between a field in the source table and the lookup table. |

**Smartscape commands**

| Name | Description |
| --- | --- |
| [`smartscapeNodes`](#smartscapenodes-dql-smartscape-command) | Loads Smartscape nodes using a type pattern (use `*` for all types). |
| [`smartscapeEdges`](#smartscapeedges-dql-smartscape-command) | Loads Smartscape edges using an edge type pattern (use `*` for all types). |
| [`traverse`](#traverse-dql-smartscape-command) | Traverses source nodes to target nodes in the specified direction, following edge types defined by edgeTypes. |

## Function index

All 217 DQL functions. Full syntax and examples are in the functions reference.

**Aggregation functions**

| Name | Description |
| --- | --- |
| [`avg`](#avg-dql-aggregation-function) | Calculates the average value of a field for a list of records. |
| [`collectArray`](#collectarray-dql-aggregation-function) | Collects the values of the provided field into an array. |
| [`collectDistinct`](#collectdistinct-dql-aggregation-function) | Collects distinct values of the provided field into an array. |
| [`correlation`](#correlation-dql-aggregation-function) | Calculates the Pearson correlation of two numeric fields for a list of records. |
| [`count`](#count-dql-aggregation-function) | Counts the total number of records. |
| [`countDistinct`](#countdistinct-dql-aggregation-function) | Calculates the cardinality of unique values of a field for a list of records. |
| [`countDistinctApprox`](#countdistinctapprox-dql-aggregation-function) | Calculates the cardinality of unique values of a field for a list of records based on a stochastic estimation. |
| [`countDistinctExact`](#countdistinctexact-dql-aggregation-function) | Calculates the cardinality of unique values for the provided expression up to a maximum of 1M distinct values. |
| [`countIf`](#countif-dql-aggregation-function) | Counts the number of records that match the condition. |
| [`max`](#max-dql-aggregation-function) | Calculates the maximum value of a field for a list of records. |
| [`median`](#median-dql-aggregation-function) | Calculates the median of an expression. |
| [`min`](#min-dql-aggregation-function) | Calculates the minimum value of a field for a list of records. |
| [`percentile`](#percentile-dql-aggregation-function) | Calculates a given percentile of an expression. |
| [`percentiles`](#percentiles-dql-aggregation-function) | Calculates the given percentiles of an expression. |
| [`percentileFromSamples`](#percentilefromsamples-dql-aggregation-function) | Calculates a given percentile of an array expression. |
| [`percentRank`](#percentrank-dql-aggregation-function) | Calculates the percentile rank for a given value. |
| [`stddev`](#stddev-dql-aggregation-function) | Calculates the standard deviation of a field for a list of records. |
| [`sum`](#sum-dql-aggregation-function) | Calculates the sum of a field for a list of records. |
| [`takeAny`](#takeany-dql-aggregation-function) | Returns any non-null value of a field for a list of records. |
| [`takeFirst`](#takefirst-dql-aggregation-function) | Returns the first value of a field for a list of records. |
| [`takeLast`](#takelast-dql-aggregation-function) | Returns the last value of a field for a list of records. |
| [`takeMax`](#takemax-dql-aggregation-function) | Returns the maximum value of a field for a list of records. |
| [`takeMin`](#takemin-dql-aggregation-function) | Returns the minimum value of a field for a list of records. |
| [`variance`](#variance-dql-aggregation-function) | Calculates the variance of a field for a list of records. |

**String functions**

| Name | Description |
| --- | --- |
| [`concat`](#concat-dql-string-function) | Concatenates the expressions into a single string. |
| [`contains`](#contains-dql-string-function) | Searches the string expression for a substring. |
| [`decodeUrl`](#decodeurl-dql-string-function) | Returns a URL-decoded string. |
| [`encodeUrl`](#encodeurl-dql-string-function) | Encodes a URL string. |
| [`endsWith`](#endswith-dql-string-function) | Checks if a string expression ends with a suffix. |
| [`escape`](#escape-dql-string-function) | Returns an escaped string. |
| [`getCharacter`](#getcharacter-dql-string-function) | Returns the character at a given position from a string expression. |
| [`indexOf`](#indexof-dql-string-function) | Returns the index of the first occurrence of a substring in a string expression. |
| [`jsonField`](#jsonfield-dql-string-function) | Parses a JSON string and extracts one value selected by its name. |
| [`jsonPath`](#jsonpath-dql-string-function) | Parses a JSON string and extracts one value selected by a JSONPath expression. |
| [`lastIndexOf`](#lastindexof-dql-string-function) | Returns the index of the last occurrence of a substring in a string expression. |
| [`levenshteinDistance`](#levenshteindistance-dql-string-function) | Computes the Levenshtein distance between two input strings. |
| [`like`](#like-dql-string-function) | Tests if a string expression matches a pattern. |
| [`lower`](#lower-dql-string-function) | Converts a string to lowercase. |
| [`matchesPattern`](#matchespattern-dql-string-function) | Tests if a string expression matches the DPL pattern. |
| [`matchesPhrase`](#matchesphrase-dql-string-function) | Matches a phrase against the input string expression using token matchers. |
| [`matchesValue`](#matchesvalue-dql-string-function) | Searches records for a specific value in a given attribute. Returns true or false. |
| [`parse`](#parse-dql-extraction-and-parsing-command) | Extracts a single value from a string as specified in the pattern or a record if there are multiple named matchers. |
| [`parseAll`](#parseall-dql-string-function) | Extracts several values from a string as specified in the pattern. |
| [`punctuation`](#punctuation-dql-string-function) | Extracts punctuation characters out of an input string. |
| [`replacePattern`](#replacepattern-dql-string-function) | Replaces each substring of a string that matches the DPL pattern with the given string. |
| [`replaceString`](#replacestring-dql-string-function) | Replaces each substring of a string with a given string |
| [`splitByPattern`](#splitbypattern-dql-string-function) | Splits a string into an array at each occurrence of the DPL pattern. |
| [`splitString`](#splitstring-dql-string-function) | Splits a string according to the parameters set. |
| [`startsWith`](#startswith-dql-string-function) | Checks if a string expression starts with a prefix. Returns true if does, false otherwise. |
| [`stringLength`](#stringlength-dql-string-function) | Returns the length of a string expression. |
| [`substring`](#substring-dql-string-function) | Gets a code unit range using a start index (inclusive) and an end index (exclusive). |
| [`trim`](#trim-dql-string-function) | Removes leading and trailing whitespaces. |
| [`unescape`](#unescape-dql-string-function) | Returns an unescaped string. |
| [`unescapeHtml`](#unescapehtml-dql-string-function) | Unescapes HTML in a string by replacing ASCII characters with HTML syntax. |
| [`upper`](#upper-dql-string-function) | Converts a string to uppercase. |

**Conversion and casting functions**

| Name | Description |
| --- | --- |
| [`asArray`](#asarray-dql-conversion-and-casting-function) | Returns array value if the value is array, otherwise, returns null. |
| [`asBinary`](#asbinary-dql-conversion-and-casting-function) | Returns binary value (byte array) if the value is binary, otherwise, returns null. |
| [`asBoolean`](#asboolean-dql-conversion-and-casting-function) | Returns boolean value if the value is boolean, otherwise, returns null. |
| [`asDouble`](#asdouble-dql-conversion-and-casting-function) | Returns double value if the value is double, otherwise, returns null. |
| [`asDuration`](#asduration-dql-conversion-and-casting-function) | Returns duration value if the value is duration, otherwise, returns null. |
| [`asIp`](#asip-dql-conversion-and-casting-function) | You can use this function to cast to an IP address. |
| [`asLong`](#aslong-dql-conversion-and-casting-function) | Returns long value if the value is long, otherwise, null. |
| [`asNumber`](#asnumber-dql-conversion-and-casting-function) | Returns same value if the value is integer, long, double, otherwise. returns null. |
| [`asRecord`](#asrecord-dql-conversion-and-casting-function) | Returns record value if the value is record, otherwise, returns null. |
| [`asString`](#asstring-dql-conversion-and-casting-function) | Returns string value if the value is string, otherwise, returns null. |
| [`asTimeframe`](#astimeframe-dql-conversion-and-casting-function) | Returns timeframe value if the value is timeframe, otherwise. returns null. |
| [`asTimestamp`](#astimestamp-dql-conversion-and-casting-function) | Returns timestamp value if the value is timestamp, otherwise, returns null. |
| [`asUid`](#asuid-dql-conversion-and-casting-function) | Returns a uid value if the value is a uid, otherwise, returns null. |
| [`decode`](#decode-dql-conversion-and-casting-function) | The decode functions allow decoding an encoded string representation into a plain string or binary data. |
| [`encode`](#encode-dql-conversion-and-casting-function) | The encode functions allow encoding binary data and plain strings into an encoded string representation. |
| [`getHighBits`](#gethighbits-dql-conversion-and-casting-function) | Extracts the most significant bits of a uid value or IP address. |
| [`getLowBits`](#getlowbits-dql-conversion-and-casting-function) | Extracts the least significant bits of a uid value or IP address. |
| [`hexStringToNumber`](#hexstringtonumber-dql-conversion-and-casting-function) | Converts a hexadecimal string to a number. |
| [`isUid128`](#isuid128-dql-conversion-and-casting-function) | Tests if a uid value is of subtype uid128. |
| [`isUid64`](#isuid64-dql-conversion-and-casting-function) | Tests if a uid value is of subtype uid64. |
| [`isUuid`](#isuuid-dql-conversion-and-casting-function) | Tests if a uid value is of subtype uuid. |
| [`numberToHexString`](#numbertohexstring-dql-conversion-and-casting-function) | Converts a number to a hexadecimal string. |
| [`toArray`](#toarray-dql-conversion-and-casting-function) | Returns the value if it is an array. |
| [`toBoolean`](#toboolean-dql-conversion-and-casting-function) | Converts a value to Boolean if the value is of a suitable type. |
| [`toDouble`](#todouble-dql-conversion-and-casting-function) | Converts a value to double if the value is of a suitable type. |
| [`toDuration`](#toduration-dql-conversion-and-casting-function) | Converts a value to duration if the value is of a suitable type. |
| [`toIp`](#toip-dql-conversion-and-casting-function) | You can use this function to convert an expression to an IP address. |
| [`toLong`](#tolong-dql-conversion-and-casting-function) | Converts a value to long if the value is of a suitable type. |
| [`toString`](#tostring-dql-conversion-and-casting-function) | Returns the string representation of a value. |
| [`toTimeframe`](#totimeframe-dql-conversion-and-casting-function) | Converts a value to timeframe if the value is of a suitable type. |
| [`toTimestamp`](#totimestamp-dql-conversion-and-casting-function) | Converts a value to timestamp if the value is of a suitable type. |
| [`toUid`](#touid-dql-conversion-and-casting-function) | Converts a value to uid if the value is of a suitable type. |
| [`type`](#type-dql-conversion-and-casting-function) | Returns the type of value as a string. |
| [`uid128`](#uid128-dql-conversion-and-casting-function) | Creates a uid of subtype uid128 from two long expressions. |
| [`uid64`](#uid64-dql-conversion-and-casting-function) | Creates a uid of subtype uid64 from a long expression. |
| [`uuid`](#uuid-dql-conversion-and-casting-function) | Creates a uid of subtype uuid from two long expressions. |
| [`smartscapeId`](#smartscapeid-dql-conversion-and-casting-function) | Creates a smartscapeId from the given string and long expression. |
| [`asSmartscapeId`](#assmartscapeid-dql-conversion-and-casting-function) | Returns smartscapeId value if the value is `smartscapeId`, otherwise returns `null`. |
| [`toSmartscapeId`](#tosmartscapeid-dql-conversion-and-casting-function) | Converts a value to `smartscapeId` if the value is of a suitable type. |

**Conditional functions**

| Name | Description |
| --- | --- |
| [`coalesce`](#coalesce-dql-conditional-function) | Returns the first non-null argument, if any, otherwise null. |
| [`if`](#if-dql-conditional-function) | Evaluates the condition, and returns the value of either the then or else parameter. |

**Boolean functions**

| Name | Description |
| --- | --- |
| [`isFalseOrNull`](#isfalseornull-dql-boolean-function) | Evaluates if an expression is false or null. |
| [`isNotNull`](#isnotnull-dql-boolean-function) | Tests if a value is not null. |
| [`isNull`](#isnull-dql-boolean-function) | Tests if a value is null. |
| [`isTrueOrNull`](#istrueornull-dql-boolean-function) | Evaluates if an expression is true or null. |

**Time functions**

| Name | Description |
| --- | --- |
| [`duration`](#duration) | Creates a duration from the given amount and time unit. |
| [`formatTimestamp`](#formattimestamp-dql-time-function) | Formats a given timestamp according to a format string using a given pattern. |
| [`getDayOfMonth`](#getdayofmonth-dql-time-function) | Extracts the day of the month from a timestamp. |
| [`getDayOfWeek`](#getdayofweek-dql-time-function) | Extracts the day of the week from a timestamp. |
| [`getDayOfYear`](#getdayofyear-dql-time-function) | Extracts the day of the year from a timestamp. |
| [`getEnd`](#getend-dql-time-function) | Extracts the end timestamp from a timeframe. |
| [`getHour`](#gethour-dql-time-function) | Extracts the hour from a timestamp. |
| [`getMinute`](#getminute-dql-time-function) | Extracts the minute from a timestamp. |
| [`getMonth`](#getmonth-dql-time-function) | Extracts the month from a timestamp. |
| [`getStart`](#getstart-dql-time-function) | Extracts the start timestamp from a timeframe. |
| [`getSecond`](#getsecond-dql-time-function) | Extracts the second from a timestamp. |
| [`getYear`](#getyear-dql-time-function) | Extracts the year from a timestamp. |
| [`getWeekOfYear`](#getweekofyear-dql-time-function) | Extracts the week of the year from a timestamp. |
| [`now`](#now-dql-time-function) | Returns the current time as a fixed timestamp of the query start. |
| [`timeframe`](#timeframe) | Creates a timeframe structure from the given start and end timestamps. |
| [`timestamp`](#timestamp) | Creates a timestamp using provided values in mandatory parameters. |
| [`timestampFromUnixMillis`](#timestampfromunixmillis-dql-time-function) | Creates a timestamp from the given milliseconds since Unix epoch. |
| [`timestampFromUnixNanos`](#timestampfromunixnanos-dql-time-function) | Creates a timestamp from the given nanoseconds since Unix epoch. |
| [`timestampFromUnixSeconds`](#timestampfromunixseconds-dql-time-function) | Creates a timestamp from the given seconds since Unix epoch. |
| [`unixMillisFromTimestamp`](#unixmillisfromtimestamp-dql-time-function) | Converts a timestamp into milliseconds since Unix epoch. |
| [`unixNanosFromTimestamp`](#unixnanosfromtimestamp-dql-time-function) | Converts a timestamp into nanoseconds since Unix epoch. |
| [`unixSecondsFromTimestamp`](#unixsecondsfromtimestamp-dql-time-function) | Converts a timestamp into seconds since Unix epoch. |

**Array functions**

| Name | Description |
| --- | --- |
| [`array`](#array) | Creates an array from the list of given parameters. |
| [`arrayAvg`](#arrayavg-dql-array-function) | Returns the average of an array. |
| [`arrayConcat`](#arrayconcat-dql-array-function) | Concatenates multiple arrays into a single array. |
| [`arrayCumulativeSum`](#arraycumulativesum-dql-array-function) | Returns the cumulative sum, also known as the running total, of the elements of the input array. |
| [`arrayDelta`](#arraydelta-dql-array-function) | Returns an array where each element is the difference from the previous non-null element. |
| [`arrayDiff`](#arraydiff-dql-array-function) | Calculates the element-wise difference between consecutive elements in an array. |
| [`arrayDistinct`](#arraydistinct-dql-array-function) | Returns the array without duplicates. |
| [`arrayElement`](#arrayelement-dql-array-function) | Extracts a single element with the given index from an array. |
| [`arrayFirst`](#arrayfirst-dql-array-function) | Returns the first non-null element of an array. |
| [`arrayFlatten`](#arrayflatten-dql-array-function) | Returns a flattened array. |
| [`arrayIndexOf`](#arrayindexof-dql-array-function) | Returns position of the first member in the array, which is equal to the given value. |
| [`arrayLast`](#arraylast-dql-array-function) | Returns the last non-null element of an array. |
| [`arrayLastIndexOf`](#arraylastindexof-dql-array-function) | Returns position of the last member in the array, which is equal to the given value. |
| [`arrayMax`](#arraymax-dql-array-function) | Returns the biggest number of an array. |
| [`arrayMedian`](#arraymedian-dql-array-function) | Returns the median of the members of an array. |
| [`arrayMin`](#arraymin-dql-array-function) | Returns the smallest number of an array. |
| [`arrayMovingAvg`](#arraymovingavg-dql-array-function) | Replaces each element of the input array with the average of current and previous elements within the window. |
| [`arrayMovingMax`](#arraymovingmax-dql-array-function) | Replaces each element of the input array with the maximum of current and previous elements within the window. |
| [`arrayMovingMin`](#arraymovingmin-dql-array-function) | Replaces each element of the input array with the minimum of current and previous elements within the window. |
| [`arrayMovingSum`](#arraymovingsum-dql-array-function) | Replaces each element of the input array with the sum of current and previous elements within the window. |
| [`arrayPercentile`](#arraypercentile-dql-array-function) | Calculates a given percentile of an array. |
| [`arrayRemoveNulls`](#arrayremovenulls-dql-array-function) | Returns the array where null elements are removed. |
| [`arrayReverse`](#arrayreverse-dql-array-function) | Returns the array with elements in reversed order. |
| [`arraySize`](#arraysize-dql-array-function) | Returns the size of an array. |
| [`arraySlice`](#arrayslice-dql-array-function) | Extracts a slice from the input array using a `from` index (inclusive) and a `to` index (exclusive). |
| [`arraySort`](#arraysort-dql-array-function) | Returns the array with elements sorted in ascending order by default. |
| [`arraySum`](#arraysum-dql-array-function) | Returns the sum of an array. |
| [`arraytoString`](#arraytostring-dql-array-function) | Converts an array into a string. |

**Vector distance functions**

| Name | Description |
| --- | --- |
| [`vectorL1Distance`](#vectorl1distance-dql-vector-distance-function) | Calculates the taxicab distance between numeric array expressions. |
| [`vectorL2Distance`](#vectorl2distance-dql-vector-distance-function) | Calculates the Euclidean distance between numeric array expressions. |
| [`vectorCosineDistance`](#vectorcosinedistance-dql-vector-distance-function) | Calculates the cosine distance between numeric array expressions. |
| [`vectorInnerProductDistance`](#vectorinnerproductdistance-dql-vector-distance-function) | Calculates the negative dot product between numeric array expressions. |

**Network functions**

| Name | Description |
| --- | --- |
| [`ip`](#ip-dql-network-function) | You can use this function to create an IP address. |
| [`ipIn`](#ipin-dql-network-function) | This function can be used to check if a list of IP addresses or an IP network (e.g. 127.0.0.1/8) contains particular IP addresses |
| [`ipIsLinkLocal`](#ipislinklocal-dql-network-function) | Checks if an IP address is a link-local IP address. |
| [`ipIsLoopback`](#ipisloopback-dql-network-function) | Checks if an IP address is a loopback IP address. |
| [`ipIsPrivate`](#ipisprivate-dql-network-function) | Checks if an IP address is a private IP address. |
| [`ipIsPublic`](#ipispublic-dql-network-function) | Checks if an IP address is a public IP address. |
| [`ipMask`](#ipmask-dql-network-function) | You can use this function to mask an IP address with given bits. |
| [`isIp`](#isip-dql-network-function) | Checks if an expression is an IPv4/v6 address. |
| [`isIpV4`](#isipv4-dql-network-function) | Checks if an expression is an IPv4 address. |
| [`isIpV6`](#isipv6-dql-network-function) | Checks if an expression is an IPv6 address. |

**Hash functions**

| Name | Description |
| --- | --- |
| [`hashCrc32`](#hashcrc32-dql-hash-function) | Returns a CRC32 hash for a given string expression. |
| [`hashMd5`](#hashmd5-dql-hash-function) | Computes the MD5 hash for a given string expression. |
| [`hashSha1`](#hashsha1-dql-hash-function) | Computes the SHA-1 hash for a given string expression. |
| [`hashSha256`](#hashsha256-dql-hash-function) | Returns a SHA-256 hash for the given expression. |
| [`hashSha512`](#hashsha512-dql-hash-function) | Returns a SHA-512 hash for the given expression. |
| [`hashXxHash32`](#hashxxhash32-dql-hash-function) | Returns a xxHash32 hash for a given string expression. |
| [`hashXxHash64`](#hashxxhash64-dql-hash-function) | Returns a xxHash64 hash for a given string expression. |

**Bitwise functions**

| Name | Description |
| --- | --- |
| [`bitwiseAnd`](#bitwiseand-dql-bitwise-function) | Calculates the bitwise and between two long expressions. |
| [`bitwiseCountOnes`](#bitwisecountones-dql-bitwise-function) | Counts the bits assigned to one of the long expressions. |
| [`bitwiseNot`](#bitwisenot-dql-bitwise-function) | Inverts the bits included in the long expression. |
| [`bitwiseShiftLeft`](#bitwiseshiftleft-dql-bitwise-function) | Shifts the long expressions by the number of given bits to the left. |
| [`bitwiseShiftRight`](#bitwiseshiftright-dql-bitwise-function) | Shifts the long expression by number of given bits to the right. |
| [`bitwiseOr`](#bitwiseor-dql-bitwise-function) | Calculates the bitwise or between two long expressions. |
| [`bitwiseXor`](#bitwisexor-dql-bitwise-function) | Calculates the bitwise xor between two long expressions. |

**Mathematical functions**

| Name | Description |
| --- | --- |
| [`abs`](#abs-dql-mathematical-function) | Returns the absolute value of numeric_expression. |
| [`acos`](#acos-dql-mathematical-function) | Computes arc cosine of expression. |
| [`asin`](#asin-dql-mathematical-function) | Computes arc sine of expression. |
| [`atan`](#atan-dql-mathematical-function) | Computes the arc tangent of expression. |
| [`atan2`](#atan2-dql-mathematical-function) | Computes the angle theta from the conversion of rectangular coordinates (x, y) to polar coordinates (r, theta). |
| [`bin`](#bin-dql-mathematical-function) | Rounds values down to a multiple of a given numeric bin size. |
| [`ceil`](#ceil-dql-mathematical-function) | Calculates the smallest (closest to negative infinity) double value greater than or equal to the numeric_expression; is equal to a mathematical integer. |
| [`cos`](#cos-dql-mathematical-function) | Computes the trigonometric cosine of an angle expression (in radians). |
| [`cosh`](#cosh-dql-mathematical-function) | Computes the hyperbolic cosine of an angle expression. |
| [`cbrt`](#cbrt-dql-mathematical-function) | Calculates the real cubic root of a numeric expression. |
| [`degreeToRadian`](#degreetoradian-dql-mathematical-function) | Converts the numeric expression of an angle in degrees to an approximately equivalent angle as expressed in radians. |
| [`e`](#e-dql-mathematical-function) | Returns Euler’s number. |
| [`exp`](#exp-dql-mathematical-function) | Calculates the exponential function e^x, where e is the Euler's number and x is a numeric expression. |
| [`floor`](#floor-dql-mathematical-function) | Calculates the largest (closest to positive infinity) double value less than or equal to the numeric_expression; and is equal to a mathematical integer. |
| [`hypotenuse`](#hypotenuse-dql-mathematical-function) | Returns sqrt (x^2 + y^2). |
| [`log`](#log-dql-mathematical-function) | Calculates the natural logarithm (the base is e, the Euler's number) of a numeric expression. |
| [`log1p`](#log1p-dql-mathematical-function) | Calculates log(1+x), where log is the natural logarithm and x is a numeric expression. |
| [`log10`](#log10-dql-mathematical-function) | Calculates the decadic (common) logarithm (the base is 10) of a numeric expression. |
| [`pi`](#pi-dql-mathematical-function) | Returns the constant value of PI (Archimedes’ number). |
| [`power`](#power-dql-mathematical-function) | Raises a numeric expression to a given power. |
| [`radianToDegree`](#radiantodegree-dql-mathematical-function) | Converts the numeric expression of an angle in radians to an approximately equivalent angle as expressed in degrees. |
| [`random`](#random-dql-mathematical-function) | Creates a random double value. |
| [`range`](#range-dql-mathematical-function) | Aligns the given value/timestamp to value range based on the provided alignment parameter. |
| [`round`](#round-dql-mathematical-function) | Rounds any numeric value to the specified number of decimal places. |
| [`signum`](#signum-dql-mathematical-function) | Returns the signum (sign) result of an argument. |
| [`sin`](#sin-dql-mathematical-function) | Computes the trigonometric sine of angle expression (in radians). |
| [`sinh`](#sinh-dql-mathematical-function) | Computes the hyperbolic sine of expression. |
| [`sqrt`](#sqrt-dql-mathematical-function) | Computes the positive square root of a numeric expression. |
| [`tan`](#tan-dql-mathematical-function) | Computes the trigonometric tangent of angle expression (in radians). |
| [`tanh`](#tanh-dql-mathematical-function) | Computes the hyperbolic tangent of expression. |

**Join functions**

| Name | Description |
| --- | --- |
| [`lookup`](#lookup-dql-correlation-and-join-command) | Returns a record from a subquery (the lookup table) producing a match between a field in the source table (sourceField) and a field in the lookup table (lookupField). |
| [`getNodeName`](#getnodename-dql-join-function) | Returns the Smartscape node name. |
| [`getNodeField`](#getnodefield-dql-join-function) | Returns the field value for a Smartscape node. |

**General functions**

| Name | Description |
| --- | --- |
| [`classicEntitySelector`](#classicentityselector-dql-general-function) | Returns entities matching the specified entity selector. |
| [`entityAttr`](#entityattr-dql-general-function) | Returns the attribute value for an entity. |
| [`entityName`](#entityname-dql-general-function) | Returns the name of an entity. |
| [`exists`](#exists-dql-general-function) | Tests if a field exists. |
| [`in`](#in) | Tests if a value is a member of an array. |
| [`record`](#record) | Creates a record from the keys and values of the parameter. |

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

DQL provides dedicated commands such as [makeTimeseries](#maketimeseries-dql-aggregation-command) to aggregate a list of raw event records into a chartable timeseries. Let's observe the logs grouped by the log level and a 5-minute aggregation interval:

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

The required parameter is `aggregation`. For this command to be syntactically valid, at least one call to an [aggregation function](#aggregation-functions) has to be specified.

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

If several parameters, either mandatory or optional, belong together, you should group them with curly braces (`{}`). This is especially important if the group is named. Using curly braces doesn't affect the data type. If you choose to group your parameters, you won't be able to use [DQL operators](#dql-operators) with them.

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

You retrieve the log data using the [`fetch`](#fetch-dql-data-source-command) command. In addition, the optional `from:` parameter specifies the query start timestamp.

- **Line 2**

```dql
// fetched all logs from the last hour: now() – 1h to now()
```

Commented out line. This line will be omitted in query execution.

- **Line 3**

```dql
| filter endsWith(log.source, "pgi.log")
```

The [`filter`](#filter-dql-filter-and-search-command) command filters the log records based on the [`endsWith`](#endswith-dql-string-function) function that retrieves log files whose names end with the predefined string (the `pgi.log` string).

- **Line 4**

```dql
| parse content, "LD IPADDR:ip ':' LONG:payload SPACE LD 'HTTP_STATUS' SPACE INT:http_status LD (EOL| EOS)"
```

We use the [`parse`](#parse-dql-extraction-and-parsing-command) command to extract key-value pairs containing execution statistics out of the raw log text string. In this case, it adds the `IP address`, `payload` and `http_status` fields to the result and transforms their data types into required formats.

- **Line 5, 6, 7, 8**

```dql
| summarize total_payload = sum(payload),
            failedRequests = countIf(http_status >= 400),
            successfulRequests = countIf(http_status < 400),
            by:{ip, host.name}
```

The [`summarize`](#summarize-dql-aggregation-command) command is a key element of DQL as it allows multiple aggregations across one or more fields. This query groups the results by `ip` and `host.name`. The retrieved records include the total value of payload, calculated using the [`sum`](#sum-dql-aggregation-function) function, and two columns calculated using the [`countif`](#countif-dql-aggregation-function) function:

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

With the [`fields`](#fields-dql-selection-and-modification-command) command, you can determine which fields you need to retrieve.

- **Line 11**

```dql
| sort failedRequests desc
```

The [`sort`](#sort-dql-ordering-command) command is used to finalize the result. In this case, the results are sorted according to the number of failed requests, from the highest to lowest.

### DQL key building blocks

- [Commands](https://docs.dynatrace.com/docs/platform/grail/dynatrace-query-language/commands)
- [Functions](https://docs.dynatrace.com/docs/platform/grail/dynatrace-query-language/functions)

Functions can be used to perform any desired computation on fields of [DQL commands](https://docs.dynatrace.com/docs/platform/grail/dynatrace-query-language/commands).

- [Data types](#dql-data-types)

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
	- Triple quotes are not allowed as part of the string. In such a scenario, you can use the standard strings or the [concat](#concat-dql-string-function) function.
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

- [uid64](#uid64-dql-conversion-and-casting-function)
- [uid128](#uid128-dql-conversion-and-casting-function)
- [toUid](#touid-dql-conversion-and-casting-function)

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
See the complete list of [DQL array functions](#array-functions) for further information.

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
> When you divide a `long` value by another `long` value using the `/` operator, the result is also a `long` value, and any fractional part is discarded. To get a result with the fractional part (a `double` value), you need to convert or cast at least one of the operands to `double` (e.g., by using the [toDouble](#todouble-dql-conversion-and-casting-function) function).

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

- The [`isTrueOrNull` function](#istrueornull-dql-boolean-function)
- The [`isFalseOrNull` function](#isfalseornull-dql-boolean-function)
- The [`isNull` function](#isnull-dql-boolean-function)
- The [`isNotNull` function](#isnotnull-dql-boolean-function)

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

The time unit can be any DQL supported [duration unit](#duration) including `s` (second), `m` (minute), `h` (hour), or a calendar duration unit like `d` (day), `w` (week), `M` (month), `q` (quarter), and `y` (year).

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

All duration literals valid for the [duration data type](#duration) are applicable for the `from:` and `to:` parameters.

This example with relative time ranges uses DQL time literals to query logs from the last 25 minutes:

- On the UI level: in the timeframe selector in the upper-right corner:

	- To choose one of the existing values (for example last 72 hours or last 365 days), select **Presets**
	- To create your own timeframe value, select **Custom**
	- To select the last 2 hours, select **Recent**
- [On the query level](#how-to-use-dql-queries)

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

Loads data from the specified resource. The `load` command is used with [lookup data](#lookup-data-in-grail).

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

Use the [timeseries](#timeseries-dql-metric-command) command to query actual time series data for further analysis.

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

Use the [timeseries](#timeseries-dql-metric-command) command to get data points strictly within the specified timeframe for more precise analysis.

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
[Logical operators](#dql-operators) connect the conditions.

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

The following example uses the [fetch](#fetch-dql-data-source-command) command to load data from logs.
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
[Logical operators](#dql-operators) connect the conditions.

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

The following example uses the [fetch](#fetch-dql-data-source-command) command to load data from logs.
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

The `search` command uses token-based string matching to find the search terms in your data (similar to the [matchesPhrase()](#matchesphrase-dql-string-function) function).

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

It is best to apply the `search` command right after the starting command, such as `fetch`, and, optionally, some prefiltering. Between the starting command and the `search` command, you can use the following commands: [filter](#filter-dql-filter-and-search-command), [filterOut](#filterout-dql-filter-and-search-command), [fieldsKeep](#fieldskeep-dql-selection-and-modification-command), [fieldsRemove](#fieldsremove-dql-selection-and-modification-command), [fieldsRename](#fieldsrename-dql-selection-and-modification-command), [limit](#limit-dql-ordering-command), and [append](#append-dql-correlation-and-join-command).

For regular filtering or advanced conditions not supported by the search condition syntax, use the generic [filter](#filter-dql-filter-and-search-command) command instead or a combination of `search` and `filter` commands.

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

The following query uses the [fetch](#fetch-dql-data-source-command) command to load the data from `logs`. By default, the query result includes all fields of the fetched data object. The `fields` command in the query below keeps only the fields listed as its parameters in the query result. In this example, the `fields` command also converts the `loglevel` field to lowercase by the DQL [lower](#lower-dql-string-function) function and renames it to `severity`.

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

The following query adds the new field `severity` based on evaluating the expression with the [if](#if-dql-conditional-function) function.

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

The following query uses the [fetch](#fetch-dql-data-source-command) command to load data from `logs`.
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

The following query uses the [fetch](#fetch-dql-data-source-command) command to query business events. The `sort` command sorts the records by `timestamp` descending. If there are records with the same timestamp, they are sorted by `event.type` ascending.

```dql
fetch bizevents
| sort timestamp desc, event.type asc
```

**Sorting heterogeneous data**

Sorting by fields with heterogeneous data sorts the records primarily based on the data type of the field in each record in the following ascending order: `boolean`, `long` and `double`, `binary`, `string`, `timestamp`, `duration`, `timeframe`, `uid`, `ip`, `array`, `record`. `Long` and `double` are considered equivalent in the sorting by data type. This also means that for equal numeric (`long` or `double`) values the order of the records in the input is preserved in the output of the `sort` command.

**Example: Sort results by one field containing heterogeneous data**

The following query sorts the records by field `a`, where the field can be of different [data types](#dql-data-types).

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

You can use different aggregation functions with the `summarize` command. See all available [aggregation](#aggregation-functions) functions.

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

The same [limits](#dql-correlation-and-join-commands) as described for the `join` command apply.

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
For further details, go to the [lookup](#lookup-dql-correlation-and-join-command) function documentation.

**Limits**

The same [limits](#dql-correlation-and-join-commands) as described for the `join` command apply.

## DQL Smartscape commands

*Source: https://docs.dynatrace.com/docs/platform/grail/dynatrace-query-language/commands/smartscape-commands*

This page describes Smartscape commands in DQL.
For more information about the new Smartscape model and model definitions for entities, see the [Semantic Dictionary](#smartscape).

### smartscapeNodes (DQL smartscape command)

Loads Smartscape nodes using a type pattern (use `*` for all types).

**Syntax**

`smartscapeNodes type [, from] [, to] [, timeframe], ...`

**Parameters**

| Parameter | Type | Description | Required |
| --- | --- | --- | --- |
| type | string, identifier, string pattern | The node type. You can filter types of nodes using patterns:- using `*` will match any node type.<br>- specific node types can be specified without quotes (`""`).<br>- patterns need to be wrapped in double quotes (`""`). | (Required) |
| timeframe | timeframe, string | The desired timeframe (if not specified, global timeframe is used). | (Optional) |
| from | timestamp, duration, string | The start of the timeframe (if no explicit timeframe is specified). A duration is interpreted as an offset from [`now()`](#now-dql-time-function). | (Optional) |
| to | timestamp, duration, string | The end of the timeframe (if no explicit timeframe is specified). A duration is interpreted as an offset from [`now()`](#now-dql-time-function). | (Optional) |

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
| from | timestamp, duration, string | The start of the timeframe (if no explicit timeframe is specified). A duration is interpreted as an offset from [`now()`](#now-dql-time-function). | (Optional) |
| to | timestamp, duration, string | The end of the timeframe (if no explicit timeframe is specified). A duration is interpreted as an offset from [`now()`](#now-dql-time-function). | (Optional) |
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

# Part 4 - Functions reference

Functions compute values inside a command, most often within `fieldsAdd`, `filter` or `summarize`.

## Aggregation functions

*Source: https://docs.dynatrace.com/docs/platform/grail/dynatrace-query-language/functions/aggregation-functions*

Aggregation functions compute results from a list of records.

> **Note:**
>
> You can use the aggregation functions listed on this page with the [summarize](#summarize-dql-aggregation-command) command. See the description of the [timeseries](#timeseries-dql-metric-command) command and the [makeTimeseries](#maketimeseries-dql-aggregation-command) command for the aggregation functions available to use with those commands.

#### Aggregation functions in/out table for homogeneous data types

The below table explains the results of combining homogeneous data types in the aggregation function, for example the `avg()` function for two numeric expressions.

| In/out | double | long | double & long | duration | timestamp | boolean | string | timeframe | record | array |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| | **Numeric** | **Numeric** | **Numeric** | **Calculables** | **Calculables** | **Clear ordering** | **Clear ordering** | **Ambiguous ordering** | **Ambiguous ordering** | **Ambiguous ordering** |
| **count()** | long | long | long | long | long | long | long | long | long | long (number of arrays) |
| **countif()** | long | long | long | long | long | long | long | long | long | long (number of arrays) |
| **sum()** | double | double | double | duration | `null` | `null` | `null` | `null` | `null` | `null` |
| **avg()** | double | double | double | duration | `null` | `null` | `null` | `null` | `null` | `null` |
| **correlation()** | double | double | double | `null` | `null` | `null` | `null` | `null` | `null` | `null` |
| **stddev** | double | double | double | `null` | `null` | `null` | `null` | `null` | `null` | `null` |
| **variance()** | double | double | double | `null` | `null` | `null` | `null` | `null` | `null` | `null` |
| **last()** | same as input | same as input | same as input | same as input | same as input | same as input | same as input | same as input | same as input | same as input |
| **first()** | same as input | same as input | same as input | same as input | same as input | same as input | same as input | same as input | same as input | same as input |

General rules:

- If you mix two data types, the result is `null`, unless you mix data for which combinations are allowed, such as `long` and `double`.
- You will also get the `null` result for operations not covered by a given function, for example the `sum()` of two `boolean` expressions.

Function-specific rules:

- The [`sum function`](#sum-dql-aggregation-function) allows numeric expressions and duration expressions. If you mix types, the result is `null`.

	- The sum of two numeric expressions results in a `double` data type (for example, `double + double`, `double + long`, `long + long`).
	- The sum of two duration expressions results in a `duration` data type.
	- The sum of a numeric expression and a duration expression is `null`.
- The [`avg function`](#avg-dql-aggregation-function) allows numeric expressions and duration expressions. If you mix types, the result is `null`.

	- The average of two numeric expressions results in a `double` data type (for example, `double + double`, `double + long`, `long + long`).
	- The average of two duration expressions results in a `duration` data type.
	- The average of a numeric expression and a duration expression is `null`.
- The [`min`](#min-dql-aggregation-function) and [`max`](#max-dql-aggregation-function) functions allow numeric expressions, duration expressions, timestamp expressions, string expressions, and boolean expressions.

	- The minimum/maximum of numerical expressions results in a double data type, apart from min/max of long expressions that results in a long data type.
	- The minimum/maximum of any mixed types (other than double + long) is `null`.
	- For strings, lexicographic ordering is used.
	- For the boolean expressions, false < true.
- The [`takeFirst`](#takefirst-dql-aggregation-function) and the [`takeLast`](#takelast-dql-aggregation-function) functions allow expressions of all types.

	- The first function selects the first non-null value (and the data type retrieved is the one of that value) within the existing order.
	- The last function selects the last non-null value (and the data type retrieved is the one of that value) within the existing order.

### avg (DQL aggregation function)

Calculates the average value of a field for a list of records.

**Syntax**

`avg(expression)`

**Parameters**

| Parameter | Type | Description | Required |
| --- | --- | --- | --- |
| expression | double, long, duration, iterative expression | The expression whose average is to be calculated. | (Required) |

**Returns**

The data type of the returned value can be `double` or `duration`.

**Examples**

**Example 1**

```dql
data record(a = 2),
     record(a = 3),
     record(a = 7),
     record(a = 7),
     record(a = 1)
| summarize avg(a)
```

Query result:

| avg(a) |
| --- |
| `4` |

### collectArray (DQL aggregation function)

Collects the values of the provided field into an array. The original order of elements is not guaranteed.

**Syntax**

`collectArray(expression [, expand] [, maxLength])`

**Parameters**

| Parameter | Type | Description | Required |
| --- | --- | --- | --- |
| expression | array, boolean, double, duration, ip, long, record, string, timeframe, timestamp | The expression whose values are to be collected into an array. | (Required) |
| expand | boolean | The boolean expression that indicates whether the output should be a flat array. | (Optional) |
| maxLength | long | The maximum length of the resulting array. Must be between `1` and `131072`. The default value is `131072`. | (Optional) |

**Returns**

The data type of the returned value is `array`.

**Examples**

**Example 1**

```dql
data record(a = 2),
     record(a = 3),
     record(a = 7),
     record(a = 7),
     record(a = 1)
| summarize collectArray(a),
            collectArray(a, maxLength: 3)
```

Query result:

| collectArray(a) | collectArray(a, maxLength:3) |
| --- | --- |
| `[2, 3, 7, 7, 1]` | `[2, 3, 7]` |

**Example 2**

```dql
data record(a = 2),
     record(a = array(3, 7)),
     record(a = array(7)),
     record(a = array(array(1)))
| summarize collectArray(a, expand: false),
            collectArray(a, expand: true)
```

Query result:

| collectArray(a, expand:FALSE) | collectArray(a, expand:TRUE) |
| --- | --- |
| `[2, [3, 7], [7], [[1]]]` | `[2, 3, 7, 7, 1]` |

### collectDistinct (DQL aggregation function)

Collects distinct values of the provided field into an array. The original order of elements is not guaranteed.

**Syntax**

`collectDistinct(expression [, expand] [, maxLength])`

**Parameters**

| Parameter | Type | Description | Required |
| --- | --- | --- | --- |
| expression | array, boolean, double, duration, ip, long, record, string, timeframe, timestamp | The expression whose distinct values are to be collected. | (Required) |
| expand | boolean | The boolean expression that indicates whether the output should be a flat array. | (Optional) |
| maxLength | long | The maximum length of the resulting array. Must be between `1` and `131072`. The default value is `131072`. | (Optional) |

**Returns**

The data type of the returned value is `array`.

**Examples**

**Example 1**

```dql
data record(a = 2),
     record(a = 3),
     record(a = 7),
     record(a = 7),
     record(a = 1)
| summarize collectDistinct(a),
            collectDistinct(a, maxLength: 3)
```

Query result:

| collectDistinct(a) | collectDistinct(a, maxLength:3) |
| --- | --- |
| `[2, 3, 7, 1]` | `[2, 3, 7]` |

**Example 2**

```dql
data record(a = 2),
     record(a = array(3, 7)),
     record(a = array(7)),
     record(a = array(array(1)))
| summarize collectDistinct(a, expand: false),
            collectDistinct(a, expand: true)
```

Query result:

| collectDistinct(a, expand:FALSE) | collectDistinct(a, expand:TRUE) |
| --- | --- |
| `[2, [3, 7], [7], [[1]]]` | `[2, 3, 7, 1]` |

### correlation (DQL aggregation function)

Calculates the Pearson correlation of two numeric fields for a list of records. If one of the fields has a constant value, the covariance of both fields used for correlation is zero. In this case, the correlation coefficient causes a division by zero, yielding `null` for the correlation.

**Syntax**

`correlation(expression1, expression2)`

**Parameters**

| Parameter | Type | Description | Required |
| --- | --- | --- | --- |
| expression1 | double, long | The first numeric expression to be used in calculating the correlation. | (Required) |
| expression2 | double, long | The second numeric expression to be used in calculating the correlation. | (Required) |

**Returns**

The data type of the returned value is `double`.

**Examples**

**Example 1**

```dql
data record(a = 2, b = 14.55),
     record(a = 3, b = -6.13),
     record(a = 7, b = -77.2),
     record(a = 7, b = 99.99),
     record(a = 1, b = -6.13)
| summarize correlation(a, b)
```

Query result:

| correlation(a, b) |
| --- |
| `0.0888` |

### count (DQL aggregation function)

Counts the total number of records.

**Syntax**

`count()`

**Returns**

The data type of the returned value is `long`.

**Examples**

**Example 1**

```dql
data record(a = 2),
     record(a = 3),
     record(a = 7),
     record(a = 7),
     record(a = 1)
| summarize count()
```

Query result:

| count() |
| --- |
| `5` |

### countDistinct (DQL aggregation function)

This function is an alias for the `countDistinctApprox` function. For more information, see [`countDistinctApprox`.](#countdistinctapprox-dql-aggregation-function)

### countDistinctApprox (DQL aggregation function)

Calculates the cardinality of unique values of a field for a list of records based on a stochastic estimation. The stochastic estimation relies on the UltraLogLog (ULL) algorithm, which is characterized by a guaranteed error rate as defined by the [ULL algorithm.﻿](https://arxiv.org/abs/2308.16862) The UltraLogLog (ULL) sketch is a variant of HyperLogLog and is used for approximate distinct counts. Compared to the HyperLogLog sketch, the UltraLogLog sketch requires less space to achieve the same estimation error.

The precision parameter affects the relative standard error of the final estimation. The formula for getting the standard relative errors is `0.782/((2^precision)^(1/2))`. Note that, this is the standard error (expected or average error), this means that the estimation error can be greater than the calculated one.

**Syntax**

`countDistinctApprox(expression [, precision])`

**Parameters**

| Parameter | Type | Description | Required |
| --- | --- | --- | --- |
| expression | any | The field or expression whose unique values are to be counted. | (Required) |
| precision | long | Parameter that sets the precision level of the estimation. | (Optional) |

**Returns**

The data type of the returned value is `long`.

**Examples**

**Example 1**

```dql
data record(a = 2),
     record(a = 3),
     record(a = 7),
     record(a = 7),
     record(a = 1)
| summarize countDistinctApprox(a),
            countDistinctApprox(a, precision: 4)
```

Query result:

| countDistinctApprox(a) | countDistinctApprox(a, precision:4) |
| --- | --- |
| `4` | `3` |

### countDistinctExact (DQL aggregation function)

Calculates the cardinality of unique values of a field for a list of records.

This function counts up to 1M distinct values and if exceeded the query will fail. The function issues a warning once it reaches 100k distinct values.

**Syntax**

`countDistinctExact(expression)`

**Parameters**

| Parameter | Type | Description | Required |
| --- | --- | --- | --- |
| expression | any | The expression whose distinct values are to be counted. | (Required) |

**Returns**

The data type of the returned value is `long`.

**Examples**

**Example 1**

```dql
data record(a = 2),
     record(a = 3),
     record(a = 7),
     record(a = 7),
     record(a = 1)
| summarize countDistinctExact(a)
```

Query result:

| countDistinctExact(a) |
| --- |
| `4` |

### countIf (DQL aggregation function)

Counts the number of records that match the condition.

**Syntax**

`countIf(condition)`

**Parameters**

| Parameter | Type | Description | Required |
| --- | --- | --- | --- |
| condition | boolean | The expression that determines which records to count. | (Required) |

**Returns**

The data type of the returned value is `long`.

**Examples**

**Example 1**

```dql
data record(a = 2),
     record(a = 3),
     record(a = 7),
     record(a = 7),
     record(a = 1)
| summarize countIf(a > 2)
```

Query result:

| countIf(a > 2) |
| --- |
| `3` |

### max (DQL aggregation function)

Calculates the maximum value of a field for a list of records.

**Syntax**

`max(expression)`

**Parameters**

| Parameter | Type | Description | Required |
| --- | --- | --- | --- |
| expression | double, long, duration, timestamp, string, boolean, iterative expression | The expression whose maximum value is to be calculated. | (Required) |

**Returns**

The data type of the returned value can be `double`, `long`, `timestamp`, `duration`, `string` or `boolean`.

**Examples**

**Example 1**

```dql
data record(a = 2),
     record(a = 3),
     record(a = 7),
     record(a = 7),
     record(a = 1)
| summarize max(a)
```

Query result:

| max(a) |
| --- |
| `7` |

### median (DQL aggregation function)

Calculates the median of an expression (short for `percentile(expression, 50)`). Quantile calculations use an exponential histogram representation suitable for large data sets with high dynamic ranges, producing small relative errors. Results might differ slightly from those obtained through less calculation-efficient methods.

**Syntax**

`median(expression [, weight])`

**Parameters**

| Parameter | Type | Description | Required |
| --- | --- | --- | --- |
| expression | double, long, duration, timestamp, boolean | The expression whose median value is to be calculated. | (Required) |
| weight | double, long | The weight of the corresponding expression. The minimum value is: `0`. The default value is: `1`. | (Optional) |

**Returns**

The data type of the returned value can be `boolean`, `double`, `duration` or `timestamp`.

**Examples**

**Example 1**

```dql
fetch bizevents | filter event.category == "/broker-service/v1/trade/buy" | summarize median(amount)
```

### min (DQL aggregation function)

Calculates the minimum value of a field for a list of records.

**Syntax**

`min(expression)`

**Parameters**

| Parameter | Type | Description | Required |
| --- | --- | --- | --- |
| expression | double, long, duration, string, timestamp, boolean, iterative expression | The expression whose minimum value is to be calculated. | (Required) |

**Returns**

The data type of the returned value can be `double`, `long`, `timestamp`, `duration`, `string` or `boolean`.

**Examples**

**Example 1**

```dql
data record(a = 2),
     record(a = 3),
     record(a = 7),
     record(a = 7),
     record(a = 1)
| summarize min(a)
```

Query result:

| min(a) |
| --- |
| `1` |

### percentile (DQL aggregation function)

Calculates a given percentile of an expression. Quantile calculations use an exponential histogram representation suitable for large data sets with high dynamic ranges, producing small relative errors. Results might differ slightly from those obtained through less calculation-efficient methods.

**Syntax**

`percentile(expression, percentile [, weight])`

**Parameters**

| Parameter | Type | Description | Required |
| --- | --- | --- | --- |
| expression | double, long, duration, timestamp, boolean | The expression from which to compute a percentile. | (Required) |
| percentile | double, long | The percentile to compute (between 0 and 100). | (Required) |
| weight | double, long | The weight of the corresponding expression. The minimum value is: `0`. The default value is: `1`. | (Optional) |

**Returns**

The data type of the returned value can be `double`, `boolean`, `duration` or `timestamp`.

**Examples**

**Example 1**

```dql
fetch bizevents | filter event.category == "/broker-service/v1/trade/buy" | summarize percentile(amount, 90)
```

### percentiles (DQL aggregation function)

Calculates the given percentiles of an expression. The function is similar to the `percentile` function, but returns an array of values instead of a single one.

**Syntax**

`percentiles(expression, percentile, … [, weight])`

**Parameters**

| Parameter | Type | Description | Required |
| --- | --- | --- | --- |
| expression | double, long, duration, timestamp, boolean | The expression from which to compute a percentile. | (Required) |
| percentile | double, long | The percentile to compute (between `0` and `100`). | (Required) |
| weight | double, long | The weight of the corresponding expression. The minimum value is: `0`. The default value is: `1`. | (Optional) |

**Returns**

The data type of the returned value is `array`.

**Examples**

**Example 1**

```dql
fetch bizevents | filter event.category == "/broker-service/v1/trade/buy" | summarize percentiles(amount, 90, 95, 99)
```

### percentileFromSamples (DQL aggregation function)

Calculates a given percentile of an array expression.

**Syntax**

`percentileFromSamples(expression, percentile [, originalCount])`

**Parameters**

| Parameter | Type | Description | Required |
| --- | --- | --- | --- |
| expression | array | The expression to which the aggregation function should be applied. | (Required) |
| percentile | double, long | The percentile to compute, between `0` and `100`. | (Required) |
| originalCount | double, long | The original element count of the given array expression. The minimum value is: `0`. | (Optional) |

**Returns**

The data type of the returned value is `boolean`, `double`, `timestamp`, or `duration`.

**Examples**

**Example 1**

```dql
fetch spans
| filter isNotNull(aggregation.duration_samples) and isNotNull(aggregation.count)
| summarize p95 = percentileFromSamples(aggregation.duration_samples, 95, originalCount: aggregation.count)
```

### percentRank (DQL aggregation function)

Calculates the percentile rank for a given value. This aggregation is the inverse of the percentile aggregation, it returns the fraction of values that are below the provided parameter. The calculated value is a number between `0.0` and `1.0`.

**Syntax**

`percentRank(expression, value)`

**Parameters**

| Parameter | Type | Description | Required |
| --- | --- | --- | --- |
| expression | double, long, duration | The expression for which to compute a percentile rank. | (Required) |
| value | double, long, duration | The value for which to retrieve the percentile. | (Required) |

**Returns**

The data type of the returned value is `double`.

**Examples**

**Example 1**

```dql
fetch bizevents | filter event.category == "/broker-service/v1/trade/buy" | summarize percentRank(amount, 5000)
```

### stddev (DQL aggregation function)

Calculates the standard deviation of a field for a list of records.

**Syntax**

`stddev(expression)`

**Parameters**

| Parameter | Type | Description | Required |
| --- | --- | --- | --- |
| expression | double, long | The expression whose standard deviation is to be calculated. | (Required) |

**Returns**

The data type of the returned value is `double`.

**Examples**

**Example 1**

```dql
data record(a = 2),
     record(a = 3),
     record(a = 7),
     record(a = 7),
     record(a = 1)
| summarize stddev(a)
```

Query result:

| stddev(a) |
| --- |
| `2.5298` |

### sum (DQL aggregation function)

Calculates the sum of a field for a list of records.

**Syntax**

`sum(expression)`

**Parameters**

| Parameter | Type | Description | Required |
| --- | --- | --- | --- |
| expression | double, duration, long | The expression that specifies which values are to be added together. | (Required) |

**Returns**

The data type of the returned value can be `double` or `duration`.

**Examples**

**Example 1**

```dql
data record(a = 2),
     record(a = 3),
     record(a = 7),
     record(a = 7),
     record(a = 1)
| summarize sum(a)
```

Query result:

| sum(a) |
| --- |
| `20` |

### takeAny (DQL aggregation function)

Returns any non-null value of a field for a list of records.

**Syntax**

`takeAny(expression)`

**Parameters**

| Parameter | Type | Description | Required |
| --- | --- | --- | --- |
| expression | any | The expression from which to retrieve any non-null value. | (Required) |

**Returns**

The data type of the returned value can be `array`, `binary`, `boolean`, `double`, `duration`, `ip`, `long`, `record`, `string`, `timeframe`, `timestamp` or `uid`.

**Examples**

**Example 1**

```dql
data record(a = null),
     record(a = 3),
     record(a = 7),
     record(a = 5),
     record(a = null)
| summarize takeAny(a)
```

Query result:

| takeAny(a) |
| --- |
| `3` |

### takeFirst (DQL aggregation function)

Returns the first value of a field for a list of records.

> **Important:**
>
> The order of records may differ each time a query is executed. Since the [summarize](#summarize-dql-aggregation-command) command doesn't sort the records, we recommend using the [sort](#sort-dql-ordering-command) command before using `summarize takeFirst(expression)` to ensure consistent results.

**Syntax**

`takeFirst(expression)`

**Parameters**

| Parameter | Type | Description | Required |
| --- | --- | --- | --- |
| expression | any | The expression from which the first value is retrieved. | (Required) |

**Returns**

The data type of the returned value can be `array`, `binary`, `boolean`, `double`, `duration`, `ip`, `long`, `record`, `string`, `timeframe`, `timestamp` or `uid`.

**Examples**

**Example 1**

```dql
data record(a = null),
     record(a = 3),
     record(a = 7),
     record(a = 5),
     record(a = null)
| summarize takeFirst(a)
```

Query result:

| takeFirst(a) |
| --- |
| `3` |

### takeLast (DQL aggregation function)

Returns the last value of a field for a list of records.

> **Important:**
>
> The order of records may differ each time a query is executed. Since the [summarize](#summarize-dql-aggregation-command) command doesn't sort the records, we recommend using the [sort](#sort-dql-ordering-command) command before using `summarize takeLast(expression)` to ensure consistent results.

**Syntax**

`takeLast(expression)`

**Parameters**

| Parameter | Type | Description | Required |
| --- | --- | --- | --- |
| expression | any | The expression from which the last value is retrieved. | (Required) |

**Returns**

The data type of the returned value can be `array`, `binary`, `boolean`, `double`, `duration`, `ip`, `long`, `record`, `string`, `timeframe`, `timestamp` or `uid`.

**Examples**

**Example 1**

```dql
data record(a = null),
     record(a = 3),
     record(a = 7),
     record(a = 5),
     record(a = null)
| summarize takeLast(a)
```

Query result:

| takeLast(a) |
| --- |
| `5` |

### takeMax (DQL aggregation function)

Retrieves the maximum from a list of records. Renders results for lists with both homogenous and non-homogenous data.

**Syntax**

`takeMax(expression)`

**Parameters**

| Parameter | Type | Description | Required |
| --- | --- | --- | --- |
| expression | any | The expression from which the maximum value is to be extracted. | (Required) |

**Returns**

The data type of the returned value can be `array`, `binary`, `boolean`, `double`, `duration`, `ip`, `long`, `record`, `string`, `timeframe`, `timestamp` or `uid`.

**Examples**

**Example 1**

```dql
data record(a = 2, b = 2),
     record(a = 3, b = array(1, 2, 3)),
     record(a = 7, b = ("2019-08-01T09:30:00.000-0400")),
     record(a = 7, b = "DQL is awesome!"),
     record(a = 1, b = 5m)
| summarize takeMax(a),
            max(a),
            takeMax(b),
            max(b)
```

Query result:

| takeMax(a) | max(a) | takeMax(b) | max(b) |
| --- | --- | --- | --- |
| `7` | `7` | `[1, 2, 3]` | *null* |

### takeMin (DQL aggregation function)

Returns the minimum value of a field for a list of records.

**Syntax**

`takeMin(expression)`

**Parameters**

| Parameter | Type | Description | Required |
| --- | --- | --- | --- |
| expression | any | The expression from which the minimum value is to be extracted. | (Required) |

**Returns**

The data type of the returned value can be `array`, `binary`, `boolean`, `double`, `duration`, `ip`, `long`, `record`, `string`, `timeframe`, `timestamp` or `uid`.

**Examples**

**Example 1**

```dql
data record(a = 2, b = 2),
     record(a = 3, b = array(1, 2, 3)),
     record(a = 7, b = ("2019-08-01T09:30:00.000-0400")),
     record(a = 7, b = "DQL is awesome!"),
     record(a = 1, b = 5m)
| summarize takeMin(a),
            min(a),
            takeMin(b),
            min(b)
```

Query result:

| takeMin(a) | min(a) | takeMin(b) | min(b) |
| --- | --- | --- | --- |
| `1` | `1` | `2` | *null* |

### variance (DQL aggregation function)

Calculates the variance of a field for a list of records.

**Syntax**

`variance(expression)`

**Parameters**

| Parameter | Type | Description | Required |
| --- | --- | --- | --- |
| expression | double, long | The expression from which to compute variance. | (Required) |

**Returns**

The data type of the returned value is `double`.

**Examples**

**Example 1**

```dql
data record(a = 2),
     record(a = 3),
     record(a = 7),
     record(a = 7),
     record(a = 1)
| summarize variance(a)
```

Query result:

| variance(a) |
| --- |
| `6.4` |

## General functions

*Source: https://docs.dynatrace.com/docs/platform/grail/dynatrace-query-language/functions/general-functions*

Functions with a general purpose.

### classicEntitySelector (DQL general function)

Returns entities matching the specified entity selector.

You can use the returned entity IDs to filter entities based on their ID. The `classicEntitySelector` function is only supported as `in(field, classicEntitySelector(".."))`.
To learn more, see [entity selector.](https://docs.dynatrace.com/docs/dynatrace-api/environment-api/entity-v2/entity-selector)

**Syntax**

`classicEntitySelector(entitySelector)`

**Parameters**

| Parameter | Type | Description | Required |
| --- | --- | --- | --- |
| entitySelector | string | The entity selector string. See [limitations.](https://docs.dynatrace.com/docs/dynatrace-api/environment-api/entity-v2/entity-selector#limitations) | (Required) |

**Returns**

The data type of the returned value is `array`.

**Examples**

**Example 1**

In this example, the query fetches all logs for pod running on the Kubernetes namespace `CLOUD_APPLICATION_NAMESPACE-1B6CFC8C542A2273`.

```dql
fetch logs
| filter in(dt.entity.cloud_application_instance, classicEntitySelector("type(CLOUD_APPLICATION_INSTANCE),toRelationShip.IS_NAMESPACE_OF_CAI(type(CLOUD_APPLICATION_NAMESPACE), entityId(CLOUD_APPLICATION_NAMESPACE-1B6CFC8C542A2273))"))
```

**Permissions**

To use this function, you need the `storage:entities:read` permissions. For details, see [Permissions in Grail](https://docs.dynatrace.com/docs/platform/grail/organize-data/assign-permissions-in-grail#grail-permissions-table).

### entityAttr (DQL general function)

Returns the attribute value for an entity.
If you do not define an alias for a field added using the `entityAttr` function, the default field name will be `<entity-type>.<attribute-name>`.

> **Note - Required permissions:**
>
> To use this function, you need the `storage:entities:read` permissions. For details, see [Permissions in Grail](https://docs.dynatrace.com/docs/platform/grail/organize-data/assign-permissions-in-grail#grail-permissions-table).

**Syntax**

`entityAttr(expression, name [, type])`

**Parameters**

| Parameter | Type | Description | Required |
| --- | --- | --- | --- |
| expression | entity type | The expression to determine the entity ID. | (Required) |
| name | string | The entity attribute name that shall be queried. | (Required) |
| type | string | The entity type that shall be queried. | (Optional) |

**Returns**

The data type of the returned value depends on the queried entity attribute.

**Examples**

**Example 1**

```dql
timeseries avg(dt.host.cpu.idle), by:{ dt.entity.host }
| fieldsAdd entityAttr(dt.entity.host, "tags")
```

**Permissions**

To use this function, you need the `storage:entities:read` permissions. For details, see [Permissions in Grail](https://docs.dynatrace.com/docs/platform/grail/organize-data/assign-permissions-in-grail#grail-permissions-table).

### entityName (DQL general function)

Returns the name of an entity.
If you do not define an alias for a field added using the `entityName` function, the default field name will be `<entity-type>.name`.

**Syntax**

`entityName(expression [, type])`

**Parameters**

| Parameter | Type | Description | Required |
| --- | --- | --- | --- |
| expression | entity type | The expression to determine the entity ID. | (Required) |
| type | string | The entity type that shall be queried. | (Optional) |

**Returns**

The data type of the returned value is a `string`.

**Examples**

**Example 1**

```dql
fetch bizevents
| fieldsAdd entityName(dt.entity.host)
```

**Permissions**

To use this function, you need the `storage:entities:read` permissions. For details, see [Permissions in Grail](https://docs.dynatrace.com/docs/platform/grail/organize-data/assign-permissions-in-grail#grail-permissions-table).

### exists (DQL general function)

Tests if a field exists.

**Syntax**

`exists(field)`

**Parameters**

| Parameter | Type | Description | Required |
| --- | --- | --- | --- |
| field | field identifier | The name of the field that will be checked if it exists. | (Required) |

**Returns**

The data type of the returned value is `boolean`.

**Examples**

**Example 1**

In this example, the query fetches a single log record and uses the `exists` function to test if various fields exist in the record.

```dql
fetch logs
| limit 1
| fields exists(timestamp), exists(content), exists(non.existing.field)
```

Query result:

| exists(timestamp) | exists(content) | exists(non.existing.field) |
| --- | --- | --- |
| `true` | `true` | `false` |

### in (DQL general function)

Tests if a value is a member of an `array`.

The `in` function supports multiple haystacks and allows arrays in all arguments.

**Syntax**

`in(needle, haystack, …)`

**Parameters**

| Parameter | Type | Description | Required |
| --- | --- | --- | --- |
| needle | array, boolean, double, duration, ip, long, record, string, timeframe, timestamp | The element(s) to search for (the needle). | (Required) |
| haystack | array, boolean, double, duration, ip, long, record, string, timeframe, timestamp | The elements to search for the needle element (the haystack). | (Required) |

**Returns**

The data type of the returned value is `boolean`.

**Examples**

**Example 1**

```dql
data record(a = "java"),
    record(a = "python"),
    record(a = "dotnet"),
    record(a = "rust")
| fieldsAdd in(a, {"java", "go", "rust"})
```

Query result:

| a | in(a, {"java", "go", "rust"}) |
| --- | --- |
| `java` | `true` |
| `python` | `false` |
| `dotnet` | `false` |
| `rust` | `true` |

**Example 2**

```dql
data record(technologies = array("Java", "Spring", "Jetty")),
     record(technologies = array("Python", "Flask")),
     record(technologies = array("Java", "Hibernate"))
| fieldsAdd in(technologies, "Python", "Hibernate"),
            in(technologies, array("Spring", "Flask"))
```

Query result:

| technologies | in(technologies, {"Python", "Hibernate"}) | in(technologies, array("Spring", "Flask")) |
| --- | --- | --- |
| `[Java, Spring, Jetty]` | `false` | `true` |
| `[Python, Flask]` | `true` | `true` |
| `[Java, Hibernate]` | `true` | `false` |

### record (DQL general function)

Creates a `record` from the keys and values of the parameter.

**Syntax**

`record(expression, …)`

**Parameters**

| Parameter | Type | Description | Required |
| --- | --- | --- | --- |
| expression | array, boolean, double, duration, ip, long, record, string, timeframe, timestamp | An expression to add to the record. | (Required) |

**Returns**

The data type of the returned value is `record`.

**Examples**

**Example 1**

```dql
data record(executable = "java", technologies = array("Java", "Spring", "Jetty")),
     record(executable = "python", technologies = array("Python", "Flask")),
     record(executable = "java", technologies = array("Java", "Jetty", "Hibernate"))
```

Query result:

| executable | technologies |
| --- | --- |
| `java` | `[Java, Spring, Jetty]` |
| `python` | `[Python, Flask]` |
| `java` | `[Java, Jetty, Hibernate]` |

## Conditional functions

*Source: https://docs.dynatrace.com/docs/platform/grail/dynatrace-query-language/functions/conditional-functions*

Functions that return a conditional result.

### coalesce (DQL conditional function)

Returns the first non-`null` argument, if any, otherwise `null`.

**Syntax**

`coalesce(expression, …)`

**Parameters**

| Parameter | Type | Description | Required |
| --- | --- | --- | --- |
| expression | array, boolean, double, duration, ip, long, record, string, timeframe, timestamp | Returned if previous arguments are `null`. | (Required) |

**Returns**

Returns the first non-`null` argument, if any, otherwise `null`.

**Examples**

**Example 1**

```dql
data record(a = "a", b = "b", c = "c"),
     record(b = "b", c = "c"),
     record(c = "c"),
     record()
| fieldsAdd coalesce(a, b, c)
```

Query result:

| a | b | c | coalesce(a, b, c) |
| --- | --- | --- | --- |
| `a` | `b` | `c` | `a` |
| *null* | `b` | `c` | `b` |
| *null* | *null* | `c` | `c` |
| *null* | *null* | *null* | *null* |

### if (DQL conditional function)

Evaluates the condition, and returns the value of either the `then` or `else` parameter.

**Syntax**

`if(condition, then [, else])`

**Parameters**

| Parameter | Type | Description | Required |
| --- | --- | --- | --- |
| condition | boolean | The condition to check. | (Required) |
| then | array, boolean, double, duration, ip, long, record, string, timeframe, timestamp | The expression if the condition is `true`. | (Required) |
| else | array, boolean, double, duration, ip, long, record, string, timeframe, timestamp | The expression if the condition is `false` or `null`. | (Optional) |

**Returns**

Returns the value of the `then` parameter if the condition evaluated to `true`. Returns the value of the `else` parameter if the condition evaluated to `false` or `null`. Returns `null` if the condition evaluated to `false` or `null` and the `else` parameter is missing.

**Examples**

**Example 1**

```dql
data record(a = 10),
     record(a = 20)
| fieldsAdd if(a < 15, "a is smaller than 15"),
            if(a < 15, "a is smaller than 15", else: "a is not smaller than 15")
```

Query result:

| a | if(a < 15, "a is smaller than 15") | if(a < 15, "a is smaller than 15", else:"a is not smaller than 15") |
| --- | --- | --- |
| `10` | `a is smaller than 15` | `a is smaller than 15` |
| `20` | *null* | `a is not smaller than 15` |

## Boolean functions

*Source: https://docs.dynatrace.com/docs/platform/grail/dynatrace-query-language/functions/boolean-functions*

Functions that evaluate boolean expressions and test the presence of values.

### isFalseOrNull (DQL boolean function)

Evaluates if an expression is `false` or `null`.

**Syntax**

`isFalseOrNull(expression)`

**Parameters**

| Parameter | Type | Description | Required |
| --- | --- | --- | --- |
| expression | boolean | | (Required) |

**Returns**

The data type of the returned value is `boolean`.

**Examples**

**Example 1**

```dql
data record(value = true),
     record(value = false),
     record(value = null),
     record() // field does not exist
| fieldsAdd isFalseOrNull(value)
```

Query result:

| value | isFalseOrNull(value) |
| --- | --- |
| `true` | `false` |
| `false` | `true` |
| *null* | `true` |
| *null* | `true` |

### isNotNull (DQL boolean function)

Tests if a value is not `null`.

**Syntax**

`isNotNull(expression)`

**Parameters**

| Parameter | Type | Description | Required |
| --- | --- | --- | --- |
| expression | array, boolean, double, duration, ip, long, record, string, timeframe, timestamp | | (Required) |

**Returns**

The data type of the returned value is `boolean`.

**Examples**

**Example 1**

```dql
data record(value = true),
     record(value = false),
     record(value = "DQL is awesome!"),
     record(value = null),
     record() // field does not exist
| fieldsAdd isNotNull(value)
```

Query result:

| value | isNotNull(value) |
| --- | --- |
| `true` | `true` |
| `false` | `true` |
| `DQL is awesome!` | `true` |
| *null* | `false` |
| *null* | `false` |

### isNull (DQL boolean function)

Tests if a value is `null`.

**Syntax**

`isNull(expression)`

**Parameters**

| Parameter | Type | Description | Required |
| --- | --- | --- | --- |
| expression | array, boolean, double, duration, ip, long, record, string, timeframe, timestamp | | (Required) |

**Returns**

The data type of the returned value is `boolean`.

**Examples**

**Example 1**

```dql
data record(value = true),
     record(value = false),
     record(value = "DQL is awesome!"),
     record(value = null),
     record() // field does not exist
| fieldsAdd isNull(value)
```

Query result:

| value | isNull(value) |
| --- | --- |
| `true` | `false` |
| `false` | `false` |
| `DQL is awesome!` | `false` |
| *null* | `true` |
| *null* | `true` |

### isTrueOrNull (DQL boolean function)

Evaluates if an expression is `true` or `null`.

**Syntax**

`isTrueOrNull(expression)`

**Parameters**

| Parameter | Type | Description | Required |
| --- | --- | --- | --- |
| expression | boolean | | (Required) |

**Returns**

The data type of the returned value is `boolean`.

**Examples**

**Example 1**

```dql
data record(value = true),
     record(value = false),
     record(value = null),
     record() // field does not exist
| fieldsAdd isTrueOrNull(value)
```

Query result:

| value | isTrueOrNull(value) |
| --- | --- |
| `true` | `true` |
| `false` | `false` |
| *null* | `true` |
| *null* | `true` |

## String functions

*Source: https://docs.dynatrace.com/docs/platform/grail/dynatrace-query-language/functions/string-functions*

String functions allow you to create expressions that manipulate text strings in a variety of ways.

> **Important - Case sensitivity:**
>
> All string matching functions are case-sensitive per default. If otherwise required, the `caseSensitive` parameter provides the ability to change the behavior.
>
>
>
> ```dql
> ...
> | fieldsAdd str_found = contains(content, "FlushCommand", caseSensitive:false)
> ```

### concat (DQL string function)

Concatenates the expressions into a single string.

**Syntax**

`concat(expression, … [, delimiter: ])`

**Parameters**

| Parameter | Type | Description | Required |
| --- | --- | --- | --- |
| expression | double, long, string | A numeric or string expressions that should be concatenated with others. | (Required) |
| delimiter | string | Constant string to be inserted between each concatenated value. Default: `""` (empty string). | (Optional) |

**Returns**

The data type of the returned value is `string`.

**Examples**

**Example 1**

```dql
data record(a = "DQL", b = "is", c = "awesome!")
| fieldsAdd concat(a, b, c, delimiter: " ")
```

Query result:

| a | b | c | concat(a, b, c, delimiter: " ") |
| --- | --- | --- | --- |
| `DQL` | `is` | `awesome!` | `DQL is awesome!` |

### contains (DQL string function)

Searches the string expression for a substring. Returns `true` if the substring was found, `false` otherwise.

**Syntax**

`contains(expression, substring [, caseSensitive])`

**Parameters**

| Parameter | Type | Description | Required |
| --- | --- | --- | --- |
| expression | string | The field or expression to check. | (Required) |
| substring | string | The substring that should be contained. | (Required) |
| caseSensitive | boolean | Whether the search should be done in a case-sensitive way. The default value is `true`. | (Optional) |

**Returns**

The data type of the returned value is `boolean`.

**Examples**

**Example 1**

```dql
data record(content = "DQL is awesome!"),
     record(content = "Dynatrace Query Language")
| fieldsAdd contains(content, "DQL"),
            contains(content, "dql", caseSensitive: false),
            contains(content, "Query")
```

Query result:

| content | contains(content, "DQL") | contains(content, "dql", caseSensitive:FALSE) | contains(content, "Query") |
| --- | --- | --- | --- |
| `DQL is awesome!` | `true` | `true` | `false` |
| `Dynatrace Query Language` | `false` | `false` | `true` |

### decodeUrl (DQL string function)

Returns a URL-decoded string.

**Syntax**

`decodeUrl(expression)`

**Parameters**

| Parameter | Type | Description | Required |
| --- | --- | --- | --- |
| expression | string | The string expression that will be decoded. | (Required) |

**Returns**

The data type of the returned value is `string`.

**Examples**

**Example 1**

```dql
data record(content = "https%3A%2F%2Fwww.dynatrace.com%2Fplatform%2Fgrail"),
     record(content = "https://www.dynatrace.com/platform/grail")
| fieldsAdd decodeUrl(content)
```

Query result:

| content | decodeUrl(content) |
| --- | --- |
| `https%3A%2F%2Fwww.dynatrace.com%2Fplatform%2Fgrail` | `https://www.dynatrace.com/platform/grail` |
| `https://www.dynatrace.com/platform/grail` | `https://www.dynatrace.com/platform/grail` |

### encodeUrl (DQL string function)

Encodes a URL string by replacing characters that aren't numbers or letters with percentage symbols and hexadecimal numbers.

**Syntax**

`encodeUrl(expression)`

**Parameters**

| Parameter | Type | Description | Required |
| --- | --- | --- | --- |
| expression | string | The string expression that will be encoded. | (Required) |

**Returns**

The data type of the returned value is `string`.

**Examples**

**Example 1**

```dql
data record(content = "https://www.dynatrace.com/platform/grail")
| fieldsAdd encodeUrl(content)
```

Query result:

| content | encodeUrl(content) |
| --- | --- |
| `https://www.dynatrace.com/platform/grail` | `https%3A%2F%2Fwww.dynatrace.com%2Fplatform%2Fgrail` |

### endsWith (DQL string function)

Checks if a string expression ends with a suffix. Returns `true` if does, `false` otherwise.

**Syntax**

`endsWith(expression, suffix [, caseSensitive])`

**Parameters**

| Parameter | Type | Description | Required |
| --- | --- | --- | --- |
| expression | string | The string expression that will be checked. | (Required) |
| suffix | string | The suffix string with which the expression should end. | (Required) |
| caseSensitive | boolean | Whether the check should be done in a case-sensitive way. | (Optional) |

**Returns**

The data type of the returned value is `boolean`.

**Examples**

**Example 1**

```dql
data record(content = "DQL is awesome!"),
     record(content = "Dynatrace Query Language")
| fieldsAdd endsWith(content, "awesome!"),
            endsWith(content, "AWESOME!", caseSensitive: false),
            endsWith(content, "Language")
```

Query result:

| content | endsWith(content, "awesome!") | endsWith(content, "AWESOME!", caseSensitive:FALSE) | endsWith(content, "Language") |
| --- | --- | --- | --- |
| `DQL is awesome!` | `true` | `true` | `false` |
| `Dynatrace Query Language` | `false` | `false` | `true` |

### escape (DQL string function)

Returns an escaped string.

**Escaping rules**

1. Single and double quotes are escaped. Backticks are not escaped.

| Input | Output |
| --- | --- |
| `"` | `\"` |
| `'` | `\'` |

2. Backslashes are escaped.

| Input | Output |
| --- | --- |
| `\` | `\\` |

3. ASCII characters backspace, form feed, new line, carriage return, horizontal tabs are escaped.

| Input | Output |
| --- | --- |
| `<backspace>` | `\b` |
| `<form feed>` | `\f` |
| `<new line>` | `\n` |
| `<carriage return>` | `\r` |
| `<horizontal tab>` | `\t` |

4. ASCII characters within the range 0x20 - 0x7e (printable ASCII characters), that are not covered by any of the above rules, stay as they are.

| Input | Output |
| --- | --- |
| `a` | `a` |
| `1` | `1` |

5. All other ASCII characters are represented as `\xhh`. This applies to the following characters

	- characters within the range 0x00 - 0x07
	- character 0x0b (vertical tab)
	- characters within the range 0x0e - 0x1f
	- character 0x7f

| Input | Output |
| --- | --- |
| `<vertical tab>` | `\x0b` |

6. All characters in extended ASCII space (0x80-0xff) and Unicode characters outside of the ASCII space are represented as `\uhhhh`.

| Input | Output |
| --- | --- |
| `ö` | `\u00f6` |

**Syntax**

`escape(expression)`

**Parameters**

| Parameter | Type | Description | Required |
| --- | --- | --- | --- |
| expression | string expression | The string expression that will be escaped. | (Required) |

**Returns**

The data type of the returned value is `string`.

**Examples**

**Example 1**

```dql
data record(content = """"foo@bar.com""")
| fieldsAdd escape(content)
```

Query result:

| content | escape(content) |
| --- | --- |
| `"foo@bar.com` | `\"foo@bar.com` |

### getCharacter (DQL string function)

Returns the character at a given position from a string expression. Negative values for the position parameter are counted from the end of the string. If a position refers to a position outside the string, the function returns NULL.

**Syntax**

`getCharacter(expression, position)`

**Parameters**

| Parameter | Type | Description | Required |
| --- | --- | --- | --- |
| expression | string | | (Required) |
| position | long | The position at which to get the character. | (Required) |

**Returns**

The data type of the returned value is `string`.

**Examples**

**Example 1**

```dql
data record(content = "DQL is awesome!"),
     record(content = "Dynatrace Query Language")
| fieldsAdd getCharacter(content, 1),
            getCharacter(content, 17),
            getCharacter(content, -1)
```

Query result:

| content | getCharacter(content, 1) | getCharacter(content, 17) | getCharacter(content, -1) |
| --- | --- | --- | --- |
| `DQL is awesome!` | `Q` | *null* | `!` |
| `Dynatrace Query Language` | `y` | `a` | `e` |

### indexOf (DQL string function)

Returns the index of the first occurrence of a substring in a string expression.
Starts to search forward from a given index. Negative values for the `from` parameter are counted from the end of the string.
The default value for `from` is `0` (the search from the start of the string).
The search is case-sensitive.
If the defined substring is not found, the function returns `-1`.

**Syntax**

`indexOf(expression, substring [, from])`

**Parameters**

| Parameter | Type | Description | Required |
| --- | --- | --- | --- |
| expression | string | The string expression in which the substring is searched for. | (Required) |
| substring | string | The substring expression to search for in the expression. | (Required) |
| from | long | The index from which to start the forward search for the first occurrence of the substring within the expression. Negative values are counted from the end of the string. | (Optional) |

**Returns**

The data type of the returned value is `long`.

**Examples**

**Example 1**

```dql
data record(content = "DQL is awesome!"),
     record(content = "Dynatrace Query Language")
| fieldsAdd indexOf(content, "a"),
            indexOf(content, "a", from: 10),
            indexOf(content, "Query")
```

Query result:

| content | indexOf(content, "a") | indexOf(content, "a", from:10) | indexOf(content, "Query") |
| --- | --- | --- | --- |
| `DQL is awesome!` | `7` | `-1` | `-1` |
| `Dynatrace Query Language` | `3` | `17` | `10` |

### jsonField (DQL string function)

Parses a JSON string and extracts one value selected by its name.

**Syntax**

`jsonField(expression, fieldName [, seek])`

**Parameters**

| Parameter | Type | Description | Required |
| --- | --- | --- | --- |
| expression | string | The JSON string that should be parsed. | (Required) |
| fieldName | string | The string literal with the key to be extracted. | (Required) |
| seek | boolean | Flag indicating if the function should search for the first valid JSON object in the expression. The default value is `false`. | (Optional) |

**Returns**

The data type of the returned value is `long`, `double`, `boolean`, `string`, `array` or `record`.

**Examples**

**Example 1**

```dql
data record(content = """{
    "name":"John",
    "children":["Mallory", "Mary"],
    "address":{"city":"Boston", "zip":"02210"}
  }""")
| fieldsAdd jsonField(content, "name")
```

Query result:

| content | jsonField(content, "name") |
| --- | --- |
| `{"name":"John", "children":["Mallory", "Mary"], "address":{"city":"Boston", "zip":"02210"}}` | `John` |

**Example 2**

```dql
data record(content = """JSON: {"name": "John"} ...""")
| fieldsAdd jsonField(content, "name", seek:false)
| fieldsAdd jsonField(content, "name", seek:true)
```

Query result:

| content | jsonField(content, "name", seek:FALSE) | jsonField(content, "name", seek:TRUE) |
| --- | --- | --- |
| `JSON: {"name": "John"} ...` | `null` | `John` |

### jsonPath (DQL string function)

Parses a JSON string and extracts one value selected by a JSONPath expression.

**Syntax**

`jsonPath(expression, jsonPath [, seek])`

**Parameters**

| Parameter | Type | Description | Required |
| --- | --- | --- | --- |
| expression | string | The JSON string that should be parsed. | (Required) |
| jsonPath | string | The string literal with the JSONPath expression of the value to be extracted. | (Required) |
| seek | boolean | Flag indicating if the function should search for the first valid JSON object in the expression. The default value is `false`. | (Optional) |

**Returns**

The data type of the returned value is `long`, `double`, `boolean`, `string`, `array` or `record`.

**Examples**

**Example 1**

```dql
data record(content = """{
    "name":"John",
    "children":["Mallory", "Mary"],
    "address":{"city":"Boston", "zip":"02210"}
  }""")
| fieldsAdd jsonPath(content, "$.children[0]")
| fieldsAdd jsonPath(content, "$.address.city")
| fieldsAdd jsonPath(content, "$['address']['zip']")
```

Query result:

| content | jsonPath(content, "$.children[0]") | jsonPath(content, "$.address.city") | jsonPath(content, "$['address']['zip']") |
| --- | --- | --- | --- |
| `{"name":"John", "children":["Mallory", "Mary"], "address":{"city":"Boston", "zip":"02210"}}` | `Mallory` | `Boston` | `02210` |

**Example 2**

```dql
data record(content = """JSON: {"name": "John"} ...""")
| fieldsAdd jsonPath(content, "$.name", seek:false)
| fieldsAdd jsonPath(content, "$.name", seek:true)
```

Query result:

| content | jsonPath(content, "$.name", seek:FALSE) | jsonPath(content, "$.name", seek:TRUE) |
| --- | --- | --- |
| `JSON: {"name": "John"} ...` | `null` | `John` |

### lastIndexOf (DQL string function)

Returns the index of the last occurrence of a substring in a string expression. Starts to search backward from a given index. Negative values for the from parameter are counted from the end of the string. The default value for from is -1 (search from the end of the string). The search is case-sensitive. If the substring is not found, the function returns `-1`.

**Syntax**

`lastIndexOf(expression, substring [, from])`

**Parameters**

| Parameter | Type | Description | Required |
| --- | --- | --- | --- |
| expression | string | The string expression in which the substring is searched for. | (Required) |
| substring | string | The substring expression to search for in the expression. | (Required) |
| from | long | | (Optional) |

**Returns**

The data type of the returned value is `long`.

**Examples**

**Example 1**

```dql
data record(content = "DQL is awesome!"),
     record(content = "Dynatrace Query Language")
| fieldsAdd lastIndexOf(content, "a"),
            lastIndexOf(content, "a", from: 10),
            lastIndexOf(content, "Query")
```

Query result:

| content | lastIndexOf(content, "a") | lastIndexOf(content, "a", from:10) | lastIndexOf(content, "Query") |
| --- | --- | --- | --- |
| `DQL is awesome!` | `7` | `7` | `-1` |
| `Dynatrace Query Language` | `21` | `6` | `10` |

### levenshteinDistance (DQL string function)

Computes the Levenshtein distance between two input strings.

**Syntax**

`levenshteinDistance(expression, expression)`

**Parameters**

| Parameter | Type | Description | Required |
| --- | --- | --- | --- |
| first expression | string | The first string expression to compute the Levenshtein distance from. | (Required) |
| second | string | The second string expression to compute the Levenshtein distance from. | (Required) |

**Returns**

The data type of the returned value is `long`.

**Examples**

**Example 1**

```dql
data record(a = "DQL is awesome!", b = "Grail is awesome!"),
     record(a = "Dynatrace Query Language", b = "DQL"),
     record(a = "Dynatrace Query Language", b = "dynatrace query language")
| fieldsAdd levenshteinDistance(a, b)
```

Query result:

| a | b | levenshteinDistance(a, b) |
| --- | --- | --- |
| `DQL is awesome!` | `Grail is awesome!` | `5` |
| `Dynatrace Query Language` | `DQL` | `21` |
| `Dynatrace Query Language` | `dynatrace query language` | `3` |

### like (DQL string function)

Tests if a string expression matches a pattern. If the pattern does not contain percent signs, `like()` acts as the `==` operator (equality check). A percent character in the pattern `(%)` matches any sequence of zero or more characters. An underscore in the pattern `(\_)` matches a single character.

**Syntax**

`like(expression, pattern)`

**Parameters**

| Parameter | Type | Description | Required |
| --- | --- | --- | --- |
| expression | string | | (Required) |
| pattern | string | | (Required) |

**Returns**

The data type of the returned value is `boolean`.

**Examples**

**Example 1**

```dql
data record(content = "DQL is awesome!"),
     record(content = "Dynatrace Query Language")
| fieldsAdd like(content, "%DQL%"),
            like(content, "D%L%"),
            like(content, "D_L%")
```

Query result:

| content | like(content, "%DQL%") | like(content, "D%L%") | like(content, "D_L%") |
| --- | --- | --- | --- |
| `DQL is awesome!` | `true` | `true` | `true` |
| `Dynatrace Query Language` | `false` | `true` | `false` |

### lower (DQL string function)

Converts a string to lowercase.

**Syntax**

`lower(expression)`

**Parameters**

| Parameter | Type | Description | Required |
| --- | --- | --- | --- |
| expression | string | The string expression to convert to lowercase. | (Required) |

**Returns**

The data type of the returned value is `string`.

**Examples**

**Example 1**

```dql
data record(content = "DQL is awesome!"),
     record(content = "Dynatrace Query Language")
| fieldsAdd lower(content)
```

Query result:

| content | lower(content) |
| --- | --- |
| `DQL is awesome!` | `dql is awesome!` |
| `Dynatrace Query Language` | `dynatrace query language` |

### matchesPattern (DQL string function)

Tests if a string expression matches the DPL pattern and returns `true` if it does, otherwise, returns `false`.

**Syntax**

`matchesPattern(expression, pattern)`

**Parameters**

| Parameter | Type | Description | Required |
| --- | --- | --- | --- |
| expression | string | A field or string expression to test. | (Required) |
| pattern | string | The matching pattern. | (Required) |

**Returns**

The data type of the returned value is `boolean`.

**Examples**

**Example 1**

```dql
data record(content = "2023-11-01 12:52:12 : 766"),
     record(content = "2023-11-01 12:53:00:123"),
     record(content = "2023-11-01 12:55:59 : 192.168.0.1")
| fieldsAdd matchesPattern(content, "TIME ' : ' LONG"),
            matchesPattern(content, "TIME ' : ' IP")
```

Query result:

| content | matchesPattern(content, "TIME ' : ' LONG") | matchesPattern(content, "TIME ' : ' IP") |
| --- | --- | --- |
| `2023-11-01 12:52:12 : 766` | `true` | `false` |
| `2023-11-01 12:53:00:123` | `false` | `false` |
| `2023-11-01 12:55:59 : 192.168.0.1` | `false` | `true` |

### matchesPhrase (DQL string function)

Matches a phrase against the input string expression using token matchers.

**Syntax**

`matchesPhrase(expression, phrase [, caseSensitive] [, wildcard])`

**Parameters**

| Parameter | Type | Description | Required |
| --- | --- | --- | --- |
| expression | string, array | The expression (string or array of strings) that should be checked. | (Required) |
| phrase | string | The phrase to search for. | (Required) |
| caseSensitive | boolean | Whether the match should be done case-sensitive. Default: `false`. | (Optional) |
| wildcard | string | A single character to use as the wildcard symbol. Default: `*`. | (Optional) |

**Returns**

The data type of the returned value is `boolean`.

**Examples**

**Example 1**

```dql
data record(content = "DQL is awesome!"),
     record(content = "Dynatrace Query Language"),
     record(content = array("DQL", "is", "awesome", "!", "Dynatrace Query Language"))
| fieldsAdd matchesPhrase(content, "DQL"),
            matchesPhrase(content, "Dyna"),
            matchesPhrase(content, "query"),
            matchesPhrase(content, "query", caseSensitive: true)
```

Query result:

| content | matchesPhrase(content, "DQL") | matchesPhrase(content, "Dyna") | matchesPhrase(content, "query") | matchesPhrase(content, "query", caseSensitive:TRUE) |
| --- | --- | --- | --- | --- |
| `DQL is awesome!` | `true` | `false` | `false` | `false` |
| `Dynatrace Query Language` | `false` | `false` | `true` | `false` |
| `[DQL, is, awesome, !, Dynatrace Query Language]` | `true` | `false` | `true` | `false` |

**Pattern matching**

The `matchesPhrase` function supports token matching using wildcards. To match any sequence of zero or more characters in a token, you can use a wildcard character (default: `*`) anywhere in the search phrase. Use the wildcard parameter to match literal `*` characters. A pattern supports a maximum of 64 wildcard characters. Consecutive wildcards (for example, `**`) aren't supported.

**Example 2**

```dql
data record(content = "Dynatrace Query Language"),
     record(content = "DQL is awesome!"),
     record(content = "D*L")
| fieldsAdd matchesPhrase(content, "Dyna*"),
            matchesPhrase(content, "D*L"),
            matchesPhrase(content, "D*L", wildcard:"%")
```

Query result:

| content | `matchesPhrase(content, "Dyna*")` | `matchesPhrase(content, "D*L")` | `matchesPhrase(content, "D*L", wildcard:"%")` |
| --- | --- | --- | --- |
| `Dynatrace Query Language` | `true` | `false` | `false` |
| `DQL is awesome!` | `false` | `true` | `false` |
| `D*L` | `false` | `true` | `true` |

### matchesValue (DQL string function)

Searches records for a specific value in a given attribute. Returns `true` or `false`.

**Syntax**

`matchesValue(expression, value, … [, caseSensitive] [, wildcard])`

**Parameters**

| Parameter | Type | Description | Required |
| --- | --- | --- | --- |
| expression | string, smartscapeId, array | The expression (string or array of strings) that should be checked. | (Required) |
| value | string, array | The value to search for using patterns (supports an array of patterns or a list of patterns). | (Required) |
| caseSensitive | boolean | Whether the match should be done case-sensitive (default: `false`). | (Optional) |
| wildcard | string | A single character to use as the wildcard symbol. Default: `*`. | (Optional) |

**Returns**

The data type of the returned value is `boolean`.

**Examples**

**Example 1**

Values are matched case-insensitive by default:

```dql
data record(content = "User 'käärmanü' failed to login from 192.168.0.1")
| fieldsAdd matchesValue(content, "User*"),
            matchesValue(content, "user*"),
            matchesValue(content, "user*", caseSensitive: true)
```

Query result:

| content | matchesValue(content, "User*") | matchesValue(content, "user*") | matchesValue(content, "user*", caseSensitive:TRUE) |
| --- | --- | --- | --- |
| `User 'käärmanü' failed to login from 192.168.0.1` | `true` | `true` | `false` |

**Example 2**

Only ASCII characters are matched case-insensitive:

```dql
data record(content = "Österreich")
| fieldsAdd matchesValue(content, "österreich"),
            matchesValue(content, "Österreich")
```

Query result:

| content | matchesValue(content, "österreich") | matchesValue(content, "Österreich") |
| --- | --- | --- |
| `Österreich` | `false` | `true` |

**Example 3**

The function handles values of arrays in "any-match" manner.

```dql
data record(technologies = array("Java11", "java17"))
| fieldsAdd matchesValue(technologies, "Java11"),
            matchesValue(technologies, "java"),
            matchesValue(technologies, "java*")
```

Query result:

| technologies | matchesValue(technologies, "Java11") | matchesValue(technologies, "java") | matchesValue(technologies, "java*") |
| --- | --- | --- | --- |
| `[Java11, java17]` | `true` | `false` | `true` |

**Pattern matching**

The `matchesValue` function supports pattern matching using wildcards. To match any sequence of zero or more characters in the expression, you can use a wildcard character (default: `*`) anywhere in the pattern. Use the wildcard parameter to match literal `*` characters. A pattern supports a maximum of 64 wildcard characters. Consecutive wildcards (for example, `**`) aren't supported.

**Example 4**

Values are matched from the beginning. To match parts of the value, use `*` as wildcard symbol:

```dql
data record(content = "User 'käärmanü' failed to login from 192.168.0.1")
| fieldsAdd matchesValue(content, "192.168.0.1"),
            matchesValue(content, "*192.168.0.1"),
            matchesValue(content, "*failed to log*")
```

Query result:

| content | matchesValue(content, "192.168.0.1") | matchesValue(content, "*192.168.0.1") | matchesValue(content, "*failed to log*") |
| --- | --- | --- | --- |
| `User 'käärmanü' failed to login from 192.168.0.1` | `false` | `true` | `true` |

**Multi-pattern comparison**

The `matchesValue()` function supports matching against multiple patterns. You can use it by either providing an array or a list of patterns with the `value` parameter. Only strings are supported as patterns. Other datatypes don't produce a match and are ignored. The `matchesValue()` function returns true if any of the patterns matches. In case none of the patterns produce a match, `false` is returned.

**Example 5**

```dql
data record(content = array("DQL", "is", "awesome", "!"))
| fieldsAdd matchesValue(content, array("Grail", "dql")),
            matchesValue(content, {"Grail", "dql"}),
            matchesValue(content, {"Grail", "dq*"}),
            matchesValue(content, {"Grail", "dq*"}, caseSensitive: true)
```

Query result:

| content | matchesValue(content, array("Grail", "dql")) | matchesValue(content, {"Grail", "dql"}) | matchesValue(content, {"Grail", "dq*"}) | matchesValue(caseSensitive:TRUE, content, {"Grail", "dq*"}) |
| --- | --- | --- | --- | --- |
| `DQL, is, awesome, !` | `true` | `true` | `true` | `false` |

### parse (DQL string function)

Extracts a single value from a string as specified in the pattern or a record if there are multiple named matchers.

**Syntax**

`parse(expression, pattern)`

**Parameters**

| Parameter | Type | Description | Required |
| --- | --- | --- | --- |
| expression | string | A field or string expression to parse. | (Required) |
| pattern | string | The parse pattern. Must conform with patterns (see [DPL](https://docs.dynatrace.com/docs/platform/grail/dynatrace-pattern-language)). | (Required) |

**Returns**

The `parse` function returns a single value, which can be either of primitive type or a record. The result is of primitive type in case of a single named matcher in the DPL pattern. If there are multiple named matchers in the pattern, then the result is a record containing fields corresponding to the names of the matchers.
Fields created from the output of the `parse` function by default get the name of the named matcher in the DPL pattern. In case of multiple named matchers in the pattern, the default field name is `parsed_record`. You can also define alternative field names using an alias expression.

**Examples**

**Example 1**

```dql
data record(src = "1 2"),
     record(src = "45 46 47 48")
| fieldsAdd parse(src, "LONG:result"),
            value = parse(src, "LONG:result"),
            parse(src, "LONG:field1 ' ' LONG:field2")
```

Query result:

| src | result | value | parsed_record |
| --- | --- | --- | --- |
| `1 2` | `1` | `1` | **field1**: `1`**field2**: `2` |
| `45 46 47 48` | `45` | `45` | **field1**: `45`**field2**: `46` |

### parseAll (DQL string function)

Extracts several values from a string as specified in the pattern.
Unlike the [`parse`](#parse-dql-extraction-and-parsing-command) function, `parseAll` returns an array all the time. The array can be empty if no patterns matched. A single element can be primitive type or a record.

**Syntax**

`parseAll(expression, pattern)`

**Parameters**

| Parameter | Type | Description | Required |
| --- | --- | --- | --- |
| expression | string | A field or string expression to parse. | (Required) |
| pattern | string | The parse pattern. Must conform with [DPL patterns](https://docs.dynatrace.com/docs/platform/grail/dynatrace-pattern-language). | (Required) |

**Returns**

The data type of the returned value is `array`.

**Examples**

**Example 1**

```dql
data record(src = "1 2"),
     record(src = "45 46 47 48")
| fieldsAdd parseAll(src, "LONG:result"),
            value = parseAll(src, "LONG:result"),
            parseAll(src, "LONG:field1 ' ' LONG:field2")
```

Query result:

| src | result | value | parsed_records |
| --- | --- | --- | --- |
| `1 2` | `[1, 2]` | `[1, 2]` | [**field1:** `1` **field2** `2`] |
| `45 46 47 48` | `[45, 46, 47, 48]` | `[45, 46, 47, 48]` | [**field1:** `45` **field2** `46`, **field1:** `47` **field2** `48`] |

### punctuation (DQL string function)

Extracts punctuation characters out of an input string.

**Syntax**

`punctuation(expression, [, count] [, withSpace])`

**Parameters**

| Parameter | Type | Description | Required |
| --- | --- | --- | --- |
| expression | string | The string expression from which the punctuation characters are extracted. | (Required) |
| count | positive integer | The maximum number of returned punctuation characters. Default: `32`. | (Optional) |
| withSpace | boolean | Whether space characters should be included. Default: `false`. | (Optional) |

**Returns**

The data type of the returned value is `string`.

**Examples**

**Example 1**

In this example, we extract the punctuation characters from each input string.

```dql
data record(content = "DQL is awesome!"),
     record(content = "Dynatrace Query Language"),
     record(content = "${placeholder}")
| fieldsAdd punctuation(content),
            punctuation(content, count: 2),
            punctuation(content, count: 2, withSpace: true)
```

Query result:

| content | punctuation(content) | punctuation(content, count:2) | punctuation(content, count:2, withSpace:TRUE) |
| --- | --- | --- | --- |
| `DQL is awesome!` | `!` | `!` | `__` |
| `Dynatrace Query Language` | *empty string* | *empty string* | `__` |
| `${placeholder}` | `${}` | `${` | `${` |

### replacePattern (DQL string function)

Replaces each substring of a string that matches the DPL pattern with the given string. The pattern must be defined as a constant string expression. For additional details about pattern syntax, see the [DPL documentation](https://docs.dynatrace.com/docs/platform/grail/dynatrace-pattern-language).

**Syntax**

`replacePattern(expression, pattern, replacement)`

**Parameters**

| Parameter | Type | Description | Required |
| --- | --- | --- | --- |
| expression | string | A field or string expression to replace. | (Required) |
| pattern | string | The replacing pattern. | (Required) |
| replacement | string | The string that should replace the found substrings. | (Required) |

**Returns**

The data type of the returned value is `string`.

**Examples**

**Example 1**

```dql
data record(content = "DQL 2019-08-01 09:30:00"),
     record(content = "Dynatrace Query L4nguage")
| fieldsAdd replacePattern(content, "TIME", "is awesome!"),
            replacePattern(content, "LONG", "a")
```

Query result:

| content | replacePattern(content, "TIME", "is awsome!") | replacePattern(content, "LONG", "a") |
| --- | --- | --- |
| `DQL 2019-08-01 09:30:00` | `DQL is awesome!` | `DQL aaa a:a:a` |
| `Dynatrace Query L4nguage` | `Dynatrace Query L4nguage` | `Dynatrace Query Language` |

### replaceString (DQL string function)

Replaces each substring of a string with a given string. This function replaces only exactly matched substrings from the original string to the replacement. Matching is case-sensitive and doesn't use any wildcards. All found patterns will be replaced if they do not intersect. For instance, replacing `abcabca` in a string with `abca` pattern produces only one replacement. Only the first occurrence at the beginning of the string will be replaced.

**Syntax**

`replaceString(expression, substring, replacement)`

**Parameters**

| Parameter | Type | Description | Required |
| --- | --- | --- | --- |
| expression | string | The field or expression where substrings should be replaced. | (Required) |
| substring | string | The substring that should be replaced. | (Required) |
| replacement | string | The string that should replace the found substrings. | (Required) |

**Returns**

The data type of the returned value is `string`.

**Examples**

**Example 1**

```dql
data record(content = "DQL is awesome!"),
     record(content = "Dynatrace Query Language"),
     record(content = "abcabca")
| fieldsAdd replaceString(content, "awesome", "simple"),
            replaceString(content, "abca", "xyz")
```

Query result:

| content | replaceString(content, "awesome", "simple") | replaceString(content, "abca", "xyz") |
| --- | --- | --- |
| `DQL is awesome!` | `DQL is simple!` | `DQL is awesome!` |
| `Dynatrace Query Language` | `Dynatrace Query Language` | `Dynatrace Query Language` |
| `abcabca` | `abcabca` | `xyzbca` |

### splitByPattern (DQL string function)

Splits a string into an array at each occurrence of the DPL pattern.

**Syntax**

`splitByPattern(expression, pattern)`

**Parameters**

| Parameter | Type | Description | Required |
| --- | --- | --- | --- |
| expression | string | A field or string expression to split. | (Required) |
| pattern | string | The splitting pattern. Must conform with [DPL patterns](https://docs.dynatrace.com/docs/platform/grail/dynatrace-pattern-language). | (Required) |

**Returns**

The data type of the returned value is `array`.

**Examples**

**Example 1**

```dql
data record(content = "one $1 two $4 three"),
     record(content = "foo $1000 bar"),
     record(content = "no separator"),
     record(content = "")
| fieldsAdd splitByPattern(content, " ' $' LONG ' ' ")
```

Query result:

| content | splitByPattern(content, " ' $' LONG ' ' ") |
| --- | --- |
| `one $1 two $4 three` | `[one, two, three]` |
| `foo $1000 bar` | `[foo, bar]` |
| `no separator` | `[no separator]` |
| *empty string* | `[]` |

### splitString (DQL string function)

Splits a string according to the parameters set.

Retrieves an array of substrings of the specified expression that are adjacent to occurrences of the given pattern.

Parameters are interpreted literally. For example, splitting `www.dynatrace.org` by `.` results in `www` and `dynatrace` and `org`.

Using an empty string as a pattern splits the string into one-byte substrings. For example, a split of four characters becomes an array of four strings having one byte each (splitting the `"1234"` expression results in `array("1", "2", "3", "4")`).

> **Note:**
>
> The non-ASCII characters are represented by multiple bytes. Splitting a string containing such characters by `""` breaks these bytes apart into separate invalid strings.

If the pattern is not found in the expression, it returns an array that contains only the input expression.

If the expression starts with one or more occurrences of the pattern, an empty string will be added for each occurrence. For example, `splitString("abc", "a")` results in `"", "bc"`. Analogically, empty strings are added if the pattern is found at the end of the expression.

An empty string is also added for adjacent occurrences of the pattern that do not border the start or end of the string. For example, `splitString("abbc", "b")` results in `"a", "", "c"`.

If the pattern is empty, it splits the expression into one-byte substrings. For example, `splitString("abc", "")` results in `"a", "b", "c"`.

**Syntax**

`splitString(expression, pattern)`

**Parameters**

| Parameter | Type | Description | Required |
| --- | --- | --- | --- |
| expression | string | The string expression to split up into an array. | (Required) |
| pattern | string | The pattern to split the string expression at, or the empty string to split into one-byte strings. | (Required) |

**Returns**

The data type of the returned value is `array`.

**Examples**

**Example 1**

```dql
data record(content = "DQL is awesome!"),
     record(content = "Dynatrace Query Language")
| fieldsAdd splitString(content, " "),
            splitString(content, "is"),
            splitString(content, ""),
            splitString(content, "XYZ")
```

Query result:

| content | splitString(content, " ") | splitString(content, "is") | splitString(content, "") | splitString(content, "XYZ") |
| --- | --- | --- | --- | --- |
| `DQL is awesome!` | `[DQL, is, awesome!]` | `[DQL , awesome!]` | `[D, Q, L, , i, s, , a, w, e, s, o, m, e, !]` | `[DQL is awesome!]` |
| `Dynatrace Query Language` | `[Dynatrace, Query, Language]` | `[Dynatrace Query Language]` | `[D, y, n, a, t, r, a, c, e, , Q, u, e, r, y, , L, a, n, g, u, a, g, e]` | `[Dynatrace Query Language]` |

### startsWith (DQL string function)

Checks if a string expression starts with a prefix. Returns `true` if does, `false` otherwise.

**Syntax**

`startsWith(expression, prefix [, caseSensitive])`

**Parameters**

| Parameter | Type | Description | Required |
| --- | --- | --- | --- |
| expression | string | The string expression that will be checked. | (Required) |
| prefix | string | The prefix string with which the expression should start. | (Required) |
| caseSensitive | boolean | Whether the check should be done in a case-sensitive way. | (Optional) |

**Returns**

The data type of the returned value is `boolean`.

**Examples**

**Example 1**

```dql
data record(content = "DQL is awesome!"),
     record(content = "Dynatrace Query Language")
| fieldsAdd startsWith(content, "D"),
            startsWith(content, "dql", caseSensitive: false)
```

Query result:

| content | startsWith(content, "D") | startsWith(content, "dql", caseSensitive:FALSE) |
| --- | --- | --- |
| `DQL is awesome!` | `true` | `true` |
| `Dynatrace Query Language` | `true` | `false` |

### stringLength (DQL string function)

Returns the length of a string expression. Length is defined as the number of UTF-16 code units, which is often the same as the number of characters in the string. In some cases, the number of characters is smaller than the number of UTF-16 code units, for example when Combining Diacritical Marks are used, or if characters outside the Basic Multilingual Plane (BMP), such as Emoji, are present.

If your use case requires consistent length for the same characters, consider ingesting strings after Unicode normalization.

> **Note:**
>
> No specific normalization form is guaranteed for Dynatrace-provided strings.

**Syntax**

`stringLength(expression)`

**Parameters**

| Parameter | Type | Description | Required |
| --- | --- | --- | --- |
| expression | string | The string expression to get the number of UTF-16 code units for. | (Required) |

**Returns**

The data type of the returned value is `long`.

**Examples**

**Example 1**

```dql
data record(content = "DQL is awesome!"),
     record(content = "Dynatrace Query Language"),
     record(content = "🐕‍🦺")
| fieldsAdd stringLength(content)
```

Query result:

| content | stringLength(content) |
| --- | --- |
| `DQL is awesome!` | `15` |
| `Dynatrace Query Language` | `24` |
| `🐕‍🦺` | `5` |

### substring (DQL string function)

Gets a code unit range using a start index (inclusive) and an end index (exclusive).

Returns an empty string if from `>=` to.

`Indexes >=0` are relative to the start of the string and address consecutive characters from left to right, starting from the index position.

`Indexes <=-1` are relative to the last character of the string and are used to address characters from the right side of an expression, for example, `-2` is the penultimate character.

`Positive indexes` beyond the bounds of the string are assigned to the string length.

`Negative indexes` beyond the bounds of the string are equal to `0`. For example, in the `321` string, the index `-4` is beyond the bounds of the string therefore it equals `0`. However, the index `-2` is located within the bounds of that string and extracts `21` if used as a `from` the index.

The returned substring never starts or ends with an incomplete UTF-16 surrogate pair. Instead of that, it starts or ends with a question mark. This safeguards against the creation of invalid Unicode strings.

**Syntax**

`substring(expression [, from] [, to])`

**Parameters**

| Parameter | Type | Description | Required |
| --- | --- | --- | --- |
| expression | string | The string expression to get a substring of. | (Required) |
| from | long | Index of first code unit to include in sub-string, inclusive, relative to start of `expression` if positive, relative to end if negative. Clamped at string bounds. | (Optional) |
| to | long | Index of last code unit to include in sub-string, exclusive, relative to start of `expression` if positive, relative to end if negative. Clamped at string bounds. | (Optional) |

**Returns**

The data type of the returned value is `string`.

**Examples**

**Example 1**

```dql
data record(content = "DQL is awesome!"),
     record(content = "Dynatrace Query Language")
| fieldsAdd substring(content, from: 4),
            substring(content, from: -2),
            substring(content, from: 4, to: 9),
            substring(content, from: -42, to: 42)
```

Query result:

| content | substring(content, from:4) | substring(content, from:-2) | substring(content, from:4, to:9) | substring(content, from:-42, to:42) |
| --- | --- | --- | --- | --- |
| `DQL is awesome!` | `is awesome!` | `e!` | `is aw` | `DQL is awesome!` |
| `Dynatrace Query Language` | `trace Query Language` | `ge` | `trace` | `Dynatrace Query Language` |

### trim (DQL string function)

Removes leading and trailing whitespaces. Any code point <= ASCII 32 in decimal is considered a whitespace, where ASCII 32 is a blank space.

**Syntax**

`trim(expression)`

**Parameters**

| Parameter | Type | Description | Required |
| --- | --- | --- | --- |
| expression | string | The string expression to remove leading and trailing white-space from. | (Required) |

**Returns**

The data type of the returned value is `string`.

**Examples**

**Example 1**

```dql
data record(content = " DQL is awesome!"),
     record(content = " Dynatrace Query Language ")
| fieldsAdd trim(content)
```

Query result:

| content | trim(content) |
| --- | --- |
| `" DQL is awesome!"` | `DQL is awesome!` |
| `" Dynatrace Query Language "` | `Dynatrace Query Language` |

### unescape (DQL string function)

Returns an unescaped string.

**Unescaping rules**

1. Single quotes, double quotes and backticks are unescaped.

| Input | Output |
| --- | --- |
| `\"` | `"` |
| `\'` | `'` |
| `\`` | ` |

2. Backslashes are unescaped.

| Input | Output |
| --- | --- |
| `\\` | `\` |

3. ASCII characters bell, backspace, form feed, new line, carriage return, horizontal tab and vertical tab are unescaped.

| Input | Output |
| --- | --- |
| `\a` | `<bell>` |
| `\b` | `<backspace>` |
| `\f` | `<form feed>` |
| `\n` | `<new line>` |
| `\r` | `<carriage return>` |
| `\t` | `<horizontal tab>` |
| `\v` | `<vertical tab>` |

4. `\xhh` within standard ASCII space (0x00 - 0x7f) is replaced by the related character.

| Input | Output |
| --- | --- |
| `\x40` | `@` |
| `\x64` | `d` |

5. `\xhh` within extended ASCII space (0x80 - 0xff) is interpreted as `\u00hh` and replaced by the related Unicode character.

| Input | Output |
| --- | --- |
| `\xff` | `ÿ` |

6. `\uhhhh` is replaced by the related Unicode character.

| Input | Output |
| --- | --- |
| `\u002e` | `.` |
| `\u0064` | `d` |

**Syntax**

`unescape(expression)`

**Parameters**

| Parameter | Type | Description | Required |
| --- | --- | --- | --- |
| expression | string expression | The string expression that will be unescaped. | (Required) |

**Returns**

The data type of the returned value is `string`.

**Examples**

**Example 1**

```dql
data record(content = """"foo\x40bar\u002ecom""")
| fieldsAdd unescape(content)
```

Query result:

| content | unescape(content) |
| --- | --- |
| `"foo\x40bar\u002ecom` | `"foo@bar.com` |

### unescapeHtml (DQL string function)

Unescapes HTML in a string by replacing ASCII characters with HTML syntax.

**Syntax**

`unescapeHtml(expression)`

**Parameters**

| Parameter | Type | Description | Required |
| --- | --- | --- | --- |
| expression | string | The string expression that will be unescaped. | (Required) |

**Returns**

The data type of the returned value is `string`.

**Examples**

**Example 1**

```dql
data record(content = "DQL is &lt;bold&gt;awesome&lt;/bold&gt;!"),
     record(content = "&lt;a href=&quot;https://www.dynatrace.com/platform/grail&quot;&gt;Dynatrace Query Language&lt;/a&gt;")
| fieldsAdd unescapeHtml(content)
```

Query result:

| content | unescapeHtml(content) |
| --- | --- |
| `DQL is &lt;bold&gt;awesome&lt;/bold&gt;!` | `DQL is <bold>awesome</bold>!` |
| `&lt;a href=&quot;https://www.dynatrace.com/platform/grail&quot;&gt;Dynatrace Query Language&lt;/a&gt;` | `<a href="https://www.dynatrace.com/platform/grail">Dynatrace Query Language</a>` |

### upper (DQL string function)

Converts a string to uppercase.

**Syntax**

`upper(expression)`

**Parameters**

| Parameter | Type | Description | Required |
| --- | --- | --- | --- |
| expression | string | The string expression to convert to uppercase. | (Required) |

**Returns**

The data type of the returned value is `string`.

**Examples**

**Example 1**

```dql
data record(content = "DQL is awesome!"),
     record(content = "Dynatrace Query Language")
| fieldsAdd upper(content)
```

Query result:

| content | upper(content) |
| --- | --- |
| `DQL is awesome!` | `DQL IS AWESOME!` |
| `Dynatrace Query Language` | `DYNATRACE QUERY LANGUAGE` |

## Mathematical functions

*Source: https://docs.dynatrace.com/docs/platform/grail/dynatrace-query-language/functions/mathematical-functions*

Functions executing mathematical calculations.

### abs (DQL mathematical function)

Returns the absolute value of `numeric_expression`. Returns NULL if `numeric_expression` evaluates to NULL.

**Syntax**

`abs(expression)`

**Parameters**

| Parameter | Type | Description | Required |
| --- | --- | --- | --- |
| expression | double, long, duration | The numeric expression for which to calculate the absolute value. | (Required) |

**Returns**

The data type of the returned value is `double`, `long`, or `duration`.

**Examples**

**Example 1**

```dql
data record(x = -42.13),
     record(x = 0),
     record(x = 6.8545)
| fieldsAdd abs(x)
```

Query result:

| x | abs(x) |
| --- | --- |
| `-42.13` | `42.13` |
| `0` | `0` |
| `6.8545` | `6.8545` |

### acos (DQL mathematical function)

Computes arc cosine of `expression`. The returned angle is in the range `0.0` through pi. Returns `null` if `expression` evaluates to NULL.

**Syntax**

`acos(expression)`

**Parameters**

| Parameter | Type | Description | Required |
| --- | --- | --- | --- |
| expression | double, long | The numeric expression, angle in radians for which to calculate the acos. | (Required) |

**Returns**

The data type of the returned value is `double`.

**Examples**

**Example 1**

```dql
data record(x = -1),
     record(x = 0),
     record(x = 1)
| fieldsAdd acos(x)
```

Query result:

| x | acos(x) |
| --- | --- |
| `-1` | `3.1416` |
| `0` | `1.5708` |
| `1` | `0` |

### asin (DQL mathematical function)

Computes arc sine of `expression`. The returned angle is in the range `-pi/2` through `pi/2`. Returns `null` if `<expression>` evaluates to NULL.

**Syntax**

`asin(expression)`

**Parameters**

| Parameter | Type | Description | Required |
| --- | --- | --- | --- |
| expression | double, long | The numeric expression, angle in radians for which to calculate the asin. | (Required) |

**Returns**

The data type of the returned value is `double`.

**Examples**

**Example 1**

```dql
data record(x = -1),
     record(x = 0),
     record(x = 1)
| fieldsAdd asin(x)
```

Query result:

| x | asin(x) |
| --- | --- |
| `-1` | `-1.5708` |
| `0` | `0` |
| `1` | `1.5708` |

### atan (DQL mathematical function)

Computes the arc tangent of `expression`. The returned angle is in the range `-p/2` through `pi/2`. Returns `null` if `expression` evaluates to NULL.

**Syntax**

`atan(expression)`

**Parameters**

| Parameter | Type | Description | Required |
| --- | --- | --- | --- |
| expression | double, long | The numeric expression, angle in radians for which to calculate the atan. | (Required) |

**Returns**

The data type of the returned value is `double`.

**Examples**

**Example 1**

```dql
data record(x = -1),
     record(x = 0),
     record(x = 1)
| fieldsAdd atan(x)
```

Query result:

| x | atan(x) |
| --- | --- |
| `-1` | `-0.7854` |
| `0` | `0` |
| `1` | `0.7854` |

### atan2 (DQL mathematical function)

Computes the angle theta from the conversion of rectangular coordinates (x, y) to polar coordinates (r, theta). Returns `null` if either of the expressions evaluates to NULL.

**Syntax**

`atan2(ordinate, abscissa)`

**Parameters**

| Parameter | Type | Description | Required |
| --- | --- | --- | --- |
| ordinate | double, long | The ordinate coordinate. | (Required) |
| abscissa | double, long | The abscissa coordinate. | (Required) |

**Returns**

The data type of the returned value is `double`.

**Examples**

**Example 1**

```dql
data record(x = 1, y = 1),
     record(x = 2, y = 3),
     record(x = 4, y = 5)
| fieldsAdd atan2(x, y)
```

Query result:

| x | y | atan2(x, y) |
| --- | --- | --- |
| `1` | `1` | `0.7854` |
| `2` | `3` | `0.588` |
| `4` | `5` | `0.6747` |

### bin (DQL mathematical function)

Rounds values down to a multiple of a given numeric `bin` size.

Used frequently in combination with `summarize , by: ....`. If it encounters a scattered set of values, they will be grouped into a smaller set of specific values.

**Syntax**

`bin(expression, interval)`

**Parameters**

| Parameter | Type | Description | Required |
| --- | --- | --- | --- |
| expression | timestamp, long, double, duration | The expression that should be aligned. | (Required) |
| interval | duration, double, long | The interval by which to align the expression. Constraints: statically evaluated. | (Required) |
| at | timestamp, number, duration | The offset to which each interval should be shifted. Default: 0. Constraints: The offset to which each interval should be shifted. | (Optional) |

**Returns**

The data type of the returned value is `double`, `long`, `duration`, or `timestamp`.

**Examples**

**Example 1**

```dql
data record(x = -42.13),
     record(x = 0),
     record(x = 6.8545),
     record(x = 27)
| fieldsAdd bin(x, 10), bin(x, 10, at:5)
```

Query result:

| x | bin(x, 10) | bin(x, 10, at:5) |
| --- | --- | --- |
| `-42.13` | `-50` | `-45` |
| `0` | `0` | `-5` |
| `6.8545` | `0` | `5` |
| `27` | `20` | `25` |

**Example 2**

```dql
data record(timestamp = toTimestamp("2019-08-01T09:30:00.000-0400")),
     record(timestamp = toTimestamp("2022-12-24T18:13:23.672-0400")),
     record(timestamp = toTimestamp("2023-01-27T23:21:11.459-0400"))
| fieldsAdd bin(timestamp, 1m), bin(timestamp, 1d)
```

Query result:

| timestamp | bin(timestamp, 1m) | bin(timestamp, 1d) |
| --- | --- | --- |
| `2019-08-01T13:30:00.000Z` | `2019-08-01T13:30:00.000Z` | `2019-08-01T00:00:00.000Z` |
| `2022-12-24T22:13:23.672Z` | `2022-12-24T22:13:00.000Z` | `2022-12-24T00:00:00.000Z` |
| `2023-01-28T03:21:11.459Z` | `2023-01-28T03:21:00.000Z` | `2023-01-28T00:00:00.000Z` |

**Example 3**

In this example, we align the `timestamp` to noon.

```dql
data record(timestamp = toTimestamp("2019-08-01T09:30:00.000-0400"))
| fieldsAdd bin(timestamp, 1d, at: 12h)
```

Query result:

| timestamp | bin(timestamp, 1d, at:12h) |
| --- | --- |
| `2019-08-01T13:30:00.000Z` | `2019-08-01T12:00:00.000Z` |

### ceil (DQL mathematical function)

Calculates the smallest (closest to negative infinity) `double` value greater than or equal to the `numeric_expression`; is equal to a mathematical integer. Returns `null` if `numeric_expression` evaluates to NULL. The return type is of the same type as the input parameter.

**Syntax**

`ceil(expression)`

**Parameters**

| Parameter | Type | Description | Required |
| --- | --- | --- | --- |
| expression | double, long | The numeric expression to be rounded up. | (Required) |

**Returns**

The data type of the returned value is `double` or `long`.

**Examples**

**Example 1**

```dql
data record(x = -0.5),
     record(x = 0),
     record(x = 0.5)
| fieldsAdd ceil(x)
```

Query result:

| x | ceil(x) |
| --- | --- |
| `-0.5` | `0` |
| `0` | `0` |
| `0.5` | `1` |

### cos (DQL mathematical function)

Computes the trigonometric cosine of an angle `expression` (in radians). Returns `null` if `expression` evaluates to NULL.

**Syntax**

`cos(expression)`

**Parameters**

| Parameter | Type | Description | Required |
| --- | --- | --- | --- |
| expression | double, long | The numeric expression, angle in radians for which to calculate the sin. | (Required) |

**Returns**

The data type of the returned value is `double`.

**Examples**

**Example 1**

```dql
data record(x = -pi()),
     record(x = 0),
     record(x = pi())
| fieldsAdd cos(x)
```

Query result:

| x | cos(x) |
| --- | --- |
| `-3.1416` | `-1` |
| `0` | `1` |
| `3.1416` | `-1` |

### cosh (DQL mathematical function)

Computes the hyperbolic cosine of an angle `<expression>`. Returns `null` if `<expression>` evaluates to NULL.

**Syntax**

`cosh(expression)`

**Parameters**

| Parameter | Type | Description | Required |
| --- | --- | --- | --- |
| expression | double, long | The numeric expression, angle in radians for which to calculate the cosh. | (Required) |

**Returns**

The data type of the returned value is `double`.

**Examples**

**Example 1**

```dql
data record(x = -1),
     record(x = 0),
     record(x = 1)
| fieldsAdd cosh(x)
```

Query result:

| x | cosh(x) |
| --- | --- |
| `-1` | `1.5431` |
| `0` | `1` |
| `1` | `1.5431` |

### cbrt (DQL mathematical function)

Calculates the real cubic root of a numeric expression.

**Syntax**

`cbrt (numeric_expression)`

**Parameters**

| Parameter | Type | Description | Required |
| --- | --- | --- | --- |
| expression | double, long | The numeric expression for which to calculate the real cubic root. | (Required) |

**Returns**

The data type of the returned value is `double`.

**Examples**

**Example 1**

```dql
data record(x = -8),
     record(x = -42.13),
     record(x = 0),
     record(x = 6.8545)
| fieldsAdd cbrt(x)
```

Query result:

| x | cbrt(x) |
| --- | --- |
| `-8` | `-2` |
| `-42.13` | `-3.4796` |
| `0` | `0` |
| `6.8545` | `1.8996` |

### degreeToRadian (DQL mathematical function)

Converts the numeric expression of an angle in degrees to an approximately equivalent angle as expressed in radians. Returns `null` if `numeric_expr` evaluates to NULL.

**Syntax**

`degreeToRadian(expression)`

**Parameters**

| Parameter | Type | Description | Required |
| --- | --- | --- | --- |
| expression | double, long | The angle to be converted from radians to degrees. | (Required) |

**Returns**

The data type of the returned value is `double`.

**Examples**

**Example 1**

```dql
data record(degree = 90),
     record(degree = 180)
| fieldsAdd degreeToRadian(degree)
```

Query result:

| degree | degreeToRadian(degree) |
| --- | --- |
| `90` | `1.5708` |
| `180` | `3.1416` |

### e (DQL mathematical function)

Returns Euler’s number.

**Syntax**

`e()`

**Returns**

The data type of the returned value is `double`.

**Examples**

**Example 1**

```dql
data record()
| fieldsAdd e()
```

Query result:

| e() |
| --- |
| `2.7183` |

### exp (DQL mathematical function)

Calculates the exponential function `e^x`, where `e` is the Euler's number and `x` is a numeric expression.

**Syntax**

`exp(expression)`

**Parameters**

| Parameter | Type | Description | Required |
| --- | --- | --- | --- |
| expression | double, duration, long | The numeric expression for which to calculate the exponential function. | (Required) |

**Returns**

The data type of the returned value is `double`.

**Examples**

**Example 1**

```dql
data record(x = 1),
     record(x = 4)
| fieldsAdd exp(x)
```

Query result:

| x | exp(x) |
| --- | --- |
| `1` | `2.7183` |
| `4` | `54.5982` |

### floor (DQL mathematical function)

Calculates the largest (closest to positive infinity) `double` value less than or equal to the `numeric_expression`; and is equal to a mathematical integer. Returns NULL if `numeric_expression` evaluates to NULL. The return type is of the same type as the input parameter.

**Syntax**

`floor(expression)`

**Parameters**

| Parameter | Type | Description | Required |
| --- | --- | --- | --- |
| expression | double, long | The numeric expression to be rounded down. | (Required) |

**Returns**

The data type of the returned value is `double` or`long`.

**Examples**

**Example 1**

```dql
data record(x = -0.5),
     record(x = 0),
     record(x = 0.5)
| fieldsAdd floor(x)
```

Query result:

| x | floor(x) |
| --- | --- |
| `-0.5` | `-1` |
| `0` | `0` |
| `0.5` | `0` |

### hypotenuse (DQL mathematical function)

Returns `sqrt(x^2 + y^2)`. Returns `null` if `expression` evaluates to NULL.

**Syntax**

`hypotenuse(x, y)`

**Parameters**

| Parameter | Type | Description | Required |
| --- | --- | --- | --- |
| x | double, long | Length of the first of the catheti. | (Required) |

**Returns**

The data type of the returned value is `double`.

**Examples**

**Example 1**

```dql
data record(x = 1, y = 2),
     record(x = 3, y = 4),
     record(x = 5, y = 6)
| fieldsAdd hypotenuse(x, y)
```

Query result:

| x | y | hypotenuse(x, y) |
| --- | --- | --- |
| `1` | `2` | `2.2361` |
| `3` | `4` | `5` |
| `5` | `6` | `7.8102` |

### log (DQL mathematical function)

Calculates the natural logarithm (the base is `e`, the Euler's number) of a numeric expression.

**Syntax**

`log(expression)`

**Parameters**

| Parameter | Type | Description | Required |
| --- | --- | --- | --- |
| expression | double, long | The numeric expression for which to calculate the natural logarithm (base e). | (Required) |

**Returns**

The data type of the returned value is `double`.

**Examples**

**Example 1**

```dql
data record(x = e()),
     record(x = 0),
     record(x = 1),
     record(x = 6.8545)
| fieldsAdd log(x)
```

Query result:

| x | log(x) |
| --- | --- |
| `2.7183` | `1` |
| `0` | *null* |
| `1` | `0` |
| `6.8545` | `1.9249` |

### log1p (DQL mathematical function)

Calculates log(1+x), where `log` is the natural logarithm and `x` is a numeric expression.

**Syntax**

`log1p(expression)`

**Parameters**

| Parameter | Type | Description | Required |
| --- | --- | --- | --- |
| expression | double, long | The numeric expression for which to add one and calculate the natural logarithm (base e). | (Required) |

**Returns**

The data type of the returned value is `double`.

**Examples**

**Example 1**

```dql
data record(x = 0),
     record(x = 6.8545)
| fieldsAdd log1p(x)
```

Query result:

| x | log1p(x) |
| --- | --- |
| `0` | `0` |
| `6.8545` | `2.0611` |

### log10 (DQL mathematical function)

Calculates the decadic (common) logarithm (the base is 10) of a numeric expression.

**Syntax**

`log10(expression)`

**Parameters**

| Parameter | Type | Description | Required |
| --- | --- | --- | --- |
| expression | double, long | The numeric expression for which to calculate the decadic logarithm (base 10). | (Required) |

**Returns**

The data type of the returned value is `double`.

**Examples**

**Example 1**

```dql
data record(x = 6.8545),
     record(x = 100)
| fieldsAdd log10(x)
```

Query result:

| x | log10(x) |
| --- | --- |
| `6.8545` | `0.836` |
| `100` | `2` |

### pi (DQL mathematical function)

Returns the constant value of PI (Archimedes’ number).

**Syntax**

`pi()`

**Returns**

The data type of the returned value is `double`.

**Examples**

**Example 1**

```dql
data record()
| fieldsAdd pi()
```

Query result:

| pi() |
| --- |
| `3.1416` |

### power (DQL mathematical function)

Raises a numeric expression to a given power.

**Syntax**

`power(base, exponent)`

**Parameters**

| Parameter | Type | Description | Required |
| --- | --- | --- | --- |
| base | double, long | The numeric expression acting as the base of the power calculation. | (Required) |
| exponent | double, long | The numeric expression acting as the exponent of the power calculation. | (Required) |

**Returns**

The data type of the returned value is `double`.

**Examples**

**Example 1**

```dql
data record(base = 2, exponent = 4),
     record(base = 3, exponent = 5)
| fieldsAdd power(base, exponent)
```

Query result:

| base | exponent | power(base, exponent) |
| --- | --- | --- |
| `2` | `4` | `16` |
| `3` | `5` | `243` |

### radianToDegree (DQL mathematical function)

Converts the numeric expression of an angle in radians to an approximately equivalent angle as expressed in degrees. Returns `null` if `numeric_expr` evaluates to NULL.

**Syntax**

`radianToDegree(numeric_expr)`

**Parameters**

| Parameter | Type | Description | Required |
| --- | --- | --- | --- |
| expression | double, long | The angle to be converted from radians to degrees. | (Required) |

**Returns**

The data type of the returned value is `double`.

**Examples**

**Example 1**

```dql
data record(radian = pi() / 2),
     record(radian = pi())
| fieldsAdd radianToDegree(radian)
```

Query result:

| radian | radianToDegree(radian) |
| --- | --- |
| `1.5708` | `90` |
| `3.1416` | `180` |

### random (DQL mathematical function)

Creates a random double value. Generated values aren't deterministic. The value range of the generated double value is between 0.0 (inclusive) and 1.0 (exclusive).

**Syntax**

`random()`

**Returns**

The data type of the returned value is `double`.

**Examples**

**Example 1**

```dql
data record()
| fieldsAdd random()
```

Query result:

| random() |
| --- |
| `0.563` |

### range (DQL mathematical function)

Aligns the given value/timestamp to value range based on the provided alignment parameter. The `range` function is similar to the `bin` function, but produces a range instead, then provides information about the start and the end of the bin the value is aligned to.

**Syntax**

`range(expression, interval [, at])`

**Parameters**

| Parameter | Type | Description | Required |
| --- | --- | --- | --- |
| expressions | expressions | The numeric, timestamp or duration expression that should be aligned into bins. | (Required) |
| interval | expression | The size of bins produced and the values that are aligned to it. Constraints: numeric_expression, duration_expression. | (Required) |
| at | expression | The starting value for the first bin that is produced. Default: 0, EPOCH. | (Optional) |

**Returns**

The data type of the returned value is `record`.

**Examples**

**Example 1**

```dql
data record(x = -42.13),
     record(x = 0),
     record(x = 6.8545),
     record(x = 27)
| fieldsAdd range(x, 10),
            range(x, 10, at: 5)
```

Query result:

| x | range(x, 10) | range(x, 10, at:5) |
| --- | --- | --- |
| `-42.13` | **start**: `-50`**end**: `-40` | **start**: `-45`**end**: `-35` |
| `0` | **start**: `0`**end**: `10` | **start**: `-5`**end**: `5` |
| `6.8545` | **start**: `0`**end**: `10` | **start**: `5`**end**: `15` |
| `27` | **start**: `20`**end**: `30` | **start**: `25`**end**: `35` |

**Example 2**

```dql
data record(timestamp = toTimestamp("2019-08-01T09:30:00.000-0400")),
     record(timestamp = toTimestamp("2022-12-24T18:13:23.672-0400")),
     record(timestamp = toTimestamp("2023-01-27T23:21:11.459-0400"))
| fieldsAdd range(timestamp, 1m),
            range(timestamp, 1d)
```

Query result:

| timestamp | range(timestamp, 1m) | range(timestamp, 1d) |
| --- | --- | --- |
| `2019-08-01T13:30:00.000Z` | **start**: `2019-08-01T13:30:00.000Z`**end**: `2019-08-01T13:31:00.000Z` | **start**: `2019-08-01T00:00:00.000Z`**end**: `2019-08-02T00:00:00.000Z` |
| `2022-12-24T22:13:23.672Z` | **start**: `2022-12-24T22:13:00.000Z`**end**: `2022-12-24T22:14:00.000Z` | **start**: `2022-12-24T00:00:00.000Z`**end**: `2022-12-25T00:00:00.000Z` |
| `2023-01-28T03:21:11.459Z` | **start**: `2023-01-28T03:21:00.000Z`**end**: `2023-01-28T03:22:00.000Z` | **start**: `2023-01-28T00:00:00.000Z`**end**: `2023-01-29T00:00:00.000Z` |

**Example 3**

```dql
data record(timestamp = toTimestamp("2019-08-01T09:30:00.000-0400"))
| fieldsAdd bin(timestamp, 1d, at: 12h)
```

Query result:

| timestamp | bin(timestamp, 1d, at:12h) |
| --- | --- |
| `2019-08-01T13:30:00.000Z` | `2019-08-01T12:00:00.000Z` |

### round (DQL mathematical function)

Rounds any numeric value to the specified number of decimal places. If you don't specify the number of decimal places, it rounds to the nearest integer.
The return type is of the same type as the input parameter.

**Syntax**

`round(expression [, decimals])`

**Parameters**

| Parameter | Type | Description | Required |
| --- | --- | --- | --- |
| expression | double, long | Numeric expression to be rounded. | (Required) |
| decimals | long | Number of places after the decimal point. | (Optional) |

**Returns**

The data type of the returned value is `double` or `long`.

**Examples**

**Example 1**

```dql
data record(x = -0.5),
     record(x = 0),
     record(x = 0.5),
     record(x = 0.55)
| fieldsAdd round(x),
            round(x, decimals: 1)
```

Query result:

| x | round(x) | round(x, decimals:1) |
| --- | --- | --- |
| `-0.5` | `0` | `-0.5` |
| `0` | `0` | `0` |
| `0.5` | `1` | `0.5` |
| `0.55` | `1` | `0.6` |

### signum (DQL mathematical function)

Returns the `signum` (sign) result of an argument. It returns one of four possible values: `-1` (if `numeric_expression` evaluates to a value less than `0`), `0` (if `numeric_expression` evaluates to `0`), `1` (if `numeric_expression` evaluates to a value greater than `0`), or `null` (if `numeric_expression` evaluates to NULL).
The return type is of the same type as the input parameter.

**Syntax**

`signum(expression)`

**Parameters**

| Parameter | Type | Description | Required |
| --- | --- | --- | --- |
| expression | double, long | The numeric expression for which to calculate the signum. | (Required) |

**Returns**

The data type of the returned value is `double` or `long`.

**Examples**

**Example 1**

```dql
data record(x = -42.13),
     record(x = 0),
     record(x = 6.8545)
| fieldsAdd signum(x)
```

Query result:

| x | signum(x) |
| --- | --- |
| `-42.13` | `-1` |
| `0` | `0` |
| `6.8545` | `1` |

### sin (DQL mathematical function)

Computes the trigonometric sine of angle `<expression>` (in radians). Returns `null` if `<expression>` evaluates to NULL.

**Syntax**

`sin(expression)`

**Parameters**

| Parameter | Type | Description | Required |
| --- | --- | --- | --- |
| expression | double, long | The numeric expression, angle in radians for which to calculate the sin. | (Required) |

**Returns**

The data type of the returned value is `double`.

**Examples**

**Example 1**

```dql
data record(x = -pi() / 2),
     record(x = 0),
     record(x = pi() / 2)
| fieldsAdd sin(x)
```

Query result:

| x | sin(x) |
| --- | --- |
| `-1.5708` | `-1` |
| `0` | `0` |
| `1.5708` | `1` |

### sinh (DQL mathematical function)

Computes the hyperbolic sine of `<expression>`. Returns `null` if `<expression>` evaluates to NULL.

**Syntax**

`sinh(expression)`

**Parameters**

| Parameter | Type | Description | Required |
| --- | --- | --- | --- |
| expression | double, long | The numeric expression, angle in radians for which to calculate the sinh. | (Required) |

**Returns**

The data type of the returned value is `double`.

**Examples**

**Example 1**

```dql
data record(x = -1),
     record(x = 0),
     record(x = 1)
| fieldsAdd sinh(x)
```

Query result:

| x | sinh(x) |
| --- | --- |
| `-1` | `-1.1752` |
| `0` | `0` |
| `1` | `1.1752` |

### sqrt (DQL mathematical function)

Computes the positive square root of a numeric expression.

**Syntax**

`sqrt(expression)`

**Parameters**

| Parameter | Type | Description | Required |
| --- | --- | --- | --- |
| expression | double, long | The numeric expression for which to calculate the square root. | (Required) |

**Returns**

The data type of the returned value is `double`.

**Examples**

**Example 1**

```dql
data record(x = 4),
     record(x = 81),
     record(x = -14)
| fieldsAdd sqrt(x)
```

Query result:

| x | sqrt(x) |
| --- | --- |
| `4` | `2` |
| `81` | `9` |
| `-14` | *null* |

### tan (DQL mathematical function)

Computes the trigonometric tangent of angle `expression` (in radians). Returns `null` if `expression` evaluates to NULL.

**Syntax**

`tan(expression)`

**Parameters**

| Parameter | Type | Description | Required |
| --- | --- | --- | --- |
| expression | double, long | The numeric expression, angle in radians for which to calculate the tan. | (Required) |

**Returns**

The data type of the returned value is `double`.

**Examples**

**Example 1**

```dql
data record(x = -pi() / 4),
     record(x = 0),
     record(x = pi() / 4)
| fieldsAdd tan(x)
```

Query result:

| x | tan(x) |
| --- | --- |
| `-0.7854` | `-1` |
| `0` | `0` |
| `0.7854` | `1` |

### tanh (DQL mathematical function)

Computes the hyperbolic tangent of `expression`. Returns `null` if `expression` evaluates to NULL.

**Syntax**

`tanh(expression)`

**Parameters**

| Parameter | Type | Description | Required |
| --- | --- | --- | --- |
| expression | double, long | The numeric expression, angle in radians for which to calculate the tanh. | (Required) |

**Returns**

The data type of the returned value is `double`.

**Examples**

**Example 1**

```dql
data record(x = -1),
     record(x = 0),
     record(x = 1)
| fieldsAdd tanh(x)
```

Query result:

| x | tanh(x) |
| --- | --- |
| `-1` | `-0.7616` |
| `0` | `0` |
| `1` | `0.7616` |

## Time functions

*Source: https://docs.dynatrace.com/docs/platform/grail/dynatrace-query-language/functions/time-functions*

Time functions return the decimal number for a particular time value, calculate the number of time units (days, months, years) between two dates, and allow to determine timestamps and timeframes, among others.

### duration (DQL time function)

Creates a `duration` from the given amount and time unit.

**Syntax**

`duration(value, unit)`

**Parameters**

| Parameter | Type | Description | Required |
| --- | --- | --- | --- |
| value | long, double | The numeric value for the duration. | (Required) |
| unit | string | The time unit of the duration. | (Required) |

**Returns**

The data type of the returned value is `duration`.

**Examples**

**Example 1**

```dql
data record(value = 1000, unit = "ns"),
     record(value = 60, unit = "s"),
     record(value = 1000 * 60 * 60 * 24, unit = "ms"),
     record(value = 24, unit = "h")
| fieldsAdd duration(value, unit)
```

Query result:

| value | unit | duration(value, unit) |
| --- | --- | --- |
| `1,000` | `ns` | `1 µs` |
| `60` | `s` | `1 min` |
| `86,400,000` | `ms` | `1 D` |
| `24` | `h` | `1 D` |

### formatTimestamp (DQL time function)

Formats the timestamp according to a format string (using the defined interval).

Timestamps according to the ISO 8601 standard can be parsed and converted to the timestamp datatype.

All letters `A` to `Z` and `a` to `z` are reserved as pattern letters.
Any non-letter characters, other than `[`, `]`, `{`, `}`, `#` and the single quote will be output directly. However, it is recommended to use single quotes around all characters that you want to output directly to ensure that future changes do not affect your query. Unrecognized pattern letters result in an error. See [Java DateTime Formatter﻿](https://docs.oracle.com/javase/8/docs/api/java/time/format/DateTimeFormatter.html) for the list of supported patterns and symbols.

**Syntax**

`formatTimestamp(timestamp [, interval] [, format] [, timezone] [, locale])`

**Parameters**

| Parameter | Type | Description | Required |
| --- | --- | --- | --- |
| timestamp | timestamp | The timestamp expression that should be formatted. | (Required) |
| interval | duration | The duration expression used to align the timestamp. The value must be constant. | (Optional) |
| format | string | The formatting pattern. The value must be constant. The default value is `"yyyy-mm-dd't'hh:mm:ss.sssssssss"`. | (Optional) |
| timezone | string | The timezone used to format the timestamp. The value must be a string literal. Timezones are based on the IANA Time Zone Database (TZDB). For details see [Java ZoneId﻿](https://docs.oracle.com/javase/8/docs/api/java/time/ZoneId.html). | (Optional) |
| locale | string | The locale used to format the timestamp. The value must be a string literal. Locales use the ISO-639 language code with an optional ISO-3166 country code separated by a hyphen-minus. | (Optional) |

**Returns**

The data type of the returned value is `string`.

**Examples**

**Example 1**

```dql
data record(timestamp = toTimestamp("2019-08-01T09:30:00.000-0400"))
| fieldsAdd formatted = formatTimestamp(timestamp, format:"MM-dd-yyyy"),
            year = formatTimestamp(timestamp, format:"y"),
            month = formatTimestamp(timestamp, format:"M"),
            week = formatTimestamp(timestamp, format:"w"),
            dayofWeek = formatTimestamp(timestamp, format:"E", locale:"en-US"),
            hour = formatTimestamp(timestamp, format:"H"),
            time = formatTimestamp(timestamp, format:"HH:mm, VV"),
            timeET = formatTimestamp(timestamp, format:"HH:mm, VV", timezone:"US/Eastern")
```

Query result:

| timestamp | formatted | year | month | week | dayofWeek | hour | time | timeET |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `2019-08-01T13:30:00.000Z` | `08-01-2019` | `2019` | `8` | `31` | `Thu` | `15` | `15:30, Europe/Berlin` | `09:30, US/Eastern` |

### getDayOfMonth (DQL time function)

Extracts the day of the month from a timestamp.

**Syntax**

`getDayOfMonth(timestamp [, timezone])`

**Parameters**

| Parameter | Type | Description | Required |
| --- | --- | --- | --- |
| timestamp | timestamp | The timestamp expression from which the day of the month will be extracted. | (Required) |
| timezone | string | The timezone that should be used. | (Optional) |

**Returns**

The data type of the returned value is `long`.

**Examples**

**Example 1**

```dql
data record(timestamp = toTimestamp("2019-08-01T09:30:00.000-0400"))
| fieldsAdd getDayOfMonth(timestamp)
```

Query result:

| timestamp | getDayOfMonth(timestamp) |
| --- | --- |
| `2019-08-01T13:30:00.000Z` | `1` |

### getDayOfWeek (DQL time function)

Extracts the day of the week from a timestamp.
The `getDayOfWeek` function always uses UTC as its timezone.
The week starts on Monday and ends on Sunday.

The numeric values represent the following days:

- `1` - Monday
- `2` - Tuesday
- `3` - Wednesday
- `4` - Thursday
- `5` - Friday
- `6` - Saturday
- `7` - Sunday

**Syntax**

`getDayOfWeek(timestamp [, timezone])`

**Parameters**

| Parameter | Type | Description | Required |
| --- | --- | --- | --- |
| timestamp | timestamp | The timestamp expression from which the day of the week will be extracted. | (Required) |
| timezone | string | The timezone that should be used. | (Optional) |

**Returns**

The data type of the returned value is `long`.

**Examples**

**Example 1**

```dql
data record(timestamp = toTimestamp("2019-08-01T09:30:00.000-0400"))
| fieldsAdd getDayOfWeek(timestamp)
```

Query result:

| timestamp | getDayOfWeek(timestamp) |
| --- | --- |
| `2019-08-01T13:30:00.000Z` | `4` |

### getDayOfYear (DQL time function)

Extracts the day of the year from a timestamp.

**Syntax**

`getDayOfYear(timestamp [, timezone])`

**Parameters**

| Parameter | Type | Description | Required |
| --- | --- | --- | --- |
| timestamp | timestamp | The timestamp expression from which the day of the year will be extracted. | (Required) |
| timezone | string | The timezone that should be used. | (Optional) |

**Returns**

The data type of the returned value is `long`.

**Examples**

**Example 1**

```dql
data record(timestamp = toTimestamp("2019-08-01T09:30:00.000-0400"))
| fieldsAdd getDayOfYear(timestamp)
```

Query result:

| timestamp | getDayOfYear(timestamp) |
| --- | --- |
| `2019-08-01T13:30:00.000Z` | `213` |

### getEnd (DQL time function)

Extracts the end timestamp from a timeframe.

**Syntax**

`getEnd(timeframe)`

**Parameters**

| Parameter | Type | Description | Required |
| --- | --- | --- | --- |
| timeframe | timeframe | The timeframe expression from which the end timestamp will be extracted. | (Required) |

**Returns**

The data type of the returned value is `timestamp`.

**Examples**

**Example 1**

```dql
data record(timeframe = timeframe(from:"2019-08-01T09:30:00.000-0400", to:"2019-08-01T09:35:00.000-0400"))
| fieldsAdd getEnd(timeframe)
```

Query result:

| timeframe | getEnd(timeframe) |
| --- | --- |
| **start:** `2019-08-01T13:30:00.000Z`**end:** `2019-08-01T13:35:00.000Z` | `2019-08-01T13:35:00.000Z` |

### getHour (DQL time function)

Extracts the hour from a timestamp.

**Syntax**

`getHour(timestamp [, timezone])`

**Parameters**

| Parameter | Type | Description | Required |
| --- | --- | --- | --- |
| timestamp | timestamp | The timestamp expression from which the hour will be extracted. | (Required) |
| timezone | string | The timezone that should be used. | (Optional) |

**Returns**

The data type of the returned value is `long`.

**Examples**

**Example 1**

```dql
data record(timestamp = toTimestamp("2019-08-01T09:30:00.000-0400"))
| fieldsAdd getHour(timestamp)
```

Query result:

| timestamp | getHour(timestamp) |
| --- | --- |
| `2019-08-01T13:30:00.000Z` | `13` |

### getMinute (DQL time function)

Extracts the minute from a timestamp.

**Syntax**

`getMinute(timestamp [, timezone])`

**Parameters**

| Parameter | Type | Description | Required |
| --- | --- | --- | --- |
| timestamp | timestamp expression | The timestamp expression from which the minute will be extracted. | (Required) |
| timezone | string | The timezone that should be used. | (Optional) |

**Returns**

The data type of the returned value is `long`.

**Examples**

**Example 1**

```dql
data record(timestamp = toTimestamp("2019-08-01T09:30:00.000-0400"))
| fieldsAdd getMinute(timestamp)
```

Query result:

| timestamp | getMinute(timestamp) |
| --- | --- |
| `2019-08-01T13:30:00.000Z` | `30` |

### getMonth (DQL time function)

Extracts the month from a timestamp.

**Syntax**

`getMonth(timestamp [, timezone])`

**Parameters**

| Parameter | Type | Description | Required |
| --- | --- | --- | --- |
| timestamp | timestamp | The timestamp expression from which the month will be extracted. | (Required) |
| timezone | string | The timezone that should be used. | (Optional) |

**Returns**

The data type of the returned value is `long`.

**Examples**

**Example 1**

```dql
data record(timestamp = toTimestamp("2019-08-01T09:30:00.000-0400"))
| fieldsAdd getMonth(timestamp)
```

Query result:

| timestamp | getMonth(timestamp) |
| --- | --- |
| `2019-08-01T15:30:00.000Z` | `8` |

### getStart (DQL time function)

Extracts the start timestamp from a timeframe.

**Syntax**

`getStart(timeframe)`

**Parameters**

| Parameter | Type | Description | Required |
| --- | --- | --- | --- |
| timeframe | timeframe | The timeframe expression from which the start timestamp will be extracted. | (Required) |

**Returns**

The data type of the returned value is `timestamp`.

**Examples**

**Example 1**

```dql
data record(timeframe = timeframe(from:"2019-08-01T09:30:00.000-0400", to:"2019-08-01T09:35:00.000-0400"))
| fieldsAdd getStart(timeframe)
```

Query result:

| timeframe | getStart(timeframe) |
| --- | --- |
| **start:** `2019-08-01T13:30:00.000Z`**end:** `2019-08-01T13:35:00.000Z` | `2019-08-01T13:30:00.000Z` |

### getSecond (DQL time function)

Extracts the second from a timestamp.

**Syntax**

`getSecond(timestamp [, timezone])`

**Parameters**

| Parameter | Type | Description | Required |
| --- | --- | --- | --- |
| timestamp | timestamp | The timestamp expression from which the second will be extracted. | (Required) |
| timezone | string | The timezone that should be used. | (Optional) |

**Returns**

The data type of the returned value is `long`.

**Examples**

**Example 1**

```dql
data record(timestamp = toTimestamp("2019-08-01T09:30:00.000-0400"))
| fieldsAdd getSecond(timestamp)
```

Query result:

| timestamp | getSecond(timestamp) |
| --- | --- |
| `2019-08-01T13:30:00.000Z` | `0` |

### getYear (DQL time function)

Extracts the year from a timestamp.

**Syntax**

`getYear(timestamp [, timezone])`

**Parameters**

| Parameter | Type | Description | Required |
| --- | --- | --- | --- |
| timestamp | timestamp | The timestamp expression from which the year will be extracted. | (Required) |
| timezone | string | The timezone that should be used. | (Optional) |

**Returns**

The data type of the returned value is `long`.

**Examples**

**Example 1**

```dql
data record(timestamp = toTimestamp("2019-08-01T09:30:00.000-0400"))
| fieldsAdd getYear(timestamp)
```

Query result:

| timestamp | getYear(timestamp) |
| --- | --- |
| `2019-08-01T13:30:00.000Z` | `2,019` |

### getWeekOfYear (DQL time function)

Extracts the week of the year from a timestamp.

**Syntax**

`getWeekOfYear(timestamp [, timezone])`

**Parameters**

| Parameter | Type | Description | Required |
| --- | --- | --- | --- |
| timestamp | timestamp | The timestamp expression from which the week of the year will be extracted. | (Required) |
| timezone | string | The timezone that should be used. | (Optional) |

**Returns**

The data type of the returned value is `long`.

**Examples**

**Example 1**

```dql
data record(timestamp = toTimestamp("2019-08-01T09:30:00.000-0400"))
| fieldsAdd getWeekOfYear(timestamp)
```

Query result:

| timestamp | getWeekOfYear(timestamp) |
| --- | --- |
| `2019-08-01T13:30:00.000Z` | `31` |

### now (DQL time function)

Returns the current time as a fixed timestamp of the query start.

**Syntax**

`now()`

**Returns**

The data type of the returned value is `timestamp`.

**Examples**

**Example 1**

```dql
data record()
| fieldsAdd now()
```

Query result:

| now() |
| --- |
| `2023-11-16T08:38:38.360Z` |

### timeframe (DQL time function)

Creates a `timeframe` structure from the given start and end timestamps.

**Syntax**

`timeframe(from [, to])`

**Parameters**

| Parameter | Type | Description | Required |
| --- | --- | --- | --- |
| from | string, timestamp, duration | The start of the timeframe. Can be a timestamp or a duration. Duration is interpreted as an offset from `now()`. | (Required) |
| to | duration, string, timestamp | The end of the timeframe. Can be a timestamp or a duration. Duration is interpreted as an offset from `now()`. The default value is `now()`. | (Optional) |

**Returns**

The data type of the returned value is `timeframe`.

**Examples**

**Example 1**

```dql
data record(timestamp = toTimestamp("2019-08-01T09:30:00.000-0400"))
| fieldsAdd timeframe(from:timestamp - 5m, to: timestamp)
```

Query result:

| timestamp | timeframe(from:timestamp - 5m, to:timestamp) |
| --- | --- |
| `2019-08-01T13:30:00.000Z` | **start**: `2019-08-01T13:25:00.000Z`**end**: `2019-08-01T13:30:00.000Z` |

### timestamp (DQL time function)

Creates a `timestamp` using provided values in mandatory parameters.

**Syntax**

`timestamp(year, month, day, hour, minute, second [, millis] [, micros] [, nanos] [, timezone])`

**Parameters**

| Parameter | Type | Description | Required |
| --- | --- | --- | --- |
| year | long | | (Required) |
| month | long | | (Required) |
| day | long | | (Required) |
| hour | long | | (Required) |
| minute | long | | (Required) |
| second | long | | (Required) |
| millis | long | | (Optional) |
| micros | long | | (Optional) |
| nanos | long | | (Optional) |
| timezone | string | The timezone that should be used. | (Optional) |

**Returns**

The data type of the returned value is `timestamp`.

**Examples**

**Example 1**

```dql
data record()
| fieldsAdd timestamp(year:2019, month:8, day:1, hour:13, minute:30, second:0, timezone:"UTC")
```

Query result:

| timestamp(2019, 8, 1, 13, 30, 0, timezone:"UTC") |
| --- |
| `2019-08-01T13:30:00.000Z` |

### timestampFromUnixMillis (DQL time function)

Creates a `timestamp` from the given milliseconds since Unix epoch.

**Syntax**

`timestampFromUnixMillis(millis)`

**Parameters**

| Parameter | Type | Description | Required |
| --- | --- | --- | --- |
| millis | long | Milliseconds since unix start time. | (Required) |

**Returns**

The data type of the returned value is `timestamp`.

**Examples**

**Example 1**

```dql
data record(millis = 1564666200000)
| fieldsAdd timestampFromUnixMillis(millis)
```

Query result:

| millis | timestampFromUnixMillis(millis) |
| --- | --- |
| `1,564,666,200,000` | `2019-08-01T13:30:00.000Z` |

### timestampFromUnixNanos (DQL time function)

Creates a `timestamp` from the given nanoseconds since Unix epoch.

**Syntax**

`timestampFromUnixNanos(nanos)`

**Parameters**

| Parameter | Type | Description | Required |
| --- | --- | --- | --- |
| nanos | long | Nanoseconds since unix start time. | (Required) |

**Returns**

The data type of the returned value is `timestamp`.

**Examples**

**Example 1**

```dql
data record(nanos = 1564666200000000000)
| fieldsAdd timestampFromUnixNanos(nanos)
```

Query result:

| nanos | timestampFromUnixNanos(nanos) |
| --- | --- |
| `1,564,666,200,000,000,000` | `2019-08-01T13:30:00.000Z` |

### timestampFromUnixSeconds (DQL time function)

Creates a `timestamp` from the given seconds since Unix epoch.

**Syntax**

`timestampFromUnixSeconds(seconds)`

**Parameters**

| Parameter | Type | Description | Required |
| --- | --- | --- | --- |
| seconds | long | Seconds since unix start time. | (Required) |

**Returns**

The data type of the returned value is `timestamp`.

**Examples**

**Example 1**

```dql
data record(seconds = 1564666200)
| fieldsAdd timestampFromUnixSeconds(seconds)
```

Query result:

| seconds | timestampFromUnixSeconds(seconds) |
| --- | --- |
| `1,564,666,200` | `2019-08-01T13:30:00.000Z` |

### unixMillisFromTimestamp (DQL time function)

Converts a timestamp into milliseconds.

**Syntax**

`unixMillisFromTimestamp(timestamp)`

**Parameters**

| Parameter | Type | Description | Required |
| --- | --- | --- | --- |
| timestamp | timestamp | The timestamp expression which will be converted to milliseconds since epoch. | (Required) |

**Returns**

The data type of the returned value is `long`.

**Examples**

**Example 1**

```dql
data record(timestamp = toTimestamp("2019-08-01T09:30:00.000-0400"))
| fieldsAdd unixMillisFromTimestamp(timestamp)
```

Query result:

| timestamp | unixMillisFromTimestamp(timestamp) |
| --- | --- |
| `2019-08-01T13:30:00.000Z` | `1,564,666,200,000` |

### unixNanosFromTimestamp (DQL time function)

Converts a timestamp into nanoseconds.

**Syntax**

`unixNanosFromTimestamp(timestamp)`

**Parameters**

| Parameter | Type | Description | Required |
| --- | --- | --- | --- |
| timestamp | timestamp | The timestamp expression which will be converted to nanoseconds since epoch. | (Required) |

**Returns**

The data type of the returned value is `long`.

**Examples**

**Example 1**

```dql
data record(timestamp = toTimestamp("2019-08-01T09:30:00.000-0400"))
| fieldsAdd unixNanosFromTimestamp(timestamp)
```

Query result:

| timestamp | unixNanosFromTimestamp(timestamp) |
| --- | --- |
| `2019-08-01T13:30:00.000Z` | `1,564,666,200,000,000,000` |

### unixSecondsFromTimestamp (DQL time function)

Converts a timestamp into seconds.

**Syntax**

`unixSecondsFromTimestamp(timestamp)`

**Parameters**

| Parameter | Type | Description | Required |
| --- | --- | --- | --- |
| timestamp | timestamp | The timestamp expression which will be converted to seconds since epoch. | (Required) |

**Returns**

The data type of the returned value is `long`.

**Examples**

**Example 1**

```dql
data record(timestamp = toTimestamp("2019-08-01T09:30:00.000-0400"))
| fieldsAdd unixSecondsFromTimestamp(timestamp)
```

Query result:

| timestamp | unixSecondsFromTimestamp(timestamp) |
| --- | --- |
| `2019-08-01T13:30:00.000Z` | `1,564,666,200` |

## Conversion and casting functions

*Source: https://docs.dynatrace.com/docs/platform/grail/dynatrace-query-language/functions/conversion-and-casting-functions*

> **Reading the compatibility matrices below:** a type name in a cell means the operation is allowed and produces that type, `yes` means allowed, and `no` means not allowed. (The source pages show this as green check and red cross icons.)

Conversion functions convert the expression or value from one data type to another type.

### Converting data types (DQL conversion and casting function)

Functions prefixed with `as(Type)` ensure that a value is of a target type. If the data type is incompatible, they return `null`. These functions are applicable after parsing.

```dql
...
| parse content, "LD'DQL 'KVP{LD:key'='(LONG:valueLong| BOOLEAN:valueBoolean| [!;]*:valueStr)';'?}:q"
| fields timestamp, asLong(q[workTime])
```

#### Casting input data type to the target data type matrix

The `as*T` will try to cast the input to `T` but won't perform any conversions, it will cause an exception for strongly typed fields (marked as Not applicable ) and null for incompatible data types (empty cell).

`asT(arg) => if(typeOf(arg) == ’T’, arg)`

| as*T | asNumber | asInteger | asLong | asDouble | asString | asBoolean | asTimestamp | asDuration | asTimeframe | asGeopoint | asIpAddress | asSummaryStats | asBinary | asArray | asRecord |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `Integer` | `Integer` | yes | no | no | no | no | no | no | no | no | no | no | no | no | no |
| `Long` | `Long` | no | yes | no | no | no | no | no | no | no | no | no | no | no | no |
| `Double` | `Double` | no | no | yes | no | no | no | no | no | no | no | no | no | no | no |
| `String` | no | no | no | no | yes | no | no | no | no | no | no | no | no | no | no |
| `Boolean` | no | no | no | no | no | yes | no | no | no | no | no | no | no | no | no |
| `Timestamp` | no | no | no | no | no | no | yes | no | no | no | no | no | no | no | no |
| `Duration` | no | no | no | no | no | no | no | yes | no | no | no | no | no | no | no |
| `Timeframe` | no | no | no | no | no | no | no | no | yes | no | no | no | no | no | no |
| `Geopoint` | no | no | no | no | no | no | no | no | no | yes | no | no | no | no | no |
| `IpAddress` | no | no | no | no | no | no | no | no | no | no | yes | no | no | no | no |
| `Binary` | no | no | no | no | no | no | no | no | no | no | no | no | yes | no | no |
| `Array` | no | no | no | no | no | no | no | no | no | no | no | no | no | yes | no |
| `Record` | no | no | no | no | no | no | no | no | no | no | no | no | no | no | yes |
| `V<Integer>` | `V<Integer>` | yes | | | | | | | | | | | | | |
| `V<Long>` | `V<Long>` | | yes | | | | | | | | | | | | |
| `V<Double>` | `V<Double>` | | | yes | | | | | | | | | | | |
| `V<String>` | | | | | yes | | | | | | | | | | |
| `V<Boolean>` | | | | | | yes | | | | | | | | | |
| `V<Timestamp>` | | | | | | | yes | | | | | | | | |
| `V<Duration>` | | | | | | | | yes | | | | | | | |
| `V<Timeframe>` | | | | | | | | | yes | | | | | | |
| `V<Geopoint>` | | | | | | | | | | yes | | | | | |
| `V<IpAddress>` | | | | | | | | | | | yes | | | | |
| `V<SummaryStats>` | | | | | | | | | | | | yes | | | |
| `V<Binary>` | | | | | | | | | | | | | yes | | |
| `V<Array>` | | | | | | | | | | | | | | yes | |
| `V<Record>` | | | | | | | | | | | | | | | `V<Record>` |

### asArray (DQL conversion and casting function)

Returns array value if the value is `array`, otherwise, returns `null`.

**Syntax**

`asArray(value)`

**Parameters**

| Parameter | Type | Description | Required |
| --- | --- | --- | --- |
| value | array | | (Required) |

**Returns**

The data type of the returned value is `array`.

**Examples**

**Example 1**

```dql
data record(a = array(2, 3, 7, 7, 1)),
     record(a = "DQL is awesome!"),
     record(a = 3.14)
| fieldsAdd type(a), asArray(a)
```

Query result:

| a | type(a) | asArray(a) |
| --- | --- | --- |
| `[2, 3, 7, 7, 1]` | `array` | `[2, 3, 7, 7, 1]` |
| `DQL is awesome!` | `string` | *null* |
| `3.14` | `double` | *null* |

### asBinary (DQL conversion and casting function)

Returns binary value (byte array) if the value is `binary`, otherwise, returns `null`.

**Syntax**

`asBinary(value)`

**Parameters**

| Parameter | Type | Description | Required |
| --- | --- | --- | --- |
| value | binary | | (Required) |

**Returns**

The data type of the returned value is `binary`.

**Examples**

**Example 1**

```dql
data record(a = 3.14),
     record(a = "dynatrace"),
     record(a = true),
     record(a = decodeBase64ToBinary("ZHluYXRyYWNl"))
| fieldsAdd type(a), asBinary(a)
```

Query result:

| a | type(a) | asBinary(a) |
| --- | --- | --- |
| `3.14` | `double` | *null* |
| `dynatrace` | `string` | *null* |
| `true` | `boolean` | *null* |
| `ZHluYXRyYWNl` | `binary` | `ZHluYXRyYWNl` |

### asBoolean (DQL conversion and casting function)

Returns boolean value if the value is `boolean`, otherwise, returns `null`.

**Syntax**

`asBoolean(value)`

**Parameters**

| Parameter | Type | Description | Required |
| --- | --- | --- | --- |
| value | boolean | | (Required) |

**Returns**

The data type of the returned value is `boolean`.

**Examples**

**Example 1**

```dql
data record(a = true),
     record(a = "true"),
     record(a = 1)
| fieldsAdd type(a), asBoolean(a)
```

Query result:

| a | type(a) | asBoolean(a) |
| --- | --- | --- |
| `true` | `boolean` | `true` |
| `true` | `string` | *null* |
| `1` | `long` | *null* |

### asDouble (DQL conversion and casting function)

Returns `double` value if the value is `double`, otherwise, returns `null`.

**Syntax**

`asDouble(value)`

**Parameters**

| Parameter | Type | Description | Required |
| --- | --- | --- | --- |
| value | double | | (Required) |

**Returns**

The data type of the returned value is `double`.

**Examples**

**Example 1**

```dql
data record(a = 3),
     record(a = 3.14),
     record(a = "3.14")
| fieldsAdd type(a), asDouble(a)
```

Query result:

| a | type(a) | asDouble(a) |
| --- | --- | --- |
| `3` | `long` | *null* |
| `3.14` | `double` | `3.14` |
| `3.14` | `string` | *null* |

### asDuration (DQL conversion and casting function)

Returns duration value if the value is `duration`, otherwise, returns `null`.

**Syntax**

`asDuration(value)`

**Parameters**

| Parameter | Type | Description | Required |
| --- | --- | --- | --- |
| value | duration | | (Required) |

**Returns**

The data type of the returned value is `duration`.

**Examples**

**Example 1**

```dql
data record(a = 15s),
     record(a = 3.14),
     record(a = timeframe(from: "2019-08-01T09:30:00.000-0400", to: "2019-08-01T16:00:00.000-0400")),
     record(a = "42"),
     record(a = "42s")
| fieldsAdd type(a), asDuration(a)
```

Query result:

| a | type(a) | asDuration(a) |
| --- | --- | --- |
| `15 s` | `duration` | `15 s` |
| `3.14` | `double` | *null* |
| **start**: `2019-08-01T13:30:00.000Z`**end**: `2019-08-01T20:00:00.000Z` | `timeframe` | *null* |
| `42` | `string` | *null* |
| `42s` | `string` | *null* |

### asIp (DQL conversion and casting function)

You can use this function to cast to an IP address.

**Syntax**

`asIp(expression)`

**Parameters**

| Parameter | Type | Description | Required |
| --- | --- | --- | --- |
| expression | string expression, ip address | The expression to cast an expression to an IP address. | (Required) |

**Returns**

The data type of the returned value is `ip`.

**Examples**

**Example 1**

```dql
data record(a = ip("127.0.0.1")),
     record(a = "10.0.0.1")
| fieldsAdd type(a), asIp(a)
```

Query result:

| a | type(a) | asIp(a) |
| --- | --- | --- |
| `127.0.0.1` | `ip` | `127.0.0.1` |
| `10.0.0.1` | `string` | *null* |

### asLong (DQL conversion and casting function)

Returns `long` value if the value is `long`, otherwise `null`.

**Syntax**

`asLong(value)`

**Parameters**

| Parameter | Type | Description | Required |
| --- | --- | --- | --- |
| value | long | | (Required) |

**Returns**

The data type of the returned value is `long`.

**Examples**

**Example 1**

```dql
data record(a = 3),
     record(a = 3.14),
     record(a = "3")
| fieldsAdd type(a), asLong(a)
```

Query result:

| a | type(a) | asLong(a) |
| --- | --- | --- |
| `3` | `long` | `3` |
| `3.14` | `double` | *null* |
| `3` | `string` | *null* |

### asNumber (DQL conversion and casting function)

Returns the same value if the value is `integer`, `long`, `double`, otherwise, returns `null`.

**Syntax**

`asNumber(value)`

**Parameters**

| Parameter | Type | Description | Required |
| --- | --- | --- | --- |
| value | double, long | | (Required) |

**Returns**

The data type of the returned value is `double` or `long`.

**Examples**

**Example 1**

```dql
data record(a = 3),
     record(a = 3.14),
     record(a = "3.14")
| fieldsAdd type(a), asNumber(a)
```

Query result:

| a | type(a) | asNumber(a) |
| --- | --- | --- |
| `3` | `long` | `3` |
| `3.14` | `double` | `3.14` |
| `3.14` | `string` | *null* |

### asRecord (DQL conversion and casting function)

Returns record value if the value is `record`, otherwise, returns `null`.

**Syntax**

`asRecord(value)`

**Parameters**

| Parameter | Type | Description | Required |
| --- | --- | --- | --- |
| value | record | | (Required) |

**Returns**

The data type of the returned value is `record`.

**Examples**

**Example 1**

```dql
data record(a = record(b = 3)),
     record(a = 3.14),
     record(a = "3"),
     record(a = array(2, 3, 7, 7, 1))
| fieldsAdd type(a), asRecord(a)
```

Query result:

| a | type(a) | asRecord(a) |
| --- | --- | --- |
| **b**: `3` | `record` | **b**: `3` |
| `3.14` | `double` | *null* |
| `3` | `string` | *null* |
| `[2, 3, 7, 7, 1]` | `array` | *null* |

### asString (DQL conversion and casting function)

Returns string value if the value is `string`, otherwise, returns `null`.

**Syntax**

`asString(value)`

**Parameters**

| Parameter | Type | Description | Required |
| --- | --- | --- | --- |
| value | string | | (Required) |

**Returns**

The data type of the returned value is `string`.

**Examples**

**Example 1**

```dql
data record(a = array(1, 2, 3)),
     record(a = 3.14),
     record(a = "DQL is awesome!"),
     record(a = record(content = "A nested record"))
| fieldsAdd type(a), asString(a)
```

Query result:

| a | type(a) | asString(a) |
| --- | --- | --- |
| `[1, 2, 3]` | `array` | *null* |
| `3.14` | `double` | *null* |
| `DQL is awesome!` | `string` | `DQL is awesome!` |
| **content**: `A nested record` | `record` | *null* |

### asTimeframe (DQL conversion and casting function)

Returns `timeframe` value if the value is `timeframe`, otherwise returns `null`.

**Syntax**

`asTimeframe(value)`

**Parameters**

| Parameter | Type | Description | Required |
| --- | --- | --- | --- |
| value | timeframe | | (Required) |

**Returns**

The data type of the returned value is `timeframe`.

**Examples**

**Example 1**

```dql
data record(timeframe = timeframe(from: "2019-08-01T09:30:00.000-0400", to: "2019-08-01T16:00:00.000-0400")),
     record(timeframe = timeframe(from: - 24h, to: - 2h)),
     record(timeframe = "2019-08-01T15:30:00.000-0400/2019-08-01T22:00:00.000-0400")
| fieldsAdd type(timeframe), asTimeframe(timeframe)
```

Query result:

| timeframe | type(timeframe) | asTimeframe(timeframe) |
| --- | --- | --- |
| **start**: `2019-08-01T13:30:00.000Z`**end**: `2019-08-01T20:00:00.000Z` | `timeframe` | **start**: `2019-08-01T13:30:00.000Z`**end**: `2019-08-01T20:00:00.000Z` |
| **start**: `2023-11-16T10:05:42.927Z`**end**: `2023-11-17T08:05:42.927Z` | `timeframe` | **start**: `2023-11-16T10:05:42.927Z`**end**: `2023-11-17T08:05:42.927Z` |
| `2019-08-01T15:30:00.000-0400/2019-08-01T22:00:00.000-0400` | `string` | *null* |

### asTimestamp (DQL conversion and casting function)

Returns `timestamp` value if the value is `timestamp`, otherwise, returns `null`.

Alternatively use the [toTimestamp](#totimestamp-dql-conversion-and-casting-function) function to convert a `long`, `double` or `string` value to a value of type `timestamp`.

**Syntax**

`asTimestamp(value)`

**Parameters**

| Parameter | Type | Description | Required |
| --- | --- | --- | --- |
| value | timestamp | | (Required) |

**Returns**

The data type of the returned value is `timestamp`.

**Examples**

**Example 1**

```dql
data record(timestamp = timestamp(2019, 8, 1, 13, 30, 0)),
     record(timestamp = 1564666200000000000),
     record(timestamp = "2019-08-01T09:30:00.000-0400")
| fieldsAdd type(timestamp), asTimestamp(timestamp)
```

Query result:

| timestamp | type(timestamp) | asTimestamp(timestamp) |
| --- | --- | --- |
| `2019-08-01T13:30:00.000Z` | `timestamp` | `2019-08-01T13:30:00.000Z` |
| `1,564,666,200,000,000,000` | `long` | *null* |
| `2019-08-01T09:30:00.000-0400` | `string` | *null* |

### asUid (DQL conversion and casting function)

Returns a `uid` value if the value is `uid`, otherwise returns `null`.

**Syntax**

`asUid(value)`

**Parameters**

| Parameter | Type | Description | Required |
| --- | --- | --- | --- |
| value | uid | The value to cast. | (Required) |

**Returns**

The data type of the returned value is `uid`.

**Examples**

**Example 1**

```dql
data record(a = uid64(123)), record(a = 123)
| fields asUid(a)
```

Query result:

| asUid(a) | asUid(a) |
| --- | --- |
| `000000000000007b` | `null` |

### decode (DQL conversion and casting function)

The decode function allows encoding binary data and strings into a string representation, and the opposite way. There are two types of decode functions, BASE64 and BASE16.

**Syntax**

`decodeBase64ToBinary(expression)`

`decodeBase64ToString(expression)`

`decodeBase16ToBinary(expression)`

`decodeBase16ToString(expression)`

**Parameters**

| Parameter | Type | Description | Required |
| --- | --- | --- | --- |
| expression | string | An encoded string that needs to be decoded to a plain string or binary. Retrieves `null` if the encoding format does not match the outcome format. | (Required) |

**Returns**

The data type of the returned value is `binary` or `string`.

**Examples**

**Example 1**

```dql
data record(content = "RFFMIGlzIGF3ZXNvbWUh"),
     record(content = "RHluYXRyYWNlIFF1ZXJ5IExhbmd1YWdl")
| fieldsAdd decodeBase64ToString(content)
```

Query result:

| content | decodeBase64ToString(content) |
| --- | --- |
| `RFFMIGlzIGF3ZXNvbWUh` | `DQL is awesome!` |
| `RHluYXRyYWNlIFF1ZXJ5IExhbmd1YWdl` | `Dynatrace Query Language` |

**Example 2**

```dql
data record(content = "44514c20697320617765736f6d6521"),
       record(content = "44796e617472616365205175657279204c616e6775616765")
| fieldsAdd decodeBase16ToString(content)
```

Query result:

| content | decodeBase16ToString(content) |
| --- | --- |
| `44514c20697320617765736f6d6521` | `DQL is awesome!` |
| `44796e617472616365205175657279204c616e6775616765` | `Dynatrace Query Language` |

### encode (DQL conversion and casting function)

The encode function allows encoding binary data and strings into a string representation, and the opposite way. There are two types of encode functions, BASE64 and BASE16.

**Syntax**

`encodeBase64(expression)`

`encodeBase16(expression)`

**Parameters**

| Parameter | Type | Description | Required |
| --- | --- | --- | --- |
| expression | string, binary | A string or binary expression to encode. | (Required) |

**Returns**

The data type of the returned value is `string`.

**Examples**

**Example 1**

```dql
data record(content = "DQL is awesome!"),
     record(content = "Dynatrace Query Language")
| fieldsAdd encodeBase16(content),
            encodeBase64(content)
```

Query result:

| content | encodeBase16(content) | encodeBase64(content) |
| --- | --- | --- |
| `DQL is awesome!` | `44514c20697320617765736f6d6521` | `RFFMIGlzIGF3ZXNvbWUh` |
| `Dynatrace Query Language` | `44796e617472616365205175657279204c616e6775616765` | `RHluYXRyYWNlIFF1ZXJ5IExhbmd1YWdl` |

### getHighBits (DQL conversion and casting function)

Extracts the most significant bits of an expression. It accepts `uid` or `ip` expression types. For all other types, it returns `null`.

**Syntax**

`getHighBits(expression)`

**Parameters**

| Parameter | Type | Description | Required |
| --- | --- | --- | --- |
| expression | uid, ip address | The expression from which the most significant bits should be extracted. | (Required) |

**Returns**

The data type of the returned value is `long`.

**Examples**

**Example 1**

```dql
data record(a = uid64(123)),
     record(a = uid128(123, 456)),
     record(a = uuid(123, 456)),
	   record(a = ip("127.0.0.1")),
	   record(a = ip("192.168.0.1")),
     record(a = ip("2001:0db8:0000:0000:0000:8a2e:0370:7334")),
     record(a = ip("::1")),
	   record(a = 1),
	   record(a = true),
	   record(a = "foo")
| fields a, getHighBits(a)
```

Query result:

| a | getHighBits(a) |
| --- | --- |
| `000000000000007b` | `0` |
| `000000000000007b00000000000001c8` | `123` |
| `00000000-0000-007b-0000-0000000001c8` | `123` |
| `127.0.0.1` | `0` |
| `192.168.0.1` | `0` |
| `2001:0db8::8a2e:0370:7334` | `2306139568115548160` |
| `::0001` | `0` |
| `1` | ***null*** |
| `true` | ***null*** |
| `foo` | ***null*** |

### getLowBits (DQL conversion and casting function)

Extracts the least significant bits of an expression. It accepts `uid` or `ip` expression types. For all other types, it returns `null`.

**Syntax**

`getLowBits(expression)`

**Parameters**

| Parameter | Type | Description | Required |
| --- | --- | --- | --- |
| expression | uid, ip address | The expression from which to extract the least significant bits. | (Required) |

**Returns**

The data type of the returned value is `long`.

**Examples**

**Example 1**

```dql
data record(a = uid64(123)),
     record(a = uid128(123, 456)),
     record(a = uuid(123, 456)),
	   record(a = ip("127.0.0.1")),
	   record(a = ip("192.168.0.1")),
     record(a = ip("2001:0db8:0000:0000:0000:8a2e:0370:7334")),
     record(a = ip("::1")),
	   record(a = 1),
	   record(a = true),
	   record(a = "foo")
| fields a, getLowBits(a)
```

Query result:

| a | getLowBits(a) |
| --- | --- |
| `000000000000007b` | `123` |
| `000000000000007b00000000000001c8` | `456` |
| `00000000-0000-007b-0000-0000000001c8` | `456` |
| `127.0.0.1` | `2130706433` |
| `192.168.0.1` | `-1062731775` |
| `2001:0db8::8a2e:0370:7334` | `151930230829876` |
| `::0001` | `1` |
| `1` | ***null*** |
| `true` | ***null*** |
| `foo` | ***null*** |

### hexStringToNumber (DQL conversion and casting function)

Converts a hexadecimal string to a number.

**Syntax**

`hexStringToNumber(expression)`

**Parameters**

| Parameter | Type | Description | Required |
| --- | --- | --- | --- |
| expression | string expression | The string expression that will be converted to a number. | (Required) |

**Returns**

The data type of the returned value is `double` or `long`.

**Examples**

**Example 1**

```dql
data record(a = "0x7f"),
     record(a = "100"),
     record(a = "0X80000000")
| fieldsAdd hexStringToNumber(a)
```

Query result:

| a | hexStringToNumber(a) |
| --- | --- |
| `0x7f` | `127` |
| `100` | `256` |
| `0X80000000` | `2,147,483,648` |

### isUid128 (DQL conversion and casting function)

Tests if a `uid` value is of subtype `uid128`.

**Syntax**

`isUid128(expression)`

**Parameters**

| Parameter | Type | Description | Required |
| --- | --- | --- | --- |
| expression | uid | The uid expression that will be checked if it is of subtype uid128. | (Required) |

**Returns**

The data type of the returned value is `boolean`.

**Examples**

**Example 1**

```dql
data record(a = uid64(123)),
     record(a = toUid("000000000000007c")),
     record(a = uid128(123, 456)),
     record(a = toUid("000000000000007c00000000000001c8")),
     record(a = uuid(123, 456)),
     record(a = toUid("00000000-0000-007c-0000-0000000001c8"))
| fieldsAdd isUid128(a)
```

Query result:

| a | isUid128(a) |
| --- | --- |
| `000000000000007b` | `false` |
| `000000000000007c` | `false` |
| `000000000000007b00000000000001c8` | `true` |
| `000000000000007c00000000000001c8` | `true` |
| `00000000-0000-007b-0000-0000000001c8` | `false` |
| `00000000-0000-007c-0000-0000000001c8` | `false` |

### isUid64 (DQL conversion and casting function)

Tests if a `uid` value is of subtype `uid64`.

**Syntax**

`isUid64(expression)`

**Parameters**

| Parameter | Type | Description | Required |
| --- | --- | --- | --- |
| expression | uid | The uid expression that will be checked if it is of subtype uid64. | (Required) |

**Returns**

The data type of the returned value is `boolean`.

**Examples**

**Example 1**

```dql
data record(a = uid64(123)),
     record(a = toUid("000000000000007c")),
     record(a = uid128(123, 456)),
     record(a = toUid("000000000000007c00000000000001c8")),
     record(a = uuid(123, 456)),
     record(a = toUid("00000000-0000-007c-0000-0000000001c8"))
| fieldsAdd isUid64(a)
```

Query result:

| a | isUid64(a) |
| --- | --- |
| `000000000000007b` | `true` |
| `000000000000007c` | `true` |
| `000000000000007b00000000000001c8` | `false` |
| `000000000000007c00000000000001c8` | `false` |
| `00000000-0000-007b-0000-0000000001c8` | `false` |
| `00000000-0000-007c-0000-0000000001c8` | `false` |

### isUuid (DQL conversion and casting function)

Tests if a `uid` value is of subtype `uuid`.

**Syntax**

`isUuid(expression)`

**Parameters**

| Parameter | Type | Description | Required |
| --- | --- | --- | --- |
| expression | uid | The uid expression that will be checked if it is of subtype uuid. | (Required) |

**Returns**

The data type of the returned value is `boolean`.

**Examples**

**Example 1**

```dql
data record(a = uid64(123)),
     record(a = toUid("000000000000007c")),
     record(a = uid128(123, 456)),
     record(a = toUid("000000000000007c00000000000001c8")),
     record(a = uuid(123, 456)),
     record(a = toUid("00000000-0000-007c-0000-0000000001c8"))
| fieldsAdd isUuid(a)
```

Query result:

| a | isUuid(a) |
| --- | --- |
| `000000000000007b` | `false` |
| `000000000000007c` | `false` |
| `000000000000007b00000000000001c8` | `false` |
| `000000000000007c00000000000001c8` | `false` |
| `00000000-0000-007b-0000-0000000001c8` | `true` |
| `00000000-0000-007c-0000-0000000001c8` | `true` |

### numberToHexString (DQL conversion and casting function)

Converts a number to a hexadecimal string.

**Syntax**

`numberToHexString(expression)`

**Parameters**

| Parameter | Type | Description | Required |
| --- | --- | --- | --- |
| expression | numeric expression | The numeric expression that will be converted to a hexadecimal string. | (Required) |

**Returns**

The data type of the returned value is `string`.

**Examples**

**Example 1**

```dql
data record(a = 127),
     record(a = 256),
     record(a = 2147483648)
| fieldsAdd numberToHexString(a)
```

Query result:

| a | numberToHexString(a) |
| --- | --- |
| `127` | `7f` |
| `256` | `100` |
| `2,147,483,648` | `80000000` |

### toArray (DQL conversion and casting function)

Returns the value if it is an `array`. Otherwise, converts a value to the single element array holding that value.

**Syntax**

`toArray(value)`

**Parameters**

| Parameter | Type | Description | Required |
| --- | --- | --- | --- |
| value | array, boolean, double, duration, ip, long, record, string, timeframe, timestamp | | (Required) |

**Returns**

The data type of the returned value is `array`.

**Examples**

**Example 1**

```dql
data record(a = array(2, 3, 7, 7, 1)),
     record(a = "DQL is awesome!"),
     record(a = 3.14)
| fieldsAdd type(a), toArray(a)
```

Query result:

| a | type(a) | toArray(a) |
| --- | --- | --- |
| `[2, 3, 7, 7, 1]` | `array` | `[2, 3, 7, 7, 1]` |
| `DQL is awesome!` | `string` | `[DQL is awesome!]` |
| `3.14` | `double` | `[3.14]` |

### toBoolean (DQL conversion and casting function)

Converts a value to Boolean if the value is of a suitable type. If the argument is an array, the element at position 0 is converted.

Use [`asBoolean(value)`](#asboolean-dql-conversion-and-casting-function) function to return if the value is `boolean` or `variant<boolean>`, otherwise `null`.

Converts string values `true` or `TRUE` to a Boolean `true`.The comparison is case insensitive. Converts other values to Boolean `false`. Converts numeric value 0 to Boolean `false`. Converts other numeric values to Boolean `true`.

**Syntax**

`toBoolean(value)`

**Parameters**

| Parameter | Type | Description | Required |
| --- | --- | --- | --- |
| value | boolean, double, long, string, array | | (Required) |

**Returns**

The data type of the returned value is `boolean`.

**Examples**

**Example 1**

```dql
data record(a = true),
     record(a = "true"),
     record(a = "yes"),
     record(a = 0),
     record(a = 1),
     record(a = 2)
| fieldsAdd type(a), toBoolean(a)
```

Query result:

| a | type(a) | toBoolean(a) |
| --- | --- | --- |
| `true` | `boolean` | `true` |
| `true` | `string` | `true` |
| `yes` | `string` | *null* |
| `0` | `long` | `false` |
| `1` | `long` | `true` |
| `2` | `long` | `true` |

**Example 2**

You can use iterative expressions to convert all elements of an array.

```dql
data record(a = array(true, "false", null, 0, 1, -0.5, -1))
| fieldsAdd toBoolean(a[])
```

Query result:

| a | toBoolean(a[]) |
| --- | --- |
| `[true, "false", null, 0, 1, -0.5, -1]` | `[true, false, null, false, true, false, true]` |

### toDouble (DQL conversion and casting function)

Converts a value to `double` if the value is of a suitable type. If the argument is an `array`, the element at position 0 is converted.

Use [`asDouble(value)`](#asdouble-dql-conversion-and-casting-function) function to return if the value is `double` or `variant<double>`, otherwise `null`.

**Syntax**

`toDouble(value)`

**Parameters**

| Parameter | Type | Description | Required |
| --- | --- | --- | --- |
| value | double, long, string, boolean, ip, timestamp, duration, array | | (Required) |

**Returns**

The data type of the returned value is `double`.

**Examples**

**Example 1**

```dql
data record(a = 3),
     record(a = 3.14),
     record(a = "3.14"),
     record(a = true),
     record(a = toTimestamp("2019-08-01T09:30:00.000-0400")),
     record(a = 15s),
     record(a = ip("10.0.0.1"))
| fieldsAdd type(a), toDouble(a)
```

Query result:

| a | type(a) | toDouble(a) |
| --- | --- | --- |
| `3` | `long` | `3` |
| `3.14` | `double` | `3.14` |
| `3.14` | `string` | `3.14` |
| `true` | `boolean` | `1` |
| `2019-08-01T13:30:00.000Z` | `timestamp` | `1,564,666,200,000,000,000` |
| `15 s` | `duration` | `15,000,000,000` |
| `10.0.0.1` | `ip` | `167,772,161` |

**Example 2**

You can use iterative expressions to convert all elements of an array.

```dql
data record(a = array("0.85", -1.5, 3, "1A3", false, "false", true, "true", 1.6e-3))
| fieldsAdd toDouble(a[])
```

Query result:

| a | toDouble(a[]) |
| --- | --- |
| `["0.85", -1.5, 3, "1A3", false, "false", true, "true", 0.0016]` | `[0.85, -1.5, 3, null, 0, null, 1, null, 0.0016]` |

### toDuration (DQL conversion and casting function)

Converts a value to `duration` if the value is of a suitable type. If the argument is an `array`, the element at position 0 is converted.

**Syntax**

`toDuration(value)`

**Parameters**

| Parameter | Type | Description | Required |
| --- | --- | --- | --- |
| value | duration, double, long, string, timeframe, array | | (Required) |

**Returns**

The data type of the returned value is `duration`.

**Examples**

**Example 1**

```dql
data record(a = 15s),
     record(a = 3.14),
     record(a = timeframe(from: "2019-08-01T09:30:00.000-0400", to: "2019-08-01T16:00:00.000-0400")),
     record(a = "42"),
     record(a = "42s")
| fieldsAdd type(a), toDuration(a)
```

Query result:

| a | type(a) | toDuration(a) |
| --- | --- | --- |
| `15 s` | `duration` | `15 s` |
| `3.14` | `double` | `3 ns` |
| **start**: `2019-08-01T13:30:00.000Z`**end**: `2019-08-01T20:00:00.000Z` | `timeframe` | `6.5 h` |
| `42` | `string` | `42 ns` |
| `42s` | `string` | *null* |

**Example 2**

You can use iterative expressions to convert all elements of an array.

```dql
data record(a = array(15s, 3.14, "42"))
| fieldsAdd toDuration(a[])
```

Query result:

| a | toDuration(a[]) |
| --- | --- |
| `[15s, 3.14, "42"]` | `[15s, 3ns, 42ns]` |

### toIp (DQL conversion and casting function)

You can use this function to convert an expression to an IP address.

**Syntax**

`toIp(expression)`

**Parameters**

| Parameter | Type | Description | Required |
| --- | --- | --- | --- |
| expression | string expression, ip address | The expression to convert an expression to an IP address. | (Required) |

**Returns**

The data type of the returned value is `ip`.

**Examples**

**Example 1**

```dql
data record(a = ip("127.0.0.1")),
     record(a = "10.0.0.1"),
     record(a = "300.0.0.1"),
     record(a = 1234567890)
| fieldsAdd type(a), toIp(a)
```

Query result:

| a | type(a) | toIp(a) |
| --- | --- | --- |
| `127.0.0.1` | `ip` | `127.0.0.1` |
| `10.0.0.1` | `string` | `10.0.0.1` |
| `300.0.0.1` | `string` | *null* |
| `1,234,567,890` | `long` | `73.150.2.210` |

**Example 2**

You can use iterative expressions to convert all elements of an array.

```dql
data record(a = array("127.0.0.1", "10.0.0.1", "192.168.0.1"))
| fieldsAdd toIp(a[])
```

Query result:

| a | toIp(a[]) |
| --- | --- |
| `["127.0.0.1", "10.0.0.1", "192.168.0.1"]` | `[127.0.0.1, 10.0.0.1, 192.168.0.1]` |

### toLong (DQL conversion and casting function)

Converts a value to `long` if the value is of a suitable type. If the argument is an `array`, the element at position 0 is converted.

**Syntax**

`toLong(value)`

**Parameters**

| Parameter | Type | Description | Required |
| --- | --- | --- | --- |
| value | long, double, string, boolean, ip, timestamp, duration, array | | (Required) |

**Returns**

The data type of the returned value is `long`.

**Examples**

**Example 1**

```dql
data record(a = 3),
     record(a = 3.14),
     record(a = "3"),
     record(a = true),
     record(a = false),
     record(a = ip("10.0.0.1")),
     record(a = 15s),
     record(a = toTimestamp("2019-08-01T09:30:00.000-0400"))
| fieldsAdd type(a), toLong(a)
```

Query result:

| a | type(a) | toLong(a) |
| --- | --- | --- |
| `3` | `long` | `3` |
| `3.14` | `double` | `3` |
| `3` | `string` | `3` |
| `true` | `boolean` | `1` |
| `false` | `boolean` | `0` |
| `10.0.0.1` | `ip` | `167,772,161` |
| `15 s` | `duration` | `15,000,000,000` |
| `2019-08-01T13:30:00.000Z` | `timestamp` | `1,564,666,200,000,000,000` |

**Example 2**

You can use iterative expressions to convert all elements of an array.

```dql
data record(a = array(3, 3.14, "3", true, false))
| fieldsAdd toLong(a[])
```

Query result:

| a | toLong(a[]) |
| --- | --- |
| `[3, 3.14, "3", true, false]` | `[3, 3, 3, 1, 0]` |

### toString (DQL conversion and casting function)

Returns the string representation of a value.

**Syntax**

`toString(value)`

**Parameters**

| Parameter | Type | Description | Required |
| --- | --- | --- | --- |
| value | double, boolean, timestamp, timeframe, duration, ip, array, record | Parameter that should be transformed into text form. | (Required) |

**Returns**

The data type of the returned value is `string`.

**Examples**

**Example 1**

```dql
data record(a = array(1, 2, 3)),
     record(a = true),
     record(a = 3),
     record(a = 3.14),
     record(a = 5m),
     record(a = toIp("127.0.0.1")),
     record(a = "DQL is awesome!"),
     record(a = timeframe(from: now() - 5m, to: now())),
     record(a = toTimestamp("2019-08-01T09:30:00.000-0400")),
     record(a = record(content = "A nested record"))
| fieldsAdd type(a), toString(a)
```

Query result:

| a | type(a) | toString(a) |
| --- | --- | --- |
| `[1, 2, 3]` | `array` | `[1, 2, 3]` |
| `true` | `boolean` | `true` |
| `3` | `long` | `3` |
| `3.14` | `double` | `3.14` |
| `5 min` | `duration` | `"05:00.000000000"` |
| `127.0.0.1` | `ip` | `"127.0.0.1"` |
| `DQL is awesome!` | `string` | `DQL is awesome!` |
| **start**: `2023-11-17T10:00:43.724Z`**end**: `2023-11-17T10:05:43.724Z` | `timeframe` | `"2023-11-17T10:00:43.724031180 +0000/2023-11-17T10:05:43.724031180 +0000"` |
| `2019-08-01T13:30:00.000Z` | `timestamp` | `"2019-08-01T13:30:00.000000000 +0000"` |
| **content**: `A nested record` | `record` | `{"content":"A nested record"}` |

### toTimeframe (DQL conversion and casting function)

Converts a value to `timeframe` if the value is of a suitable type. If the argument is an `array`, the element at position 0 is converted.

**Syntax**

`toTimeframe(value)`

**Parameters**

| Parameter | Type | Description | Required |
| --- | --- | --- | --- |
| value | timeframe, string, array | | (Required) |

**Returns**

The data type of the returned value is `timeframe`.

**Examples**

**Example 1**

```dql
data record(timeframe = timeframe(from: "2019-08-01T09:30:00.000-0400", to: "2019-08-01T16:00:00.000-0400")),
     record(timeframe = timeframe(from: - 24h, to: - 2h)),
     record(timeframe = "2019-08-01T09:30:00.000-0400/2019-08-01T16:00:00.000-0400")
| fieldsAdd type(timeframe), toTimeframe(timeframe)
```

Query result:

| timeframe | type(timeframe) | toTimeframe(timeframe) |
| --- | --- | --- |
| **start**: `2019-08-01T13:30:00.000Z`**end**: `2019-08-01T20:00:00.000Z` | `timeframe` | **start**: `2019-08-01T13:30:00.000Z`**end**: `2019-08-01T20:00:00.000Z` |
| **start**: `2023-11-16T10:05:43.784Z`**end**: `2023-11-17T08:05:43.784Z` | `timeframe` | **start**: `2023-11-16T10:05:43.784Z`**end**: `2023-11-17T08:05:43.784Z` |
| `2019-08-01T09:30:00.000-0400/2019-08-01T16:00:00.000-0400` | `string` | **start**: `2019-08-01T13:30:00.000Z`**end**: `2019-08-01T20:00:00.000Z` |

**Example 2**

You can use iterative expressions to convert all elements of an array.

```dql
data record(a = array("2019-08-01T09:30:00.000-0400/2019-08-01T16:00:00.000-0400",
                      "2019-08-01T15:30:00.000-0400/2019-08-01T22:00:00.000-0400"))
| fieldsAdd toTimeframe(a[])
```

Query result:

| a | toTimeframe(a[]) |
| --- | --- |
| `["2019-08-01T09:30:00.000-0400/2019-08-01T16:00:00.000-0400", "2019-08-01T15:30:00.000-0400/2019-08-01T22:00:00.000-0400"]` | [**start**:`2019-08-01T13:30:00.000Z` **end**:`2019-08-01T20:00:00.000Z`, **start**:`2019-08-01T19:30:00.000Z` **end**:`2019-08-02T02:00:00.000Z`] |

### toTimestamp (DQL conversion and casting function)

Converts a value to `timestamp` if the value is of a suitable type. If the argument is an ARRAY, the element at position 0 is converted.

Use [`asTimestamp(<value>)`](#astimestamp-dql-conversion-and-casting-function) function to return if the value is `timestamp` or `variant<timestamp>`, otherwise `null`.

**Syntax**

`toTimestamp(value)`

**Parameters**

| Parameter | Type | Description | Required |
| --- | --- | --- | --- |
| value | timestamp, double, long , string, array | | (Required) |

**Returns**

The data type of the returned value is `timestamp`.

**Examples**

**Example 1**

```dql
data record(timestamp = toTimestamp("2019-08-01T09:30:00.000-0400")),
     record(timestamp = 1564666200000000000),
     record(timestamp = "2019-08-01T09:30:00.000-0400")
| fieldsAdd type(timestamp), toTimestamp(timestamp)
```

Query result:

| timestamp | type(timestamp) | toTimestamp(timestamp) |
| --- | --- | --- |
| `2019-08-01T13:30:00.000Z` | `timestamp` | `2019-08-01T13:30:00.000Z` |
| `1,564,666,200,000,000,000` | `long` | `2019-08-01T13:30:00.000Z` |
| `2019-08-01T09:30:00.000-0400` | `string` | `2019-08-01T13:30:00.000Z` |

**Example 2**

You can use iterative expressions to convert all elements of an array.

```dql
data record(a = array(toTimestamp("2019-08-01T09:30:00.000-0400"),
                                              1564666200000000000,
                                  "2019-08-01T09:30:00.000-0400"))
| fieldsAdd toTimestamp(a[])
```

Query result:

| a | toTimestamp(a[]) |
| --- | --- |
| `[2019-08-01T13:30:00.000Z, 1564666200000000000, "2019-08-01T09:30:00.000-0400"]` | `[2019-08-01T13:30:00.000Z, 2019-08-01T13:30:00.000Z, 2019-08-01T13:30:00.000Z]` |

### toUid (DQL conversion and casting function)

Converts a value to `uid` if the value is of a suitable type.

**Syntax**

`toUid(value)`

**Parameters**

| Parameter | Type | Description | Required |
| --- | --- | --- | --- |
| value | number, string, uid, array | Any convertible value. If the argument is an `array`, the element at position 0 is converted. | (Required) |

**Returns**

The data type of the returned value is `uid`.

**Examples**

**Example 1**

```dql
data record(a = "550e8400-e29b-41d4-a716-446655440000", b = 123, c = uid64(456), d=array(123))
| fields toUid(a), toUid(b), toUid(c), toUid(d)
```

Query result:

| toUid(a) | toUid(b) | toUid(c) | toUid(d) |
| --- | --- | --- | --- |
| `550e8400-e29b-41d4-a716-446655440000` | `000000000000007bt` | `00000000000001c8` | `000000000000007b` |

**Example 2**

You can use iterative expressions to convert all elements of an array.

```dql
data record(a = array("550e8400-e29b-41d4-a716-446655440000", "000000000000007c"))
| fieldsAdd toUid(a[])
```

| a | toUid(a[]) |
| --- | --- |
| `["550e8400-e29b-41d4-a716-446655440000", "000000000000007c"]` | `[550e8400-e29b-41d4-a716-446655440000, 000000000000007c]` |

### type (DQL conversion and casting function)

Returns the type of a value as a `string`.

**Syntax**

`type(expression [, withSubtype])`

**Parameters**

| Parameter | Type | Description | Required |
| --- | --- | --- | --- |
| expression | array, boolean, double, duration, ip, long, record, string, timeframe, timestamp | | (Required) |
| withSubtype | boolean | Whether the subtype information should be included. | (Optional) |

**Returns**

The data type of the returned value is `string`.

**Examples**

**Example 1**

```dql
data record(a = array(1, 2, 3)),
     record(a = true),
     record(a = 3),
     record(a = 3.14),
     record(a = 5m),
     record(a = toIp("127.0.0.1")),
     record(a = toIp("2001:0db8:0000:0000:0000:8a2e:0370:7334")),
     record(a = "DQL is awesome!"),
     record(a = timeframe(from: now() - 5m, to: now())),
     record(a = toTimestamp("2019-08-01T09:30:00.000-0400")),
     record(a = record(content = "A nested record")),
     record(a = uid64(123)),
     record(a = uid128(123, 456)),
     record(a = uuid(123, 456))
| fieldsAdd type(a), type(a, withSubtype:true)
```

Query result:

| a | type(a) | type(a, withSubtype:TRUE) |
| --- | --- | --- |
| `[1, 2, 3]` | `array` | `array` |
| `true` | `boolean` | `boolean` |
| `3` | `long` | `long` |
| `3.14` | `double` | `double` |
| `5 min` | `duration` | `duration` |
| `127.0.0.1` | `ip` | `ip/ipv4` |
| `2001:0db8::8a2e:0370:7334` | `ip` | `ip/ipv6` |
| `DQL is awesome!` | `string` | `string` |
| **start**: `2025-01-10T10:31:17.840Z` **end**: `2025-01-10T10:36:17.840Z` | `timeframe` | `timeframe` |
| `2019-08-01T13:30:00.000Z` | `timestamp` | `timestamp` |
| **content**: `A nested record` | `record` | `record` |
| `000000000000007b` | `uid` | `uid/uid64` |
| `000000000000007b00000000000001c8` | `uid` | `uid/uid128` |
| `00000000-0000-007b-0000-0000000001c8` | `uid` | `uid/uuid` |

### uid128 (DQL conversion and casting function)

Creates a `uid` of subtype `uid128` from two `long` expressions.

**Syntax**

`uid128(mostSignificantBits, leastSignificantBits)`

**Parameters**

| Parameter | Type | Description | Required |
| --- | --- | --- | --- |
| mostSignificantBits | long | The first `long` expression for the most significant bits of a `uid128`. | (Required) |
| leastSignificantBits | long | The second `long` expression for the least significant bits of a `uid128`. | (Required) |

**Returns**

The data type of the returned value is `uid`.

**Examples**

**Example 1**

```dql
data record(a = 123, b = 456)
| fields uid128(a, b)
```

Query result:

| uid128(a, b) |
| --- |
| `000000000000007b00000000000001c8` |

### uid64 (DQL conversion and casting function)

Creates a `uid` of subtype `uid64` from a `long` expression.

**Syntax**

`uid64(expression)`

**Parameters**

| Parameter | Type | Description | Required |
| --- | --- | --- | --- |
| expression | long | The `long` expression for a `uid64`. | (Required) |

**Returns**

The data type of the returned value is `uid`.

**Examples**

**Example 1**

```dql
data record(a = 123)
| fields uid64(a)
```

Query result:

| uid64(a) |
| --- |
| `000000000000007b` |

### uuid (DQL conversion and casting function)

Creates a `uid` of subtype `uuid` from two `long` expressions.

**Syntax**

`uuid(mostSignificantBits, leastSignificantBits)`

**Parameters**

| Parameter | Type | Description | Required |
| --- | --- | --- | --- |
| mostSignificantBits | long | The first `long` expression for the most significant bits of a `uuid`. | (Required) |
| leastSignificantBits | long | The second `long` expression for the least significant bits of a `uuid`. | (Required) |

**Returns**

The data type of the returned value is `uid`.

**Examples**

**Example 1**

```dql
data record(a = 123, b = 456)
| fields uuid(a, b)
```

Query result:

| uuid(a, b) |
| --- |
| `00000000-0000-007b-0000-0000000001c8` |

### smartscapeId (DQL conversion and casting function)

Creates a smartscapeId from the given string and long expression.

**Syntax**

`smartscapeId(type, numericId)`

**Parameters**

| Parameter | Type | Description | Required |
| --- | --- | --- | --- |
| type | string | The type of smartscapeId as `string`. | (Required) |
| numericId | long | The numeric id of smartscapeId as `long`. | (Required) |

**Returns**

The data type of the returned value is `smartscapeId`.

**Examples**

**Example 1**

```dql
data record(a = "HOST", b = 123)
| fields smartscapeId(a, b)
```

Query result:

| smartscapeId(a, b) |
| --- |
| `HOST-000000000000007B` |

### asSmartscapeId (DQL conversion and casting function)

Returns smartscapeId value if the value is `smartscapeId`, otherwise returns `null`.

**Syntax**

`asSmartscapeId(value)`

**Parameters**

| Parameter | Type | Description | Required |
| --- | --- | --- | --- |
| value | string, smartscapeID | The expression to cast as a smartscapeId. | (Required) |

**Returns**

The data type of the returned value can be `smartscapeId` or `null`.

**Examples**

**Example 1**

```dql
data record(a = "SERVICE-00590715D82398FE"),
     record(a = toSmartscapeId("SERVICE-00590715D82398FE")),
     record(a = 1)
| fieldsAdd type(a), asSmartscapeId(a)
```

Query result:

| a | type(a) | asSmartscapeId(a) |
| --- | --- | --- |
| `SERVICE-00590715D82398FE` | `string` | *null* |
| `SERVICE-00590715D82398FE` | `smartscape_id` | `SERVICE-00590715D82398FE` |
| `1` | `long` | *null* |

### toSmartscapeId (DQL conversion and casting function)

Converts a value to `smartscapeId` if the value is of a suitable type. If the argument is an `array`, only the element at position 0 is converted.

**Syntax**

`toSmartscapeId(value)`

**Parameters**

| Parameter | Type | Description | Required |
| --- | --- | --- | --- |
| value | string, array | The expression to convert to a `smartscapeId` if possible. | (Required) |

**Returns**

The data type of the returned value is `smartscapeId`.

**Examples**

**Example 1**

```dql
data record(a = "SERVICE-02E04D7E459555EC", b = array("DISK-000392498B505BD0"))
| fields toSmartscapeId(a), toSmartscapeId(b)
```

Query result:

| toSmartscapeId(a) | toSmartscapeId(b) |
| --- | --- |
| `SERVICE-02E04D7E459555EC` | `DISK-000392498B505BD0` |

## Array functions

*Source: https://docs.dynatrace.com/docs/platform/grail/dynatrace-query-language/functions/array-functions*

Functions related to a collection of items of the same data type stored at adjacent memory locations.

### array (DQL array function)

Creates an `array` from the list of given parameters.

**Syntax**

`array(expression, …)`

**Parameters**

| Parameter | Type | Description | Required |
| --- | --- | --- | --- |
| expression | array, boolean, double, duration, ip, long, record, string, timeframe, timestamp | An element inside the array. | (Required) |

**Returns**

The data type of the returned value is `array`.

**Examples**

**Example 1**

```dql
data record()
| fieldsAdd array(2, 3, 7, 7, 1)
```

Query result:

| array(2, 3, 7, 7, 1) |
| --- |
| `[2, 3, 7, 7, 1]` |

### arrayAvg (DQL array function)

Returns the average of an array. Values that are not numeric are ignored. Returns 0 if there is no matching element.

**Syntax**

`arrayAvg(array)`

**Parameters**

| Parameter | Type | Description | Required |
| --- | --- | --- | --- |
| array | array | | (Required) |

**Returns**

The data type of the returned value is `double`.

**Examples**

**Example 1**

```dql
data record(a = array(2, 3, 7, 7, 1))
| fieldsAdd arrayAvg(a)
```

Query result:

| a | arrayAvg(a) |
| --- | --- |
| `[2, 3, 7, 7, 1]` | `4` |

### arrayConcat (DQL array function)

Concatenates multiple arrays into a single array. This function skips all null values and non-array input parameter values. If no array parameter input is available, it returns null.

**Syntax**

`arrayConcat(array, …)`

**Parameters**

| Parameter | Type | Description | Required |
| --- | --- | --- | --- |
| array | array expression | Array expression that should be combined with others. | (Required) |

**Returns**

The data type of the returned value is `array`.

**Examples**

**Example 1**

```dql
data record(a = array(2, 3, 7, 7, 1), b = array("hello", "world"), c = array(null, 13))
| fieldsAdd arrayConcat(a, b, c)
```

Query result:

| a | b | c | arrayConcat(a, b, c) |
| --- | --- | --- | --- |
| `[2, 3, 7, 7, 1]` | `[hello, world]` | `[NULL, 13]` | `[2, 3, 7, 7, 1, hello, world, NULL, 13]` |

### arrayCumulativeSum (DQL array function)

Returns the cumulative sum, also known as the running total, of the elements of the input array.

**Syntax**

`arrayCumulativeSum(array)`

**Parameters**

| Parameter | Type | Description | Required |
| --- | --- | --- | --- |
| array | array | The input array. | (Required) |

**Returns**

The data type of the returned value is `array`.

**Examples**

**Example 1**

```dql
data record(a = array(2, 3, 7, 7, 1)),
     record(a = array(2, null, 7, null, 1)),
     record(a = array(2, "3", 7, 7, 1))
| fieldsAdd arrayCumulativeSum(a)
```

Query result:

| a | arrayCumulativeSum(a) |
| --- | --- |
| `2, 3, 7, 7, 1` | `[2, 5, 12, 19, 20]` |
| `2, null, 7, null, 1` | `[2, 2, 9, 9, 10]` |
| `2, 3, 7, 7, 1` | ***null*** |

### arrayDelta (DQL array function)

Returns an array where each element is the difference from the previous non-null element, when positive, otherwise it returns 0. Null elements are skipped. The first element of the returned array is null.

**Syntax**

`arrayDelta(array)`

**Parameters**

| Parameter | Type | Description | Required |
| --- | --- | --- | --- |
| array | array | | (Required) |

**Returns**

The data type of the returned value is `array`.

**Examples**

**Example 1**

```dql
data record(a = array(2, 3, 7, 7, 1))
| fieldsAdd arrayDelta(a)
```

Query result:

| a | arrayDelta(a) |
| --- | --- |
| `[2, 3, 7, 7, 1]` | `[NULL, 1, 4, 0, 0]` |

### arrayDiff (DQL array function)

Calculates the element-wise difference between consecutive elements in an array. For each element at index `i > 0`, the result is: `result[i] = array[i] - array[i - 1]`. The first element of the returned array is `null`. The function supports array elements of numeric type (`long`, `double`), `timestamp` or `duration`.

Unlike `arrayDelta`, `arrayDiff` uses the immediate previous element rather than the previous non-null element and preserves negative differences.

**Syntax**

`arrayDiff(array)`

**Parameters**

| Parameter | Type | Description | Required |
| --- | --- | --- | --- |
| array | array | The array expression to get the element-wise difference from. | (Required) |

**Returns**

The data type of the returned value is `array`.

**Examples**

**Example 1**

```dql
data record(a = array(2, 3, 7, 7, 1)),
     record(a = array(5, null, 2, 4, -1)),
     record(a = array(now(), now()+1h, now())),
     record(a = array(2, 3, 1h, now(), 1h, 2h))
| fieldsAdd arrayDiff(a)
```

Query result:

| a | arrayDiff(a) |
| --- | --- |
| `[2, 3, 7, 7, 1]` | `[null, 1, 4, 0, -6]` |
| `[5, null, 2, 4, -1]` | `[null, null, null, 2, -5]` |
| `[now(), now()+1h, now(),]` | `[null, 1h, -1h]` |
| `[2, 3, 1h, now(), 1h, 2h]` | `[null, 1, null, now()-1h, null, 1h]` |

### arrayDistinct (DQL array function)

Returns the array without duplicates. It sorts numbers in ascending order and strings in lexicographic order.

**Syntax**

`arrayDistinct(array)`

**Parameters**

| Parameter | Type | Description | Required |
| --- | --- | --- | --- |
| array | array | | (Required) |

**Returns**

The data type of the returned value is `array`.

**Examples**

**Example 1**

```dql
data record(a = array(2, 3, 7, 7, 1))
| fieldsAdd arrayDistinct(a)
```

Query result:

| a | arrayDistinct(a) |
| --- | --- |
| `[2, 3, 7, 7, 1]` | `[1, 2, 3, 7]` |

### arrayElement (DQL array function)

Extracts a single element with the given index from an array. The index can be defined as any dynamic expression of data type `long`. When the index is a literal, you can alternatively use the bracket notation: `array[...]`.

**Syntax**

`arrayElement(expression, index)`

**Parameters**

| Parameter | Type | Description | Required |
| --- | --- | --- | --- |
| expression | array | The array from which to extract an element. | (Required) |
| index | long | The index of the element to extract. Negative numbers are counted from the end. Use `-1` for the last element of the array. | (Required) |

**Returns**

The data type of the returned value matches the data type of the element at the specified index.

**Examples**

**Example 1**

```dql
data record(a = array(0, 1, 2, 3, 4, 5, 6), i = 2),
     record(a = array("foo", "bar"), i = -1)
| fieldsAdd a[2],
            arrayElement(a, 2),
            arrayElement(a, i),
            arrayElement(a, (arraySize(a)-1) / 2)
```

Query result:

| a | i | a[2] | arrayElement(a, 2) | arrayElement(a, i) | arrayElement(a, (arraySize(a)-1) / 2) |
| --- | --- | --- | --- | --- | --- |
| `[0, 1, 2, 3, 4, 5, 6]` | `2` | `2` | `2` | `2` | `3` |
| `["foo", "bar"]` | `-1` | `null` | `null` | `"bar"` | `"foo"` |

### arrayFirst (DQL array function)

Returns the first non-null element of an array.

**Syntax**

`arrayFirst(arrayName)`

**Parameters**

| Parameter | Type | Description | Required |
| --- | --- | --- | --- |
| array | array | | (Required) |

**Returns**

The data type of the returned value matches the data type of the first element of the input array.

**Examples**

**Example 1**

```dql
data record(a = array(2, 3, 7, 7, 1))
| fieldsAdd arrayFirst(a)
```

Query result:

| a | arrayFirst(a) |
| --- | --- |
| `[2, 3, 7, 7, 1]` | `2` |

### arrayFlatten (DQL array function)

Returns a flattened array.

**Syntax**

`arrayFlatten(array)`

**Parameters**

| Parameter | Type | Description | Required |
| --- | --- | --- | --- |
| array | array | The array that should be flattened. | (Required) |

**Returns**

The data type of the returned value is `array`.

**Examples**

**Example 1**

```dql
data record(a = array(2, 3, 7, 7, 1)),
     record(a = array(array(2, 3), array(7, 7, 1))),
     record(a = array(array(2, 3, null), array(record(a = 7), "7", 1)))
| fieldsAdd arrayFlatten(a)
```

Query result:

| a | arrayFlatten(a) |
| --- | --- |
| `[2, 3, 7, 7, 1]` | `[2, 3, 7, 7, 1]` |
| `[[2, 3], [7, 7, 1]]` | `[2, 3, 7, 7, 1]` |
| [[`2`, `3`, `NULL`], [**a:**`7`, `7`, `1`]] | [`2`, `3`, `NULL`, **a:** `7`, `7`, `1`] |

### arrayIndexOf (DQL array function)

Returns the position of the first member in the array, which is equal to the given value.

**Syntax**

`arrayIndexOf(array, value)`

**Parameters**

| Parameter | Type | Description | Required |
| --- | --- | --- | --- |
| array | array | The array expression in which the value is searched for. | (Required) |
| value | expression | The primitive value to search for in the expression. | (Required) |

**Returns**

The data type of the returned value is `long`.

**Examples**

**Example 1**

```dql
data record(a = array(2, 3, 7, 7, 1))
| fieldsAdd arrayIndexOf(a, 2), arrayIndexOf(a, 7), arrayIndexOf(a, 11)
```

Query result:

| a | arrayIndexOf(a, 2) | arrayIndexOf(a, 7) | arrayIndexOf(a, 11) |
| --- | --- | --- | --- |
| `[2, 3, 7, 7, 1]` | `0` | `2` | `-1` |

### arrayLast (DQL array function)

Returns the last non-null element of an array.

**Syntax**

`arrayLast(array)`

**Parameters**

| Parameter | Type | Description | Required |
| --- | --- | --- | --- |
| array | array, boolean, double, duration, ip, long, record, string, timeframe, timestamp | | (Required) |

**Returns**

The data type of the returned value matches the data type of the last element of the input array.

**Examples**

**Example 1**

```dql
data record(a = array(2, 3, 7, 7, 1))
| fieldsAdd arrayLast(a)
```

Query result:

| a | arrayLast(a) |
| --- | --- |
| `[2, 3, 7, 7, 1]` | `1` |

### arrayLastIndexOf (DQL array function)

Returns position of the last member in the array, which is equal to the given value.

**Syntax**

`arrayLastIndexOf(array, value)`

**Parameters**

| Parameter | Type | Description | Required |
| --- | --- | --- | --- |
| array | array | The array expression in which the value is searched for. | (Required) |
| value | expression | The primitive value to search for in the expression. | (Required) |

**Returns**

The data type of the returned value is `long`.

**Examples**

**Example 1**

```dql
data record(a = array(2, 3, 7, 7, 1))
| fieldsAdd arrayLastIndexOf(a, 2), arrayLastIndexOf(a, 7), arrayLastIndexOf(a, 11)
```

Query result:

| a | arrayLastIndexOf(a, 2) | arrayLastIndexOf(a, 7) | arrayLastIndexOf(a, 11) |
| --- | --- | --- | --- |
| `[2, 3, 7, 7, 1]` | `0` | `3` | `-1` |

### arrayMax (DQL array function)

Returns the maximum element of an array. Strings are compared in lexicographic order.

**Syntax**

`arrayMax(array)`

**Parameters**

| Parameter | Type | Description | Required |
| --- | --- | --- | --- |
| array | array | | (Required) |

**Returns**

The data type of the returned value matches the data type of the last element of the input array.

**Examples**

**Example 1**

```dql
data record(a = array(2, 3, 7, 7, 1))
| fieldsAdd arrayMax(a)
```

Query result:

| a | arrayMax(a) |
| --- | --- |
| `[2, 3, 7, 7, 1]` | `7` |

### arrayMedian (DQL array function)

Returns the median of the members of an array. Returns `null` for arrays with mixed data type. Quantile calculations use an exponential histogram representation suitable for large data sets with high dynamic ranges, producing small relative errors. Results might differ slightly from those obtained through less calculation-efficient methods.

**Syntax**

`arrayMedian(expression)`

**Parameters**

| Parameter | Type | Description | Required |
| --- | --- | --- | --- |
| expression | array | The array from which to compute the median. | (Required) |

**Returns**

The data type of the returned value can be `boolean`, `double`, `duration`, or `timestamp`.

**Examples**

**Example 1**

```dql
fetch bizevents | filter matchesValue(event.category, {"/v1/trade/buy", "/v1/trade/sell"}) | summarize amounts = collectArray(amount), by: event.category | fieldsAdd arrayMedian(amounts)
```

### arrayMin (DQL array function)

Returns the minimum element of an array. Strings are compared in lexicographic order.

**Syntax**

`arrayMin(array)`

**Parameters**

| Parameter | Type | Description | Required |
| --- | --- | --- | --- |
| array | array | | (Required) |

**Returns**

The data type of the returned value matches the data type of the minimum (smallest) element of the input array.

**Examples**

**Example 1**

```dql
data record(a = array(2, 3, 7, 7, 1))
| fieldsAdd arrayMin(a)
```

Query result:

| a | arrayMin(a) |
| --- | --- |
| `[2, 3, 7, 7, 1]` | `1` |

### arrayMovingAvg (DQL array function)

Replaces each element of the input array with the average of current and previous elements within the window.

**Syntax**

`arrayMovingAvg(array, window)`

**Parameters**

| Parameter | Type | Description | Required |
| --- | --- | --- | --- |
| array | array | | (Required) |
| window | double, long | The maximum number of elements to look back at. Maximum 60. | (Required) |

**Returns**

The data type of the returned value is `array`.

**Examples**

**Example 1**

```dql
data record(a = array(2, 3, 7, 7, 1)),
     record(a = array(2, null, 7, null, 1)),
     record(a = array(2, "3", 7, 7, 1))
| fieldsAdd arrayMovingAvg(a, 2), arrayMovingAvg(a, 6)
```

Query result:

| a | arrayMovingAvg(a, 2) | arrayMovingAvg(a, 6) |
| --- | --- | --- |
| `[2, 3, 7, 7, 1]` | `[2, 2.5, 5, 7, 4]` | `[2, 2.5, 4, 4.75, 4]` |
| `[2, NULL, 7, NULL, 1]` | `[2, 2, 7, 7, 1]` | `[2, 2, 4.5, 4.5, 3.3333333333333335]` |
| `[2, 3, 7, 7, 1]` | *null* | *null* |

### arrayMovingMax (DQL array function)

Replaces each element of the input array with the maximum of current and previous elements within the window.

**Syntax**

`arrayMovingMax(array, window)`

**Parameters**

| Parameter | Type | Description | Required |
| --- | --- | --- | --- |
| array | array | | (Required) |
| window | double, long | The maximum number of elements to look back at. Maximum 60. | (Required) |

**Returns**

The data type of the returned value is `array`.

**Examples**

**Example 1**

```dql
data record(a = array(2, 3, 7, 7, 1)),
     record(a = array(2, null, 7, null, 1)),
     record(a = array(2, "3", 7, 7, 1))
| fieldsAdd arrayMovingMax(a, 2), arrayMovingMax(a, 6)
```

Query result:

| a | arrayMovingMax(a, 2) | arrayMovingMax(a, 6) |
| --- | --- | --- |
| `[2, 3, 7, 7, 1]` | `[2, 3, 7, 7, 7]` | `[2, 3, 7, 7, 7]` |
| `[2, NULL, 7, NULL, 1]` | `[2, 2, 7, 7, 1]` | `[2, 2, 7, 7, 7]` |
| `[2, 3, 7, 7, 1]` | *null* | *null* |

### arrayMovingMin (DQL array function)

Replaces each element of the input array with the minimum of current and previous elements within the window.

**Syntax**

`arrayMovingMin(array, windowSize)`

**Parameters**

| Parameter | Type | Description | Required |
| --- | --- | --- | --- |
| array | array | | (Required) |
| window | double, long | The maximum number of elements to look back at. Maximum 60. | (Required) |

**Returns**

The data type of the returned value is `array`.

**Examples**

**Example 1**

```dql
data record(a = array(2, 3, 7, 7, 1)),
     record(a = array(2, null, 7, null, 1)),
     record(a = array(2, "3", 7, 7, 1))
| fieldsAdd arrayMovingMin(a, 2), arrayMovingMin(a, 6)
```

Query result:

| a | arrayMovingMin(a, 2) | arrayMovingMin(a, 6) |
| --- | --- | --- |
| `[2, 3, 7, 7, 1]` | `[2, 2, 3, 7, 1]` | `[2, 2, 2, 2, 1]` |
| `[2, NULL, 7, NULL, 1]` | `[2, 2, 7, 7, 1]` | `[2, 2, 2, 2, 1]` |
| `[2, 3, 7, 7, 1]` | *null* | *null* |

### arrayMovingSum (DQL array function)

Replaces each element of the input array with the sum of current and previous elements within the window.

**Syntax**

`arrayMovingSum(array, windowSize)`

**Parameters**

| Parameter | Type | Description | Required |
| --- | --- | --- | --- |
| array | array | | (Required) |
| window | double, long | The maximum number of elements to look back at. Maximum 60. | (Required) |

**Returns**

The data type of the returned value is `array`.

**Examples**

**Example 1**

```dql
data record(a = array(2, 3, 7, 7, 1)),
     record(a = array(2, null, 7, null, 1)),
     record(a = array(2, "3", 7, 7, 1))
| fieldsAdd arrayMovingSum(a, 2), arrayMovingSum(a, 6)
```

Query result:

| a | arrayMovingSum(a, 2) | arrayMovingSum(a, 6) |
| --- | --- | --- |
| `[2, 3, 7, 7, 1]` | `[2, 5, 10, 14, 8]` | `[2, 5, 12, 19, 20]` |
| `[2, NULL, 7, NULL, 1]` | `[2, 2, 7, 7, 1]` | `[2, 2, 9, 9, 10]` |
| `[2, 3, 7, 7, 1]` | *null* | *null* |

### arrayPercentile (DQL array function)

Calculates a given percentile of an array. Quantile calculations use an exponential histogram representation suitable for large data sets with high dynamic ranges, producing small relative errors. Results might differ slightly from those obtained through less calculation-efficient methods.

**Syntax**

`arrayPercentile(expression, percentile)`

**Parameters**

| Parameter | Type | Description | Required |
| --- | --- | --- | --- |
| expression | array | The array from which to compute a percentile. | (Required) |
| percentile | double, long | The percentile to compute, between 0 and 100. | (Required) |

**Returns**

The data type of the returned value can be `boolean`, `double`, `duration`, or `timestamp`.

**Examples**

**Example 1**

```dql
fetch bizevents | filter matchesValue(event.category, {"/v1/trade/buy", "/v1/trade/sell"}) | summarize amounts = collectArray(amount), by: event.category | fieldsAdd arrayPercentile(amounts, 90)
```

### arrayRemoveNulls (DQL array function)

Returns the array where NULL elements are removed.

**Syntax**

`arrayRemoveNulls(array)`

**Parameters**

| Parameter | Type | Description | Required |
| --- | --- | --- | --- |
| array | array | | (Required) |

**Returns**

The data type of the returned value is `array`.

**Examples**

**Example 1**

```dql
data record(a = array(2, 3, null, 7, 7, 1))
| fieldsAdd arrayRemoveNulls(a)
```

Query result:

| a | arrayRemoveNulls(a) |
| --- | --- |
| `[2, 3, NULL, 7, 7, 1]` | `[2, 3, 7, 7, 1]` |

### arrayReverse (DQL array function)

Returns the array with elements in reversed order.

**Syntax**

`arrayReverse(array)`

**Parameters**

| Parameter | Type | Description | Required |
| --- | --- | --- | --- |
| array | array | | (Required) |

**Returns**

The data type of the returned value is `array`.

**Examples**

**Example 1**

```dql
data record(a = array(2, 3, 7, 7, 1))
| fieldsAdd arrayReverse(a)
```

Query result:

| a | arrayReverse(a) |
| --- | --- |
| `[2, 3, 7, 7, 1]` | `[1, 7, 7, 3, 2]` |

### arraySize (DQL array function)

Returns the size of an array.

**Syntax**

`arraySize(array)`

**Parameters**

| Parameter | Type | Description | Required |
| --- | --- | --- | --- |
| array | array | | (Required) |

**Returns**

The data type of the returned value is `long`.

**Examples**

**Example 1**

```dql
data record(a = array(2, 3, 7, 7, 1))
| fieldsAdd arraySize(a)
```

Query result:

| a | arraySize(a) |
| --- | --- |
| `[2, 3, 7, 7, 1]` | `5` |

### arraySlice (DQL array function)

Extracts a slice from the input array using a `from` index (inclusive) and a `to` index (exclusive). Indexes that are `>= 0` are counted from the start of the array, and indexes `< 0` are counted from the end of the array. The index `0` represents the first array element and index `-1` represents the last array element. Positive indexes beyond the array length are clamped to the array end, and negative indexes beyond the start are clamped to the array start. If `from >= to`, the function returns an empty array.

**Syntax**

`arraySlice(array [, from] [, to])`

**Parameters**

| Parameter | Type | Description | Required |
| --- | --- | --- | --- |
| array | array | The array expression to get the slice from. | (Required) |
| from | long | Index of the first element to include in the slice (inclusive). Default: `0`. | (Optional) |
| to | long | Index of the last element to include in the slice (exclusive). Default: array length. | (Optional) |

**Returns**

The data type of the returned value is `array`.

**Examples**

**Example 1**

```dql
data record(a = array(0, 1, 2, 3, 4))
| fieldsAdd arraySlice(a),
            arraySlice(a, from: 2),
            arraySlice(a, from: -2),
            arraySlice(a, to: -1),
            arraySlice(a, from: -100, to: 100),
            arraySlice(a, from: -1, to: 1),
            arraySlice(a, from: 100, to: 101)
```

Query result:

| a | arraySlice(a) | arraySlice(a, from: 2) | arraySlice(a, from: -2) | arraySlice(a, to: -1) | arraySlice(a, from: -100, to: 100) | arraySlice(a, from: -1, to: 1) | arraySlice(a, from: 100, to: 101) |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `[0,1,2,3,4]` | `[0,1,2,3,4]` | `[2,3,4]` | `[3,4]` | `[0,1,2,3]` | `[0,1,2,3,4]` | `[]` | `[]` |

### arraySort (DQL array function)

Returns the array with elements sorted in ascending order by default. If you need to control the order, use the `direction` parameter.

**Syntax**

`arraySort(array, direction)`

**Parameters**

| Parameter | Type | Description | Required |
| --- | --- | --- | --- |
| array | array | | (Required) |
| direction | string | A sort order. Possible values: ascending, descending. Default: ascending. | (Optional) |

**Returns**

The data type of the returned value is `array`.

**Examples**

**Example 1**

```dql
data record(a = array(2, 3, 7, 7, 1))
| fieldsAdd arraySort(a), arraySort(a, direction: "descending")
```

Query result:

| a | arraySort(a) | arraySort(a, direction:"descending") |
| --- | --- | --- |
| `[2, 3, 7, 7, 1]` | `[1, 2, 3, 7, 7]` | `[7, 7, 3, 2, 1]` |

### arraySum (DQL array function)

Returns the sum of an array. Values that are not numeric are ignored. Returns 0 if there is no matching element.

**Syntax**

`arraySum(array)`

**Parameters**

| Parameter | Type | Description | Required |
| --- | --- | --- | --- |
| array | array | | (Required) |

**Returns**

The data type of the returned value is `double`.

**Examples**

**Example 1**

```dql
data record(a = array(2, 3, 7, 7, 1))
| fieldsAdd arraySum(a)
```

Query result:

| a | arraySum(a) |
| --- | --- |
| `[2, 3, 7, 7, 1]` | `20` |

### arrayToString (DQL array function)

Converts an array into a string. You can specify the optional `delimiter` parameter to add a delimiter between elements in the output string.

**Syntax**

`arrayToString(expression [, delimiter])`

**Parameters**

| Parameter | Type | Description | Required |
| --- | --- | --- | --- |
| expression | array | The array to convert to a string. | (Required) |
| delimiter | string | The character(s) to insert between array elements. Default: `""` (none). | (Optional) |

**Returns**

The data type of the returned value is `string`.

**Examples**

**Example 1**

```dql
data record(a = array(1, 2, 3)),
     record(a = array("D", "Q", "L"))
| fieldsAdd arrayToString(a), arrayToString(a, delimiter:", ")
```

Query result:

| a | arrayToString(a) | arrayToString(a, delimiter:", ") |
| --- | --- | --- |
| `[1, 2, 3]` | `"123"` | `"1, 2, 3"` |
| `["D", "Q", "L"]` | `"DQL"` | `"D, Q, L"` |

## Join functions

*Source: https://docs.dynatrace.com/docs/platform/grail/dynatrace-query-language/functions/join-functions*

Functions that join records from subqueries.

### lookup (DQL join function)

Returns a record from a subquery (the lookup table) producing a match between a field in the source table (`sourceField`) and a field in the lookup table (`lookupField`).

In contrast to the `lookup` command, the `lookup` function nests all included fields in the form of a DQL record.

In a case, where more than one match is produced in the lookup table, only the first matching record of the lookup table is returned. When the key values in the source and lookup table are both `null`, corresponding records aren't matched.

**Syntax**

`lookup(lookupTable, lookupField [, sourceField] [, executionOrder])`

**Parameters**

| Parameter | Type | Description | Required |
| --- | --- | --- | --- |
| lookupTable | execution block | Subquery producing the lookup table. | (Required) |
| sourceField | expression | The matching field in the source table (left side). | (Optional) |
| lookupField | expression | The matching field in the lookup table (right side). | (Required) |
| executionOrder | | Defines which side of the join will be executed first. The allowed values are `auto`, `leftFirst`, `rightFirst`. The default value is `auto`. | (Optional) |

**Returns**

The data type of the returned value is `record`.

**Examples**

**Example 1**

```dql
data record(location = "Vienna", bookings = 1337),
     record(location = "London", bookings = 2431)
| fieldsAdd result = lookup([
    data record(city = "Vienna", country = "Austria"),
         record(city = "Barcelona", country = "Spain")
    ],
    sourceField:location,
    lookupField:city)
```

Query result:

| location | bookings | result |
| --- | --- | --- |
| `Vienna` | `1,337` | **city**: `Vienna`**country**: `Austria` |
| `London` | `2,431` | *null* |

**Example 2**

In a case, where more than one match is produced in the lookup table, only the first matching record of the lookup table is returned.

```dql
data record(location = "Barcelona"),
     record(location = "London")
| fieldsAdd result = lookup([
    data record(team = "FC Barcelona", city = "Barcelona"),
         record(team = "Chelsea", city = "London"),
         record(team = "FC Arsenal", city = "London"),
         record(team = "Tottenham Hotspur", city = "London")
    ],
    sourceField:location,
    lookupField:city)
```

Query result:

| location | result |
| --- | --- |
| `Barcelona` | **team**: `FC Barcelona`**city**: `Barcelona` |
| `London` | **team**: `Chelsea`**city**: `London` |

**Limits**

The same [limits](#dql-correlation-and-join-commands) as described for the `join` command apply.

### getNodeName (DQL join function)

(Preview)

Returns the Smartscape node name.

**Syntax**

`getNodeName(expression)`

**Parameters**

| Parameter | Type | Description | Required |
| --- | --- | --- | --- |
| expression | string | The expression to determine the Smartscape node ID. | (Required) |

**Returns**

The data type of the returned value is `string`.

**Examples**

**Example 1**

```dql
fetch bizevents
| fieldsAdd getNodeName(dt.smartscape.host)
```

### getNodeField (DQL join function)

(Preview)

Returns the field value for a Smartscape node.

**Syntax**

`getNodeField(expression, name)`

**Parameters**

| Parameter | Type | Description | Required |
| --- | --- | --- | --- |
| expression | string | The expression to determine the Smartscape node ID. | (Required) |
| name | string | The Smartscape field name to be queried. | (Required) |

**Returns**

The data type of the returned value can be `boolean`, `long`, `double`, `timestamp`, `timeframe`, `duration`, `string`, `ip`, `uid`, `binary`, `array`, or `record`.

**Examples**

**Example 1**

```dql
timeseries avg(dt.host.cpu.idle), by:{ dt.smartscape.host }
| fieldsAdd getNodeField(dt.smartscape.host, "tags")
```

## Hash functions

*Source: https://docs.dynatrace.com/docs/platform/grail/dynatrace-query-language/functions/hash-functions*

Hash related functions.

### hashCrc32 (DQL hash function)

Returns a CRC32 hash for a given string expression.

**Syntax**

`hashCrc32(expression)`

**Parameters**

| Parameter | Type | Description | Required |
| --- | --- | --- | --- |
| expression | string | The string expression that will be hashed. | (Required) |

**Returns**

The data type of the returned value is `string`.

**Examples**

**Example 1**

```dql
data record(s = "DQL is awesome!")
| fieldsAdd hashCrc32(s)
```

Query result:

| s | hashCrc32(s) |
| --- | --- |
| `DQL is awesome!` | `36481747` |

### hashMd5 (DQL hash function)

Computes the MD5 hash for a given string expression.

**Syntax**

`hashMd5(expression)`

**Parameters**

| Parameter | Type | Description | Required |
| --- | --- | --- | --- |
| expression | string | The expression from which the MD5 hash needs to be computed. | (Required) |

**Returns**

The data type of the returned value is `string`.

**Examples**

**Example 1**

```dql
data record(s = "DQL is awesome!")
| fieldsAdd hashMd5(s)
```

Query result:

| s | hashMd5(s) |
| --- | --- |
| `DQL is awesome!` | `7079b75cde92a3cb0a58b6347ad7bf30` |

### hashSha1 (DQL hash function)

Computes the SHA-1 hash for a given string expression.

**Syntax**

`hashSha1(expression)`

**Parameters**

| Parameter | Type | Description | Required |
| --- | --- | --- | --- |
| expression | string | The expression from which the SHA-1 hash needs to be computed. | (Required) |

**Returns**

The data type of the returned value is `string`.

**Examples**

**Example 1**

```dql
data record(s = "DQL is awesome!")
| fieldsAdd hashSha1(s)
```

Query result:

| s | hashSha1(s) |
| --- | --- |
| `DQL is awesome!` | `baed79aa71682fb2027cf134f5c1e21feb3a3aeb` |

### hashSha256 (DQL hash function)

Returns a SHA-256 hash for the given expression.

**Syntax**

`hashSha256(expression)`

**Parameters**

| Parameter | Type | Description | Required |
| --- | --- | --- | --- |
| expression | string | The string expression that will be hashed. | (Required) |

**Returns**

The data type of the returned value is `string`.

**Examples**

**Example 1**

```dql
data record(s = "DQL is awesome!")
| fieldsAdd hashSha256(s)
```

Query result:

| s | hashSha256(s) |
| --- | --- |
| `DQL is awesome!` | `bdb8d55616dbbbfa1769313b9545064a7f595f31ebf6670c92b96bc40a97068a` |

### hashSha512 (DQL hash function)

Returns a SHA-512 hash for the given expression.

**Syntax**

`hashSha512(expression)`

**Parameters**

| Parameter | Type | Description | Required |
| --- | --- | --- | --- |
| expression | string | The string expression that will be hashed. | (Required) |

**Returns**

The data type of the returned value is `string`.

**Examples**

**Example 1**

```dql
data record(s = "DQL is awesome!")
| fieldsAdd hashSha512(s)
```

Query result:

| s | hashSha512(s) |
| --- | --- |
| `DQL is awesome!` | `f31ed375324e4c1baf4882ebf63351c377ebc0654f2ef557939466e0840672441fbb6abeb9fa7511ea35f88e9d1ebe9a60af7d5682657d17343c2aa6793c5e1f` |

### hashXxHash32 (DQL hash function)

Returns a xxHash32 hash for a given string expression.

**Syntax**

`hashXxHash32(expression)`

**Parameters**

| Parameter | Type | Description | Required |
| --- | --- | --- | --- |
| expression | string | The expression that is considered for the hash function. | (Required) |

**Returns**

The data type of the returned value is `string`.

**Examples**

**Example 1**

```dql
data record(s = "DQL is awesome!")
| fieldsAdd hashXxHash32(s)
```

Query result:

| s | hashXxHash32(s) |
| --- | --- |
| `DQL is awesome!` | `1018219528` |

### hashXxHash64 (DQL hash function)

Returns a xxHash64 hash for a given string expression.

**Syntax**

`hashXxHash64(expression)`

**Parameters**

| Parameter | Type | Description | Required |
| --- | --- | --- | --- |
| expression | string | The expression that is considered for the hash function. | (Required) |

**Returns**

The data type of the returned value is `string`.

**Examples**

**Example 1**

```dql
data record(s = "DQL is awesome!")
| fieldsAdd hashXxHash64(s)
```

Query result:

| s | hashXxHash64(s) |
| --- | --- |
| `DQL is awesome!` | `-458681598079680010` |

## Bitwise functions

*Source: https://docs.dynatrace.com/docs/platform/grail/dynatrace-query-language/functions/bitwise-functions*

Bitwise operations performing on long expressions.

### bitwiseAnd (DQL bitwise function)

Calculates the bitwise `and` between two long expressions.

**Syntax**

`bitwiseAnd(long expression, long expression)`

**Parameters**

| Parameter | Type | Description | Required |
| --- | --- | --- | --- |
| firstExpression | long | The first long expression for the binary operation. | (Required) |
| secondExpression | long | The second long expression for the binary operation. | (Required) |

**Returns**

The data type of the returned value is `long`.

**Examples**

**Example 1**

```dql
data record(a = 0, b = 0),
     record(a = 0, b = 1),
     record(a = 1, b = 0),
     record(a = 1, b = 1),
     record(a = 12, b = 10)
| fieldsAdd bitwiseAnd(a, b)
```

Query result:

| a | b | bitwiseAnd(a, b) |
| --- | --- | --- |
| `0` | `0` | `0` |
| `0` | `1` | `0` |
| `1` | `0` | `0` |
| `1` | `1` | `1` |
| `12` | `10` | `8` |

### bitwiseCountOnes (DQL bitwise function)

Counts the bits assigned to one of the long expressions.

**Syntax**

`bitwiseCountOnes(long expression)`

**Parameters**

| Parameter | Type | Description | Required |
| --- | --- | --- | --- |
| expression | long | The long expression whose bits will be inverted. | (Required) |

**Returns**

The data type of the returned value is `long`.

**Examples**

**Example 1**

```dql
data record(a = 0),
     record(a = 1),
     record(a = -1),
     record(a = 9223372036854775807),
     record(a = -9223372036854775807),
     record(a = 12)
| fieldsAdd bitwiseCountOnes(a)
```

Query result:

| a | bitwiseCountOnes(a) |
| --- | --- |
| `0` | `0` |
| `1` | `1` |
| `-1` | `64` |
| `9,223,372,036,854,776,000` | `63` |
| `-9,223,372,036,854,776,000` | `2` |
| `12` | `2` |

### bitwiseNot (DQL bitwise function)

Inverts the bits included in the long expression.

**Syntax**

`bitwiseNot(long expression)`

**Parameters**

| Parameter | Type | Description | Required |
| --- | --- | --- | --- |
| expression | long | The long expression whose bits will be inverted. | (Required) |

**Returns**

The data type of the returned value is `long`.

**Examples**

**Example 1**

```dql
data record(a = 0),
     record(a = 1),
     record(a = -1),
     record(a = 9223372036854775807),
     record(a = -9223372036854775808),
     record(a = 12)
| fieldsAdd bitwiseNot(a)
```

Query result:

| a | bitwiseNot(a) |
| --- | --- |
| `0` | `-1` |
| `1` | `-2` |
| `-1` | `0` |
| `9,223,372,036,854,776,000` | `-9,223,372,036,854,776,000` |
| `-9,223,372,036,854,776,000` | `9,223,372,036,854,776,000` |
| `12` | `-13` |

### bitwiseShiftLeft (DQL bitwise function)

Shifts the long expressions by the number of given bits to the left.

**Syntax**

`bitwiseShiftLeft(long expression, long expression)`

**Parameters**

| Parameter | Type | Description | Required |
| --- | --- | --- | --- |
| expression | long | The long expression that will be bitwise shifted to the left. | (Required) |
| numberOfBits | long | The number of bits by which the expression will be shifted left. | (Required) |

**Returns**

The data type of the returned value is `long`.

**Examples**

**Example 1**

```dql
data record(a = 0, bits = 1),
     record(a = 1, bits = 1),
     record(a = 1, bits = 2),
     record(a = 9223372036854775807, bits = 1),
     record(a = -9223372036854775808, bits = 1)
| fieldsAdd bitwiseShiftLeft(a, bits)
```

Query result:

| a | bits | bitwiseShiftLeft(a, bits) |
| --- | --- | --- |
| `0` | `1` | `0` |
| `1` | `1` | `2` |
| `1` | `2` | `4` |
| `9,223,372,036,854,776,000` | `1` | `-2` |
| `-9,223,372,036,854,776,000` | `1` | `0` |

### bitwiseShiftRight (DQL bitwise function)

Shifts the long expression by number of given bits to the right. It has an optional parameter `ignoreSign`, that defines, if the sign bit should be ignored. If the parameter is false, it can be compared to `>>` in Java, otherwise to `>>>`.

**Syntax**

`bitwiseShiftRight(long expression, long expression, ignoreSign: boolean)`

**Parameters**

| Parameter | Type | Description | Required |
| --- | --- | --- | --- |
| expression | long | The long expression that will be bitwise shifted right. | (Required) |
| numberOfBits | long | The number of bits by which the expression will be shifted right. | (Required) |
| ignoreSign | boolean expression | The boolean expression that indicates if the sign bit should be ignored (treated like any bit) while shifting, If false, the sign bit is preserved and just the other bits are shifted. | (Optional) |

**Returns**

The data type of the returned value is `long`.

**Examples**

**Example 1**

```dql
data record(a = 0, bits = 1),
     record(a = 1, bits = 1),
     record(a = 1, bits = 2),
     record(a = 9223372036854775807, bits = 1),
     record(a = -9223372036854775808, bits = 1),
     record(a = -1, bits = 2)
| fieldsAdd bitwiseShiftRight(a, bits, ignoreSign: false),
            bitwiseShiftRight(a, bits, ignoreSign: true)
```

Query result:

| a | bits | bitwiseShiftRight(a, bits, ignoreSign:FALSE) | bitwiseShiftRight(a, bits, ignoreSign:TRUE) |
| --- | --- | --- | --- |
| `0` | `1` | `0` | `0` |
| `1` | `1` | `0` | `0` |
| `1` | `2` | `0` | `0` |
| `9,223,372,036,854,776,000` | `1` | `4,611,686,018,427,388,000` | `4,611,686,018,427,388,000` |
| `-9,223,372,036,854,776,000` | `1` | `-4,611,686,018,427,388,000` | `4,611,686,018,427,388,000` |
| `-1` | `2` | `-1` | `4,611,686,018,427,388,000` |

### bitwiseOr (DQL bitwise function)

Calculates the bitwise `or` between two long expressions.

**Syntax**

`bitwiseOr(long expression, long expression)`

**Parameters**

| Parameter | Type | Description | Required |
| --- | --- | --- | --- |
| firstExpression | long | The first long expression for the binary operation. | (Required) |
| secondExpression | long | The second long expression for the binary operation. | (Required) |

**Returns**

The data type of the returned value is `long`.

**Examples**

**Example 1**

```dql
data record(a = 0, b = 0),
     record(a = 0, b = 1),
     record(a = 1, b = 0),
     record(a = 1, b = 1),
     record(a = 12, b = 10)
| fieldsAdd bitwiseOr(a, b)
```

Query result:

| a | b | bitwiseOr(a, b) |
| --- | --- | --- |
| `0` | `0` | `0` |
| `0` | `1` | `1` |
| `1` | `0` | `1` |
| `1` | `1` | `1` |
| `12` | `10` | `14` |

### bitwiseXor (DQL bitwise function)

Calculates the bitwise `xor` between two long expressions.

**Syntax**

`bitwiseXor(long expression, long expression)`

**Parameters**

| Parameter | Type | Description | Required |
| --- | --- | --- | --- |
| firstExpression | long | The first long expression for the binary operation. | (Required) |
| secondExpression | long | The second long expression for the binary operation. | (Required) |

**Returns**

The data type of the returned value is `long`.

**Examples**

**Example 1**

```dql
data record(a = 0, b = 0),
     record(a = 0, b = 1),
     record(a = 1, b = 0),
     record(a = 1, b = 1),
     record(a = 12, b = 10)
| fieldsAdd bitwiseXor(a, b)
```

Query result:

| a | b | bitwiseXor(a, b) |
| --- | --- | --- |
| `0` | `0` | `0` |
| `0` | `1` | `1` |
| `1` | `0` | `1` |
| `1` | `1` | `0` |
| `12` | `10` | `6` |

## Network functions

*Source: https://docs.dynatrace.com/docs/platform/grail/dynatrace-query-language/functions/network-functions*

Functions related to IP addresses.

### ip (DQL network function)

You can use this function to create an IP address.

**Syntax**

`ip(expression)`

**Parameters**

| Parameter | Type | Description | Required |
| --- | --- | --- | --- |
| expression | string, ip address | The expression to create a new IP address. | (Required) |

**Returns**

The data type of the returned value is `ip`.

**Examples**

**Example 1**

```dql
data record(value = "127.0.0.1"),
     record(value = "2001:0db8:0000:0000:0000:8a2e:0370:7334"),
     record(value = "2001:db8::8a2e:370:7334"),
     record(value = "::1"),
     record(value = "317.0.0.1") // invalid IPv4
| fieldsAdd ip(value)
```

Query result:

| value | ip(value) |
| --- | --- |
| `127.0.0.1` | `127.0.0.1` |
| `2001:0db8:0000:0000:0000:8a2e:0370:7334` | `2001:0db8::8a2e:0370:7334` |
| `2001:db8::8a2e:370:7334` | `2001:0db8::8a2e:0370:7334` |
| `::1` | `::0001` |
| `317.0.0.1` | *null* |

### ipIn (DQL network function)

This function returns a Boolean which indicates if at least one IP address of the first parameter can be found in the following ones - the same behavior as the in() function.

**Syntax**

`ipIn(needle_expressions, haystack_expressions...)`

**Parameters**

| Parameter | Type | Description | Required |
| --- | --- | --- | --- |
| needle_expressions | string, ip, array of string expressions/IP addresses | Represents the IP addresses that needs to be found in the haystack_expressions. | (Required) |
| haystack_expressions | string, ip, array of string expressions/ip addresses | The variable argument list where the needle_expressions should be found. | (Required) |

**Returns**

The data type of the returned value is `boolean`.

**Examples**

**Example 1**

```dql
data record(a = "127.0.0.1", b = "127.0.0.1"),
     record(a = "127.0.0.1", b = "127.0.0.1/8"),
     record(a = "127.0.0.1/8", b = "127.0.0.1"),
     record(a = "127.0.0.1/8", b = "127.0.0.1/16"),
     record(a = array("127.0.0.1", "10.0.0.1"), b = "127.0.0.1"),
     record(a = array("127.0.0.1", "10.0.0.1"), b = array("127.0.0.1/8", "10.0.0.2"))
| fieldsAdd ipIn(a, b)
```

Query result:

| a | b | ipIn(a, b) |
| --- | --- | --- |
| `127.0.0.1` | `127.0.0.1` | `true` |
| `127.0.0.1` | `127.0.0.1/8` | `true` |
| `127.0.0.1/8` | `127.0.0.1` | `false` |
| `127.0.0.1/8` | `127.0.0.1/16` | `false` |
| `[127.0.0.1, 10.0.0.1]` | `127.0.0.1` | `true` |
| `[127.0.0.1, 10.0.0.1]` | `[127.0.0.1/8, 10.0.0.2]` | `true` |

**Example 2**

```dql
data record(a = ip("127.0.0.1"), b = ip("127.0.0.1")),
     record(a = array(ip("127.0.0.1"), ip("10.0.0.1")), b = ip("127.0.0.1")),
     record(a = array(ip("127.0.0.1"), ip("10.0.0.1")), b = array(ip("127.0.0.1"), ip("10.0.0.2")))
| fieldsAdd ipIn(a, b)
```

Query result:

| a | b | ipIn(a, b) |
| --- | --- | --- |
| `127.0.0.1` | `127.0.0.1` | `true` |
| `[127.0.0.1, 10.0.0.1]` | `127.0.0.1` | `true` |
| `[127.0.0.1, 10.0.0.1]` | `[127.0.0.1, 10.0.0.2]` | `true` |

**Example 3**

```dql
data record(a = ip("127.0.0.1"), b = "127.0.0.1/8"),
     record(a = array("127.0.0.1", ip("10.0.0.1")), b = "127.0.0.1"),
     record(a = array("127.0.0.1", ip("10.0.0.1")), b = array("127.0.0.1/8", ip("10.0.0.2")))
| fieldsAdd ipIn(a, b)
```

Query result:

| a | b | ipIn(a, b) |
| --- | --- | --- |
| `127.0.0.1` | `127.0.0.1/8` | `true` |
| `[127.0.0.1, 10.0.0.1]` | `127.0.0.1` | `true` |
| `[127.0.0.1, 10.0.0.1]` | `[127.0.0.1/8, 10.0.0.2]` | `true` |

### ipIsLinkLocal (DQL network function)

Checks if an IP address is a link-local IP address.

**Syntax**

`ipIsLinkLocal(expression)`

**Parameters**

| Parameter | Type | Description | Required |
| --- | --- | --- | --- |
| expression | string, ip address | The expression to check if it is a particular type of IP address. | (Required) |

**Returns**

The data type of the returned value is `boolean`.

**Examples**

**Example 1**

```dql
data record(a = "169.254.0.0"),
     record(a = "169.254.255.255"),
     record(a = "169.255.0.0")
| fieldsAdd ipIsLinkLocal(a)
```

Query result:

| a | ipIsLinkLocal(a) |
| --- | --- |
| `169.254.0.0` | `true` |
| `169.254.255.255` | `true` |
| `169.255.0.0` | `false` |

### ipIsLoopback (DQL network function)

Checks if an IP address is a loopback IP address.

**Syntax**

`ipIsLoopback(expression)`

**Parameters**

| Parameter | Type | Description | Required |
| --- | --- | --- | --- |
| expression | string, ip address | The expression to check if it is a particular type of IP address. | (Required) |

**Returns**

The data type of the returned value is `boolean`.

**Examples**

**Example 1**

```dql
data record(a = "127.0.0.1"),
     record(a = "10.0.0.1"),
     record(a = "::1")
| fieldsAdd ipIsLoopback(a)
```

Query result:

| a | ipIsLoopback(a) |
| --- | --- |
| `127.0.0.1` | `true` |
| `10.0.0.1` | `false` |
| `::1` | `true` |

### ipIsPrivate (DQL network function)

Checks if an IP address is a private IP address.

**Syntax**

`ipIsPrivate(expression)`

**Parameters**

| Parameter | Type | Description | Required |
| --- | --- | --- | --- |
| expression | string, ip address | The expression to check if it is a particular type of IP address. | (Required) |

**Returns**

The data type of the returned value is `boolean`.

**Examples**

**Example 1**

```dql
data record(a = "127.0.0.1"),
     record(a = "10.0.0.1"),
     record(a = "::1"),
     record(a = "172.16.1.1"),
     record(a = "1.2.3.4")
| fieldsAdd ipIsPrivate(a)
```

Query result:

| a | ipIsPrivate(a) |
| --- | --- |
| `127.0.0.1` | `false` |
| `10.0.0.1` | `true` |
| `::1` | `false` |
| `172.16.1.1` | `true` |
| `1.2.3.4` | `false` |

### ipIsPublic (DQL network function)

Checks if an IP address is a public IP address.

**Syntax**

`ipIsPublic(expression)`

**Parameters**

| Parameter | Type | Description | Required |
| --- | --- | --- | --- |
| expression | string, ip address | The expression to check if it is a particular type of IP address. | (Required) |

**Returns**

The data type of the returned value is `boolean`.

**Examples**

**Example 1**

```dql
data record(a = "1.2.3.4"),
     record(a = "2001:0db8:0000:0000:0000:8a2e:0370:7334"),
     record(a = "10.0.0.1"),
     record(a = "::1")
| fieldsAdd ipIsPublic(a)
```

Query result:

| a | ipIsPublic(a) |
| --- | --- |
| `1.2.3.4` | `true` |
| `2001:0db8:0000:0000:0000:8a2e:0370:7334` | `true` |
| `10.0.0.1` | `false` |
| `::1` | `false` |

### ipMask (DQL network function)

Masks an IP address with given bits (optional parameter for IPv6 addresses).

**Syntax**

`ipMask(expression, maskBits [, ipv6MaskBits])`

**Parameters**

| Parameter | Type | Description | Required |
| --- | --- | --- | --- |
| expression | string, ip address | The expression to check if it is a particular type of IP address. | (Required) |

**Returns**

The data type of the returned value is `ip`.

**Examples**

**Example 1**

```dql
data record(a = "127.1.2.3"),
     record(a = "2001:0db8:0000:0000:0000:8a2e:0370:7334")
| fieldsAdd ipMask(a, 8),
            ipMask(a, 16, ipv6MaskBits: 32)
```

Query result:

| a | ipMask(a, 8) | ipMask(a, 16, ipv6MaskBits:32) |
| --- | --- | --- |
| `127.1.2.3` | `127.0.0.0` | `127.1.0.0` |
| `2001:0db8:0000:0000:0000:8a2e:0370:7334` | `2000::0000` | `2001:0db8::0000` |

### isIp (DQL network function)

Checks if an expression is an IPv4/v6 address.

**Syntax**

`isIp(expression)`

**Parameters**

| Parameter | Type | Description | Required |
| --- | --- | --- | --- |
| expression | string, ip address | The expression to check if it contains/produces an IPv4/v6 address. | (Required) |

**Returns**

The data type of the returned value is `boolean`.

**Examples**

**Example 1**

```dql
data record(a = "127.0.0.1"),
     record(a = "127.0.0."),
     record(a = toIp("127.0.0.1")),
     record(a = "2001:0db8:0000:0000:0000:8a2e:0370:7334"),
     record(a = toIp("2001:0db8:0000:0000:0000:8a2e:0370:7334")),
     record(a = "2001:0db8:0000:0000:0000:8a2e:0370:")
| fieldsAdd isIp(a)
```

Query result:

| a | isIp(a) |
| --- | --- |
| `127.0.0.1` | `true` |
| `127.0.0.` | `false` |
| `127.0.0.1` | `true` |
| `2001:0db8:0000:0000:0000:8a2e:0370:7334` | `true` |
| `2001:0db8::8a2e:0370:7334` | `true` |
| `2001:0db8:0000:0000:0000:8a2e:0370:` | `false` |

### isIpV4 (DQL network function)

Checks if an expression is an IPv4 address.

**Syntax**

`isIpV4(expression)`

**Parameters**

| Parameter | Type | Description | Required |
| --- | --- | --- | --- |
| expression | string, ip address | The expression to check if it contains/produces an IPv4 address. | (Required) |

**Returns**

The data type of the returned value is `boolean`.

**Examples**

**Example 1**

```dql
data record(a = "127.0.0.1"),
     record(a = "127.0.0."),
     record(a = toIp("127.0.0.1")),
     record(a = "2001:0db8:0000:0000:0000:8a2e:0370:7334"),
     record(a = toIp("2001:0db8:0000:0000:0000:8a2e:0370:7334")),
     record(a = "2001:0db8:0000:0000:0000:8a2e:0370:")
| fieldsAdd isIpV4(a)
```

Query result:

| a | isIpV4(a) |
| --- | --- |
| `127.0.0.1` | `true` |
| `127.0.0.` | `false` |
| `127.0.0.1` | `true` |
| `2001:0db8:0000:0000:0000:8a2e:0370:7334` | `false` |
| `2001:0db8::8a2e:0370:7334` | `false` |
| `2001:0db8:0000:0000:0000:8a2e:0370:` | `false` |

### isIpV6 (DQL network function)

Checks if an expression is an IPv6 address.

**Syntax**

`isIpV6(expression)`

**Parameters**

| Parameter | Type | Description | Required |
| --- | --- | --- | --- |
| expression | string, ip address | The expression to check if it contains/produces an IPv6 address. | (Required) |

**Returns**

The data type of the returned value is `boolean`.

**Examples**

**Example 1**

```dql
data record(a = "127.0.0.1"),
     record(a = "127.0.0."),
     record(a = toIp("127.0.0.1")),
     record(a = "2001:0db8:0000:0000:0000:8a2e:0370:7334"),
     record(a = toIp("2001:0db8:0000:0000:0000:8a2e:0370:7334")),
     record(a = "2001:0db8:0000:0000:0000:8a2e:0370:")
| fieldsAdd isIpV6(a)
```

Query result:

| a | isIpV6(a) |
| --- | --- |
| `127.0.0.1` | `false` |
| `127.0.0.` | `false` |
| `127.0.0.1` | `false` |
| `2001:0db8:0000:0000:0000:8a2e:0370:7334` | `true` |
| `2001:0db8::8a2e:0370:7334` | `true` |
| `2001:0db8:0000:0000:0000:8a2e:0370:` | `false` |

### IP address mathematical operations (DQL network function)

- IP address + numeric
- IP address + IP address
- IP address - numeric
- IP address - IP address

**Examples**

**Example 1**

```dql
data record(a = toIp("127.0.0.10"), b = toIp("10.0.0.1"))
| fieldsAdd a + b, a - b, a + 1, a - 1
```

Query result:

| a | b | a + b | a - b | a + 1 | a - 1 |
| --- | --- | --- | --- | --- | --- |
| `127.0.0.10` | `10.0.0.1` | `137.0.0.11` | `117.0.0.9` | `127.0.0.11` | `127.0.0.9` |

## Vector distance functions

*Source: https://docs.dynatrace.com/docs/platform/grail/dynatrace-query-language/functions/vector-distance-functions*

### vectorL1Distance (DQL vector distance function)

Calculates the taxicab distance between numeric array expressions. It can be used to query embedding vectors that are most similar (for example, have the lowest distance) to a given vector.

**Syntax**

`vectorL1Distance(firstExpression, secondExpression)`

**Parameters**

| Parameter | Type | Description | Required |
| --- | --- | --- | --- |
| firstExpression | array | The first vector between which the distance should be computed | (Required) |
| secondExpression | array | The second vector between which the distance should be computed | (Required) |

**Returns**

The data type of the returned value is `double`. Returns `null` for arrays of different lengths and arrays of other types.

**Examples**

**Example 1**

```dql
data record(a = array(1, 1, 1), b = array(1, 2, 3)),
     record(a = array(1.0, 1.0, 1.0), b = array(1.0, 2.0, 3.0)),
     record(a = array(1, 2), b = array(1, 2)),
     record(a = array(1, 2), b = array(1, 2, 3)),
     record(a = array(1, 2), b = array(1, "foo"))
| fields a, b, vectorL1Distance(a, b)
```

Query result:

| a | b | vectorL1Distance(a, b) |
| --- | --- | --- |
| `[1, 1, 1]` | `[1, 2, 3]` | `3.00` |
| `[1.00, 1.00, 1.00]` | `[1.00, 2.00, 3.00]` | `3.00` |
| `[1, 2]` | `[1, 2]` | `0.00` |
| `[1, 2]` | `[1, 2, 3]` | *null* |
| `[1, 2]` | `[1, foo]` | *null* |

### vectorL2Distance (DQL vector distance function)

Calculates the Euclidean distance between numeric array expressions. It can be used to query embedding vectors that are most similar (for example, have the lowest distance) to a given vector.

**Syntax**

`vectorL2Distance(firstExpression, secondExpression)`

**Parameters**

| Parameter | Type | Description | Required |
| --- | --- | --- | --- |
| firstExpression | array | The first vector between which the distance should be computed | (Required) |
| secondExpression | array | The second vector between which the distance should be computed | (Required) |

**Returns**

The data type of the returned value is `double`. Returns `null` for arrays of different lengths and arrays of other types.

**Examples**

**Example 1**

```dql
data record(a = array(1, 1, 1), b = array(1, 2, 3)),
     record(a = array(1.0, 1.0, 1.0), b = array(1.0, 2.0, 3.0)),
     record(a = array(1, 2), b = array(1, 2)),
     record(a = array(1, 2), b = array(1, 2, 3)),
     record(a = array(1, 2), b = array(1, "foo"))
| fields a, b, vectorL2Distance(a, b)
```

Query result:

| a | b | vectorL2Distance(a, b) |
| --- | --- | --- |
| `[1, 1, 1]` | `[1, 2, 3]` | `2.24` |
| `[1.00, 1.00, 1.00]` | `[1.00, 2.00, 3.00]` | `2.24` |
| `[1, 2]` | `[1, 2]` | `0.00` |
| `[1, 2]` | `[1, 2, 3]` | *null* |
| `[1, 2]` | `[1, foo]` | *null* |

### vectorCosineDistance (DQL vector distance function)

Calculates the cosine distance between numeric array expressions. It can be used to query embedding vectors that are most similar (for example, have the lowest distance) to a given vector.

**Syntax**

`vectorCosineDistance(firstExpression, secondExpression)`

**Parameters**

| Parameter | Type | Description | Required |
| --- | --- | --- | --- |
| firstExpression | array | The first vector between which the distance should be computed | (Required) |
| secondExpression | array | The second vector between which the distance should be computed | (Required) |

**Returns**

The data type of the returned value is `double`. Returns `null` for arrays of different lengths and arrays of other types.

**Examples**

**Example 1**

```dql
data record(a = array(1, 1, 1), b = array(1, 2, 3)),
     record(a = array(1.0, 1.0, 1.0), b = array(1.0, 2.0, 3.0)),
     record(a = array(1, 2), b = array(1, 2)),
     record(a = array(1, 2), b = array(1, 2, 3)),
     record(a = array(1, 2), b = array(1, "foo"))
| fields a, b, vectorCosineDistance(a, b)
```

Query result:

| a | b | vectorCosineDistance(a, b) |
| --- | --- | --- |
| `[1, 1, 1]` | `[1, 2, 3]` | `0.07` |
| `[1.00, 1.00, 1.00]` | `[1.00, 2.00, 3.00]` | `0.07` |
| `[1, 2]` | `[1, 2]` | `0.00` |
| `[1, 2]` | `[1, 2, 3]` | *null* |
| `[1, 2]` | `[1, foo]` | *null* |

### vectorInnerProductDistance (DQL vector distance function)

Calculates the negative dot product between numeric array expressions. It can be used to query embedding vectors that are most similar to a given vector.

**Syntax**

`vectorInnerProductDistance(firstExpression, secondExpression)`

**Parameters**

| Parameter | Type | Description | Required |
| --- | --- | --- | --- |
| firstExpression | array | The first vector between which the distance should be computed | (Required) |
| secondExpression | array | The second vector between which the distance should be computed | (Required) |

**Returns**

The data type of the returned value is `double`. Returns `null` for arrays of different lengths and arrays of other types.

**Examples**

**Example 1**

```dql
data record(a = array(1, 1, 1), b = array(1, 2, 3)),
     record(a = array(1.0, 1.0, 1.0), b = array(1.0, 2.0, 3.0)),
     record(a = array(1, 2), b = array(1, 2)),
     record(a = array(1, 2), b = array(1, 2, 3)),
     record(a = array(1, 2), b = array(1, "foo"))
| fields a, b, vectorInnerProductDistance(a, b)
```

Query result:

| a | b | vectorInnerProductDistance(a, b) |
| --- | --- | --- |
| `[1, 1, 1]` | `[1, 2, 3]` | `-6.00` |
| `[1.00, 1.00, 1.00]` | `[1.00, 2.00, 3.00]` | `-6.00` |
| `[1, 2]` | `[1, 2]` | `-5.00` |
| `[1, 2]` | `[1, 2, 3]` | *null* |
| `[1, 2]` | `[1, foo]` | *null* |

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
> You can define lookup tables in [Investigations **Investigations**](https://docs.dynatrace.com/docs/secure/investigations), which currently provides the only user interface for creating and managing lookup tables without using the API. For instructions, see [Create and use lookup tables](#lookup-dql-correlation-and-join-command).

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

If you want to search for specific files, you can add the [search](#search) or [filter](#filter-dql-filter-and-search-command) commands to the above example. The autocomplete suggestions within the DQL Code Editor will also help you find your files.

Use the [load](#load-dql-data-source-command) command if you want to inspect the contents of a file:

```dql
load "/lookups/http_status_codes"
```

### Enrich your data

You can use the [load](#load-dql-data-source-command) command to retrieve the tabular data from your lookup files in DQL and combine it with commands such as [lookup](#lookup-dql-correlation-and-join-command) or [join](#join-dql-correlation-and-join-command) to add additional context to your observability data:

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

Log Management and Analytics powered by Grail enables you to pinpoint and retrieve any log data with the help of [Dynatrace Query Language](https://docs.dynatrace.com/docs/platform/grail/dynatrace-query-language). After reviewing the [fundamentals of DQL queries](#how-to-use-dql-queries), use the examples on this page to start getting answers from your log data.

To run DQL queries with logs on Grail, go to Logs and Events **Logs & Events Classic** > **Advanced mode**.

- [Example 1](#logs) - Get the distribution of HTTP status codes and counts per error type.
- [Example 2](#logs) - Define an average cart size based on logs.
- [Example 3](#logs) - Track user changes with audit logs.
- [Example 4](#logs) - Create a log metric.
- [Example 5](#logs) - Create a log alert.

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

Metrics on Grail enable you to pinpoint and retrieve any metric data with the help of [Dynatrace Query Language](https://docs.dynatrace.com/docs/platform/grail/dynatrace-query-language). After reviewing the [fundamentals of DQL queries](#metrics-dql-metric-command) and the [timeseries command](#dql-metric-commands), use the examples on this page to start getting answers from your metrics.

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

In this example, you'll learn how to use a [`getNodeField` function](#getnodefield-dql-join-function) to analyze host CPU usage by host size.

OneAgent collects local context from its host: information such as how many CPUs are installed and how much memory it has. You can add this information to your query with the `getNodeField` function.

Host-level information can sometimes be too fine-grained and difficult to interpret. In these situations, a well-chosen smartscape attribute can help you explore and analyze how individual hosts contribute to broader trends.

```dql
timeseries usage = avg(dt.host.cpu.usage, scalar: true), by:{dt.smartscape.host}
| fieldsAdd cores = getNodeField(dt.smartscape.host, "cores")
| summarize by:{cores}, avg(usage), count_hosts = count()
```

#### Example 8: Query multiple CPU usage metrics with a single query

In this example, you'll learn how to use the [`append` command](#append-dql-correlation-and-join-command) to return multiple CPU metrics with a single query.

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

You can use the timeseries command with the [`nonempty` parameter](#dql-metric-commands) to calculate host availability. This parameter ensures that you get a result even when no data match the filter–such as when no hosts are up. This provides a more accurate representation of host availability.

```dql
timeseries availability = sum(dt.host.availability, default:0),
    nonempty:true,
    filter:{availability.state == "up"}
```

#### Example 11: Readiness probe

In this example you'll query [log metrics](https://docs.dynatrace.com/docs/analyze-explore-automate/logs/lma-log-processing/lma-log-metrics) to count successful and failed readiness probes by host.

You can use the [`union` parameter](#dql-metric-commands) to capture all hosts, including those with no failures or no successes.

```dql
timeseries
    failure_count = sum(log.readiness_probe.failure_count, default: 0),
    success_count = sum(log.readiness_probe.success_count, default: 0),
    by:{dt.smartscape.host},
    union: true
```

The `union:true` argument captures all hosts, even if they had no failures or no successes.

#### Example 12: Failure rate

In this example, you will query the per-second failure rate for a specific endpoint ("/api/accounts"). By using the [`rate` parameter](#dql-metric-commands), you can normalize the timeseries data to a specific duration.

Monitoring request failure rates is crucial for understanding application performance, identifying bottlenecks, and ensuring optimal user experience.

Dynatrace shows the per-minute request count by default, as Dynatrace service metrics collect one-minute granularity request data.

```dql
timeseries sum(dt.service.request.failure_count, rate:1s),
    filter:{startsWith(endpoint.name, "/api/accounts")}
```

#### Example 13: Capacity planning

In this example, you will query current host-disk availability and use the [`shift`](#dql-metric-commands) parameter to compare it to usage 7 days ago.

Monitoring host-disk availability helps with capacity planning. If today's disk space usage is consistently higher than 7 days ago, it may signal the need for additional storage resources. Conversely, a decrease in usage might allow for resource optimization.

```dql
timeseries avail = avg(dt.host.disk.avail), by:{dt.smartscape.host}, from:-24h
| append [
    timeseries avail.yesterday = avg(dt.host.disk.avail), by:{dt.smartscape.host}, shift:-168h
  ]
| filter startsWith(getNodeName(dt.smartscape.host), "prod-")
```

#### Example 14: Verify host availability and redundance

In this example you'll use the [`count` aggregation](#dql-metric-commands) to track the number of hosts monitored in each AZ of AWS region us-east-1.

Applications frequently deploy hosts across multiple availability zones (AZs) to ensure high availability. Counting hosts in each AZ helps verify that the distribution is balanced and, should one AZ experience network disruptions or other issues, the workload can fail over to another AZ.

```dql
timeseries num_hosts = count(dt.host.cpu.usage),
    by:{aws.availability_zone},
    filter:{startsWith(aws.availability_zone, "us-east-1")}
```

#### Example 15: Performance optimization

In this example you'll use the [`percentile` aggregation](#dql-metric-commands) to track the 90th percentile response time of the contrived /api/accounts endpoint.

Tracking the service response time [percentiles﻿](https://www.dynatrace.com/news/blog/why-averages-suck-and-percentiles-are-great/) helps identify bottlenecks and areas for improvement. If a specific transaction consistently exceeds this threshold, you can decide if it warrants investigation and additional optimization.

```dql
timeseries p90 = percentile(dt.service.request.response_time, 90),
    filter:{startsWith(endpoint.name, "/api/accounts")}
```

#### Example 16: Right-sizing deployments

In this example you'll use the [`if` function](#if-dql-conditional-function) to label underused host-disk pairs.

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

Many [`summarize` command functions](#summarize-dql-aggregation-command) accept iterative expressions like `cpu_usage[]` to preserve the timeseries.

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

- [Problem example 1](#davis-problems-and-events)

Count the total number of problems in the last 24 hours.

- [Problem example 2](#davis-problems-and-events)

Count the current number of active problems.

- [Problem example 3](#davis-problems-and-events)

Chart the number of problems in the last 7 days to identify a trend within your environment stability.

- [Problem example 4](#davis-problems-and-events)

Identify the top 10 problem-affected entities within your environment.

- [Problem example 5](#davis-problems-and-events)

Join entity attributes with detected problems and apply a name filter.

- [Problem example 6](#davis-problems-and-events)

Load the last state of a given problem.

- [Problem example 7](#davis-problems-and-events)

Load all active problems and exclude all those that are marked as duplicates.

- [Problem example 8](#davis-problems-and-events)

Calculate the mean time to resolve for problems over time.

- [Problem example 9](#davis-problems-and-events)

Show a chart of the concurrently open problems over time.
Davis events represent raw events that originate from various custom alerts within Dynatrace or within the OneAgent. Examples here are OneAgent-detected CPU saturation events or high garbage collection time events.

- [Davis event example 1](#davis-problems-and-events)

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

You can create interval-based metrics. This example queries the total trading dollar volume in the last 24 hours in intervals of five minutes. This example uses the DQL [makeTimeseries command](#maketimeseries-dql-aggregation-command) to build a time series from a measure (the sum of dollar volume), which you can then use to leverage the power of charting in Notebooks or Dashboards.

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

The [`filter` command](#filter-dql-filter-and-search-command) provides the business event records based on the defined [event provider](https://docs.dynatrace.com/docs/observe/business-observability/bo-events-capturing/bo-events-capturing-oneagent#definition).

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

The [`summarize` command](#summarize-dql-aggregation-command) groups by account:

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

The [`fields` command](#fields-dql-selection-and-modification-command) restricts the output to the account ID and the time elapsed between the first deposit and the first withdrawal.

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

The examples below illustrate how to slice and dice [security data](#security-data) and build powerful and flexible security reports with [Dynatrace Query Language (DQL)](https://docs.dynatrace.com/docs/platform/grail/dynatrace-query-language).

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

# Part 7 - Field reference (Semantic Dictionary)

Field names are what makes a generated query actually run. Grail fields are either global (stable meaning everywhere) or defined by a data model.

## About the Semantic Dictionary

*Source: https://docs.dynatrace.com/docs/platform/semantic-dictionary*

The Semantic Dictionary defines standardized field names that are used across all types of monitoring data, such as logs, events, spans, metrics, and entities, as well as the different domain-specific data models that use these field names. This is a prerequisite for stable and robust applications and automations.

In Grail, data is organized into records, each comprising a list of fields. Fields in Grail are categorized into two main types: global and domain-specific.

Global fields maintain consistent semantics across the entire Grail product, offering standardized data references. The [Global field reference](#global-field-reference-core-namespaces) contains this list.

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

When adding a name to an entity ID via the Grail function [entityName](#entityname-dql-general-function), by default, the name of the respective entity will be represented as `dt.entity.{type of entity}.name`. Similarly, further entity attributes can be added via the Grail function [entityAttr](#entityattr-dql-general-function), resulting in additional field(s) following the naming convention `dt.entity.{type of entity}.{name of attribute}`.

Fields enriched with signal data containing entity IDs that refer to classic entities are deprecated and will be removed in the future; use [Smartscape IDs](#smartscape-id) instead.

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
| `dt.security_context` | string | (resource) (stable) The security context is used in access permissions to limit the visibility. Learn more about the [Dynatrace permission model](#what-is-dynatrace-grail)Tags: `permission` | |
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

In addition to the query examples below, you can find more query examples in [DQL Smartscape commands](#dql-smartscape-commands).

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
