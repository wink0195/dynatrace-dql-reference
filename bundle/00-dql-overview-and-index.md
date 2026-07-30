# 00-dql-overview-and-index.md

**Scope of this file:** Start here: what DQL is, a one-page cheat sheet, and the index of every command and function.

One of six files forming the Dynatrace DQL reference, assembled 2026-07-24 from docs.dynatrace.com. The others are:

- `01-dql-language-fundamentals.md` - Grail storage model, query syntax, data types and operators.
- `02-dql-commands-reference.md` - All 31 DQL commands (the pipeline stages: fetch, filter, summarize, join and the rest) with syntax, parameters and examples.
- `03-dql-functions-reference.md` - All 217 DQL functions (string, time, math, aggregation, casting and the rest) with syntax, parameters and examples.
- `04-dql-cookbook-and-best-practices.md` - Query performance practice, lookup data, worked example queries for logs, metrics, Davis problems, business events and security data, migration from SQL and Splunk, and the list of common mistakes.
- `05-dql-field-reference.md` - Semantic Dictionary: the field names and types you can reference in a query, by namespace and by data model.

---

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
| `data` | Generates sample data during query runtime. |
| `describe` | Describes the on-read schema extraction definition for a given data object. |
| `fetch` | Loads data from the specified resource. |
| `fieldsSnapshot` | Returns a snapshot of the fields present in records of the specified data object. |
| `load` | Loads data from the specified resource. It's used with `lookup data`. |

**Metric commands**

| Name | Description |
| --- | --- |
| `timeseries` | Combines loading, filtering and aggregating metrics data into a time series output. |
| `metrics` | Retrieves metric series. |

**Filter and search commands**

| Name | Description |
| --- | --- |
| `dedup` | Removes duplicates from a list of records. |
| `filter` | Reduces the number of records in a list by keeping only those records that match the specified condition. |
| `filterOut` | Removes records that match a specific condition. |
| `search` | Searches for records that match the specified search condition. |

**Selection and modification commands**

| Name | Description |
| --- | --- |
| `fields` | Keeps only specified fields. |
| `fieldsAdd` | Evaluates an expression and appends or replaces a field. |
| `fieldsKeep` | Keeps selected fields. |
| `fieldsRemove` | Removes fields from the result. |
| `fieldsRename` | Renames a field. |

**Extraction and parsing commands**

| Name | Description |
| --- | --- |
| `parse` | Parses a record field and puts the result into one or more fields as specified in the pattern. |

**Ordering commands**

| Name | Description |
| --- | --- |
| `limit` | Limits the number of returned records. |
| `sort` | Sorts the records. |

**Structuring commands**

| Name | Description |
| --- | --- |
| `expand` | Expands an array into separate records. |
| `fieldsFlatten` | Extracts/flattens fields from a nested record. |

**Aggregation commands**

| Name | Description |
| --- | --- |
| `fieldsSummary` | Calculates the cardinality of field values that the specified fields have. |
| `makeTimeseries` | Creates timeseries from the data in the stream. |
| `summarize` | Groups together records that have the same values for a given field and aggregates them. |

**Correlation and join commands**

| Name | Description |
| --- | --- |
| `append` | Appends a given list of records by the records returned by a sub-query. |
| `join` | Joins all records from the source and the sub-query as long as they fulfill the join condition. |
| `joinNested` | Adds matching results from the sub-query as an array of nested records. |
| `lookup` | Adds fields from a subquery to the source table by finding a match between a field in the source table and the lookup table. |

**Smartscape commands**

| Name | Description |
| --- | --- |
| `smartscapeNodes` | Loads Smartscape nodes using a type pattern (use `*` for all types). |
| `smartscapeEdges` | Loads Smartscape edges using an edge type pattern (use `*` for all types). |
| `traverse` | Traverses source nodes to target nodes in the specified direction, following edge types defined by edgeTypes. |

## Function index

All 217 DQL functions. Full syntax and examples are in the functions reference.

**Aggregation functions**

