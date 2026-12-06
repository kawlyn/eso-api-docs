+++
title = "GetLatency"
api_version = "101051"
category = "General"
+++

# GetLatency

Returns the current network latency in milliseconds.

## Signature

```lua
GetLatency()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| latencyMS | integer | Returns the current latency in milliseconds. |

## Example

```lua
self:SetLatency(GetLatency())
