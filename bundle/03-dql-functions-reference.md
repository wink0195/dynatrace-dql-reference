# 03-dql-functions-reference.md

**Scope of this file:** All 217 DQL functions (string, time, math, aggregation, casting and the rest) with syntax, parameters and examples.

One of six files forming the Dynatrace DQL reference, assembled 2026-07-24 from docs.dynatrace.com. The others are:

- `00-dql-overview-and-index.md` - Start here: what DQL is, a one-page cheat sheet, and the index of every command and function.
- `01-dql-language-fundamentals.md` - Grail storage model, query syntax, data types and operators.
- `02-dql-commands-reference.md` - All 31 DQL commands (the pipeline stages: fetch, filter, summarize, join and the rest) with syntax, parameters and examples.
- `04-dql-cookbook-and-best-practices.md` - Query performance practice, lookup data, worked example queries for logs, metrics, Davis problems, business events and security data, migration from SQL and Splunk, and the list of common mistakes.
- `05-dql-field-reference.md` - Semantic Dictionary: the field names and types you can reference in a query, by namespace and by data model.

---

# Part 4 - Functions reference

Functions compute values inside a command, most often within `fieldsAdd`, `filter` or `summarize`.

## Aggregation functions

*Source: https://docs.dynatrace.com/docs/platform/grail/dynatrace-query-language/functions/aggregation-functions*

Aggregation functions compute results from a list of records.

> **Note:**
>
> You can use the aggregation functions listed on this page with the `summarize` command. See the description of the `timeseries` command and the `makeTimeseries` command for the aggregation functions available to use with those commands.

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

- The `sum function` allows numeric expressions and duration expressions. If you mix types, the result is `null`.

	- The sum of two numeric expressions results in a `double` data type (for example, `double + double`, `double + long`, `long + long`).
	- The sum of two duration expressions results in a `duration` data type.
	- The sum of a numeric expression and a duration expression is `null`.
- The `avg function` allows numeric expressions and duration expressions. If you mix types, the result is `null`.

	- The average of two numeric expressions results in a `double` data type (for example, `double + double`, `double + long`, `long + long`).
	- The average of two duration expressions results in a `duration` data type.
	- The average of a numeric expression and a duration expression is `null`.
- The `min` and `max` functions allow numeric expressions, duration expressions, timestamp expressions, string expressions, and boolean expressions.

	- The minimum/maximum of numerical expressions results in a double data type, apart from min/max of long expressions that results in a long data type.
	- The minimum/maximum of any mixed types (other than double + long) is `null`.
	- For strings, lexicographic ordering is used.
	- For the boolean expressions, false < true.
- The `takeFirst` and the `takeLast` functions allow expressions of all types.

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

This function is an alias for the `countDistinctApprox` function. For more information, see `countDistinctApprox`.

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
> The order of records may differ each time a query is executed. Since the `summarize` command doesn't sort the records, we recommend using the `sort` command before using `summarize takeFirst(expression)` to ensure consistent results.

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
> The order of records may differ each time a query is executed. Since the `summarize` command doesn't sort the records, we recommend using the `sort` command before using `summarize takeLast(expression)` to ensure consistent results.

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
Unlike the `parse` function, `parseAll` returns an array all the time. The array can be empty if no patterns matched. A single element can be primitive type or a record.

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

Alternatively use the `toTimestamp` function to convert a `long`, `double` or `string` value to a value of type `timestamp`.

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

Use `asBoolean(value)` function to return if the value is `boolean` or `variant<boolean>`, otherwise `null`.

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

Use `asDouble(value)` function to return if the value is `double` or `variant<double>`, otherwise `null`.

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

Use `asTimestamp(<value>)` function to return if the value is `timestamp` or `variant<timestamp>`, otherwise `null`.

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

The same `limits` as described for the `join` command apply.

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