| Name | Description |
| --- | --- |
| `avg` | Calculates the average value of a field for a list of records. |
| `collectArray` | Collects the values of the provided field into an array. |
| `collectDistinct` | Collects distinct values of the provided field into an array. |
| `correlation` | Calculates the Pearson correlation of two numeric fields for a list of records. |
| `count` | Counts the total number of records. |
| `countDistinct` | Calculates the cardinality of unique values of a field for a list of records. |
| `countDistinctApprox` | Calculates the cardinality of unique values of a field for a list of records based on a stochastic estimation. |
| `countDistinctExact` | Calculates the cardinality of unique values for the provided expression up to a maximum of 1M distinct values. |
| `countIf` | Counts the number of records that match the condition. |
| `max` | Calculates the maximum value of a field for a list of records. |
| `median` | Calculates the median of an expression. |
| `min` | Calculates the minimum value of a field for a list of records. |
| `percentile` | Calculates a given percentile of an expression. |
| `percentiles` | Calculates the given percentiles of an expression. |
| `percentileFromSamples` | Calculates a given percentile of an array expression. |
| `percentRank` | Calculates the percentile rank for a given value. |
| `stddev` | Calculates the standard deviation of a field for a list of records. |
| `sum` | Calculates the sum of a field for a list of records. |
| `takeAny` | Returns any non-null value of a field for a list of records. |
| `takeFirst` | Returns the first value of a field for a list of records. |
| `takeLast` | Returns the last value of a field for a list of records. |
| `takeMax` | Returns the maximum value of a field for a list of records. |
| `takeMin` | Returns the minimum value of a field for a list of records. |
| `variance` | Calculates the variance of a field for a list of records. |

**String functions**

| Name | Description |
| --- | --- |
| `concat` | Concatenates the expressions into a single string. |
| `contains` | Searches the string expression for a substring. |
| `decodeUrl` | Returns a URL-decoded string. |
| `encodeUrl` | Encodes a URL string. |
| `endsWith` | Checks if a string expression ends with a suffix. |
| `escape` | Returns an escaped string. |
| `getCharacter` | Returns the character at a given position from a string expression. |
| `indexOf` | Returns the index of the first occurrence of a substring in a string expression. |
| `jsonField` | Parses a JSON string and extracts one value selected by its name. |
| `jsonPath` | Parses a JSON string and extracts one value selected by a JSONPath expression. |
| `lastIndexOf` | Returns the index of the last occurrence of a substring in a string expression. |
| `levenshteinDistance` | Computes the Levenshtein distance between two input strings. |
| `like` | Tests if a string expression matches a pattern. |
| `lower` | Converts a string to lowercase. |
| `matchesPattern` | Tests if a string expression matches the DPL pattern. |
| `matchesPhrase` | Matches a phrase against the input string expression using token matchers. |
| `matchesValue` | Searches records for a specific value in a given attribute. Returns true or false. |
| `parse` | Extracts a single value from a string as specified in the pattern or a record if there are multiple named matchers. |
| `parseAll` | Extracts several values from a string as specified in the pattern. |
| `punctuation` | Extracts punctuation characters out of an input string. |
| `replacePattern` | Replaces each substring of a string that matches the DPL pattern with the given string. |
| `replaceString` | Replaces each substring of a string with a given string |
| `splitByPattern` | Splits a string into an array at each occurrence of the DPL pattern. |
| `splitString` | Splits a string according to the parameters set. |
| `startsWith` | Checks if a string expression starts with a prefix. Returns true if does, false otherwise. |
| `stringLength` | Returns the length of a string expression. |
| `substring` | Gets a code unit range using a start index (inclusive) and an end index (exclusive). |
| `trim` | Removes leading and trailing whitespaces. |
| `unescape` | Returns an unescaped string. |
| `unescapeHtml` | Unescapes HTML in a string by replacing ASCII characters with HTML syntax. |
| `upper` | Converts a string to uppercase. |

**Conversion and casting functions**

