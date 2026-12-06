+++
title = "ComputeStringDistance"
api_version = "101051"
category = "General"
+++

# ComputeStringDistance

Calculates the distance between two strings.

## Signature

```lua
ComputeStringDistance(*string* _source_, *string* _target_, *integer* _maxDistance_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| source | string | The first string to compare. |
| target | string | The second string to compare. |
| maxDistance | integer | The maximum allowed distance. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| distance | integer | The calculated distance between the strings. |

## Example

```lua
local distance = ComputeStringDistance("hello", "hallo", 5)
