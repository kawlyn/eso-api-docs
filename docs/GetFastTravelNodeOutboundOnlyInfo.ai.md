+++
title = "GetFastTravelNodeOutboundOnlyInfo"
api_version = "101051"
category = "General"
+++

# GetFastTravelNodeOutboundOnlyInfo

Determines if a fast travel node is restricted to outbound travel only and returns the associated error string ID.

## Signature

```lua
GetFastTravelNodeOutboundOnlyInfo(luaindex nodeIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| nodeIndex | luaindex | The index of the fast travel node. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isOutboundOnly | bool | A boolean indicating if the node is outbound-only. |
| errorStringId | integer | The error string ID associated with the outbound-only restriction. |

## Example

```lua
local isOutboundOnly, outboundOnlyErrorStringId = GetFastTravelNodeOutboundOnlyInfo(nodeIndex)