| Name | Description |
| --- | --- |
| `asArray` | Returns array value if the value is array, otherwise, returns null. |
| `asBinary` | Returns binary value (byte array) if the value is binary, otherwise, returns null. |
| `asBoolean` | Returns boolean value if the value is boolean, otherwise, returns null. |
| `asDouble` | Returns double value if the value is double, otherwise, returns null. |
| `asDuration` | Returns duration value if the value is duration, otherwise, returns null. |
| `asIp` | You can use this function to cast to an IP address. |
| `asLong` | Returns long value if the value is long, otherwise, null. |
| `asNumber` | Returns same value if the value is integer, long, double, otherwise. returns null. |
| `asRecord` | Returns record value if the value is record, otherwise, returns null. |
| `asString` | Returns string value if the value is string, otherwise, returns null. |
| `asTimeframe` | Returns timeframe value if the value is timeframe, otherwise. returns null. |
| `asTimestamp` | Returns timestamp value if the value is timestamp, otherwise, returns null. |
| `asUid` | Returns a uid value if the value is a uid, otherwise, returns null. |
| `decode` | The decode functions allow decoding an encoded string representation into a plain string or binary data. |
| `encode` | The encode functions allow encoding binary data and plain strings into an encoded string representation. |
| `getHighBits` | Extracts the most significant bits of a uid value or IP address. |
| `getLowBits` | Extracts the least significant bits of a uid value or IP address. |
| `hexStringToNumber` | Converts a hexadecimal string to a number. |
| `isUid128` | Tests if a uid value is of subtype uid128. |
| `isUid64` | Tests if a uid value is of subtype uid64. |
| `isUuid` | Tests if a uid value is of subtype uuid. |
| `numberToHexString` | Converts a number to a hexadecimal string. |
| `toArray` | Returns the value if it is an array. |
| `toBoolean` | Converts a value to Boolean if the value is of a suitable type. |
| `toDouble` | Converts a value to double if the value is of a suitable type. |
| `toDuration` | Converts a value to duration if the value is of a suitable type. |
| `toIp` | You can use this function to convert an expression to an IP address. |
| `toLong` | Converts a value to long if the value is of a suitable type. |
| `toString` | Returns the string representation of a value. |
| `toTimeframe` | Converts a value to timeframe if the value is of a suitable type. |
| `toTimestamp` | Converts a value to timestamp if the value is of a suitable type. |
| `toUid` | Converts a value to uid if the value is of a suitable type. |
| `type` | Returns the type of value as a string. |
| `uid128` | Creates a uid of subtype uid128 from two long expressions. |
| `uid64` | Creates a uid of subtype uid64 from a long expression. |
| `uuid` | Creates a uid of subtype uuid from two long expressions. |
| `smartscapeId` | Creates a smartscapeId from the given string and long expression. |
| `asSmartscapeId` | Returns smartscapeId value if the value is `smartscapeId`, otherwise returns `null`. |
| `toSmartscapeId` | Converts a value to `smartscapeId` if the value is of a suitable type. |

**Conditional functions**

| Name | Description |
| --- | --- |
| `coalesce` | Returns the first non-null argument, if any, otherwise null. |
| `if` | Evaluates the condition, and returns the value of either the then or else parameter. |

**Boolean functions**

| Name | Description |
| --- | --- |
| `isFalseOrNull` | Evaluates if an expression is false or null. |
| `isNotNull` | Tests if a value is not null. |
| `isNull` | Tests if a value is null. |
| `isTrueOrNull` | Evaluates if an expression is true or null. |

**Time functions**

| Name | Description |
| --- | --- |
| `duration` | Creates a duration from the given amount and time unit. |
| `formatTimestamp` | Formats a given timestamp according to a format string using a given pattern. |
| `getDayOfMonth` | Extracts the day of the month from a timestamp. |
| `getDayOfWeek` | Extracts the day of the week from a timestamp. |
| `getDayOfYear` | Extracts the day of the year from a timestamp. |
| `getEnd` | Extracts the end timestamp from a timeframe. |
| `getHour` | Extracts the hour from a timestamp. |
| `getMinute` | Extracts the minute from a timestamp. |
| `getMonth` | Extracts the month from a timestamp. |
| `getStart` | Extracts the start timestamp from a timeframe. |
| `getSecond` | Extracts the second from a timestamp. |
| `getYear` | Extracts the year from a timestamp. |
| `getWeekOfYear` | Extracts the week of the year from a timestamp. |
| `now` | Returns the current time as a fixed timestamp of the query start. |
| `timeframe` | Creates a timeframe structure from the given start and end timestamps. |
| `timestamp` | Creates a timestamp using provided values in mandatory parameters. |
| `timestampFromUnixMillis` | Creates a timestamp from the given milliseconds since Unix epoch. |
| `timestampFromUnixNanos` | Creates a timestamp from the given nanoseconds since Unix epoch. |
| `timestampFromUnixSeconds` | Creates a timestamp from the given seconds since Unix epoch. |
| `unixMillisFromTimestamp` | Converts a timestamp into milliseconds since Unix epoch. |
| `unixNanosFromTimestamp` | Converts a timestamp into nanoseconds since Unix epoch. |
| `unixSecondsFromTimestamp` | Converts a timestamp into seconds since Unix epoch. |

