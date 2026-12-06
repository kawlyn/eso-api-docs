+++
title = "GetDateElementsFromTimestamp"
api_version = "101051"
category = "General"
+++

# GetDateElementsFromTimestamp

Extracts the year, month, and day components from a timestamp.

## Signature

```lua
GetDateElementsFromTimestamp(*integer53* _timestamp_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| timestamp | integer53 | The timestamp to parse. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| year | integer | The year component. |
| month | integer | The month component. |
| day | integer | The day component. |

## Example

```lua
local year, month, day = GetDateElementsFromTimestamp(timestamp)
