+++
title = "GetNumWorldEventInstanceUnits"
api_version = "101051"
category = "Group & Instance"
+++

# GetNumWorldEventInstanceUnits

Returns the number of units participating in a specific world event instance.

## Signature

```lua
GetNumWorldEventInstanceUnits(integer worldEventInstanceId)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| worldEventInstanceId | integer | Identifies the world event instance. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numUnits | integer | The number of units participating in the event instance. |

## Example

```lua
local numUnits = GetNumWorldEventInstanceUnits(worldEventInstanceId)