**Array functions**

| Name | Description |
| --- | --- |
| `array` | Creates an array from the list of given parameters. |
| `arrayAvg` | Returns the average of an array. |
| `arrayConcat` | Concatenates multiple arrays into a single array. |
| `arrayCumulativeSum` | Returns the cumulative sum, also known as the running total, of the elements of the input array. |
| `arrayDelta` | Returns an array where each element is the difference from the previous non-null element. |
| `arrayDiff` | Calculates the element-wise difference between consecutive elements in an array. |
| `arrayDistinct` | Returns the array without duplicates. |
| `arrayElement` | Extracts a single element with the given index from an array. |
| `arrayFirst` | Returns the first non-null element of an array. |
| `arrayFlatten` | Returns a flattened array. |
| `arrayIndexOf` | Returns position of the first member in the array, which is equal to the given value. |
| `arrayLast` | Returns the last non-null element of an array. |
| `arrayLastIndexOf` | Returns position of the last member in the array, which is equal to the given value. |
| `arrayMax` | Returns the biggest number of an array. |
| `arrayMedian` | Returns the median of the members of an array. |
| `arrayMin` | Returns the smallest number of an array. |
| `arrayMovingAvg` | Replaces each element of the input array with the average of current and previous elements within the window. |
| `arrayMovingMax` | Replaces each element of the input array with the maximum of current and previous elements within the window. |
| `arrayMovingMin` | Replaces each element of the input array with the minimum of current and previous elements within the window. |
| `arrayMovingSum` | Replaces each element of the input array with the sum of current and previous elements within the window. |
| `arrayPercentile` | Calculates a given percentile of an array. |
| `arrayRemoveNulls` | Returns the array where null elements are removed. |
| `arrayReverse` | Returns the array with elements in reversed order. |
| `arraySize` | Returns the size of an array. |
| `arraySlice` | Extracts a slice from the input array using a `from` index (inclusive) and a `to` index (exclusive). |
| `arraySort` | Returns the array with elements sorted in ascending order by default. |
| `arraySum` | Returns the sum of an array. |
| `arraytoString` | Converts an array into a string. |

**Vector distance functions**

| Name | Description |
| --- | --- |
| `vectorL1Distance` | Calculates the taxicab distance between numeric array expressions. |
| `vectorL2Distance` | Calculates the Euclidean distance between numeric array expressions. |
| `vectorCosineDistance` | Calculates the cosine distance between numeric array expressions. |
| `vectorInnerProductDistance` | Calculates the negative dot product between numeric array expressions. |

**Network functions**

| Name | Description |
| --- | --- |
| `ip` | You can use this function to create an IP address. |
| `ipIn` | This function can be used to check if a list of IP addresses or an IP network (e.g. 127.0.0.1/8) contains particular IP addresses |
| `ipIsLinkLocal` | Checks if an IP address is a link-local IP address. |
| `ipIsLoopback` | Checks if an IP address is a loopback IP address. |
| `ipIsPrivate` | Checks if an IP address is a private IP address. |
| `ipIsPublic` | Checks if an IP address is a public IP address. |
| `ipMask` | You can use this function to mask an IP address with given bits. |
| `isIp` | Checks if an expression is an IPv4/v6 address. |
| `isIpV4` | Checks if an expression is an IPv4 address. |
| `isIpV6` | Checks if an expression is an IPv6 address. |

**Hash functions**

| Name | Description |
| --- | --- |
| `hashCrc32` | Returns a CRC32 hash for a given string expression. |
| `hashMd5` | Computes the MD5 hash for a given string expression. |
| `hashSha1` | Computes the SHA-1 hash for a given string expression. |
| `hashSha256` | Returns a SHA-256 hash for the given expression. |
| `hashSha512` | Returns a SHA-512 hash for the given expression. |
| `hashXxHash32` | Returns a xxHash32 hash for a given string expression. |
| `hashXxHash64` | Returns a xxHash64 hash for a given string expression. |

**Bitwise functions**

| Name | Description |
| --- | --- |
| `bitwiseAnd` | Calculates the bitwise and between two long expressions. |
| `bitwiseCountOnes` | Counts the bits assigned to one of the long expressions. |
| `bitwiseNot` | Inverts the bits included in the long expression. |
| `bitwiseShiftLeft` | Shifts the long expressions by the number of given bits to the left. |
| `bitwiseShiftRight` | Shifts the long expression by number of given bits to the right. |
| `bitwiseOr` | Calculates the bitwise or between two long expressions. |
| `bitwiseXor` | Calculates the bitwise xor between two long expressions. |

**Mathematical functions**

| Name | Description |
| --- | --- |
| `abs` | Returns the absolute value of numeric_expression. |
| `acos` | Computes arc cosine of expression. |
| `asin` | Computes arc sine of expression. |
| `atan` | Computes the arc tangent of expression. |
| `atan2` | Computes the angle theta from the conversion of rectangular coordinates (x, y) to polar coordinates (r, theta). |
| `bin` | Rounds values down to a multiple of a given numeric bin size. |
| `ceil` | Calculates the smallest (closest to negative infinity) double value greater than or equal to the numeric_expression; is equal to a mathematical integer. |
| `cos` | Computes the trigonometric cosine of an angle expression (in radians). |
| `cosh` | Computes the hyperbolic cosine of an angle expression. |
| `cbrt` | Calculates the real cubic root of a numeric expression. |
| `degreeToRadian` | Converts the numeric expression of an angle in degrees to an approximately equivalent angle as expressed in radians. |
| `e` | Returns Euler’s number. |
| `exp` | Calculates the exponential function e^x, where e is the Euler's number and x is a numeric expression. |
| `floor` | Calculates the largest (closest to positive infinity) double value less than or equal to the numeric_expression; and is equal to a mathematical integer. |
| `hypotenuse` | Returns sqrt (x^2 + y^2). |
| `log` | Calculates the natural logarithm (the base is e, the Euler's number) of a numeric expression. |
| `log1p` | Calculates log(1+x), where log is the natural logarithm and x is a numeric expression. |
| `log10` | Calculates the decadic (common) logarithm (the base is 10) of a numeric expression. |
| `pi` | Returns the constant value of PI (Archimedes’ number). |
| `power` | Raises a numeric expression to a given power. |
| `radianToDegree` | Converts the numeric expression of an angle in radians to an approximately equivalent angle as expressed in degrees. |
| `random` | Creates a random double value. |
| `range` | Aligns the given value/timestamp to value range based on the provided alignment parameter. |
| `round` | Rounds any numeric value to the specified number of decimal places. |
| `signum` | Returns the signum (sign) result of an argument. |
| `sin` | Computes the trigonometric sine of angle expression (in radians). |
| `sinh` | Computes the hyperbolic sine of expression. |
| `sqrt` | Computes the positive square root of a numeric expression. |
| `tan` | Computes the trigonometric tangent of angle expression (in radians). |
| `tanh` | Computes the hyperbolic tangent of expression. |

**Join functions**

| Name | Description |
| --- | --- |
| `lookup` | Returns a record from a subquery (the lookup table) producing a match between a field in the source table (sourceField) and a field in the lookup table (lookupField). |
| `getNodeName` | Returns the Smartscape node name. |
| `getNodeField` | Returns the field value for a Smartscape node. |

**General functions**

| Name | Description |
| --- | --- |
| `classicEntitySelector` | Returns entities matching the specified entity selector. |
| `entityAttr` | Returns the attribute value for an entity. |
| `entityName` | Returns the name of an entity. |
| `exists` | Tests if a field exists. |
| `in` | Tests if a value is a member of an array. |
| `record` | Creates a record from the keys and values of the parameter. |
